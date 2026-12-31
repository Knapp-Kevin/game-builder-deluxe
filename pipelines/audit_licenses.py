#!/usr/bin/env python3
"""Check pinned Gitlinks, license notices and denylisted license types."""
import configparser
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def admission_allowed(entry):
    """Main external tree remains MIT; non-MIT source stays isolated and inert."""
    path = entry.get("path", "")
    name = entry.get("name", "")
    if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9_-]+", name):
        return False
    if entry.get("license") == "MIT":
        return path == "external/" + name
    return (entry.get("license") in {"Apache-2.0", "BSD-3-Clause"}
            and path == "isolated/" + name and entry.get("source_only") is True)



def selection_matches_tree(entry):
    """Reconstruct the pinned Git tree from the complete selected/excluded partition."""
    prefix = entry["source_path"] + "/"
    selected, excluded = entry["files"], entry["excluded_files"]
    if not selected or not excluded or set(selected) & set(excluded):
        return False
    if any(not item.get("reason", "").strip() for item in excluded.values()):
        return False
    tree = {}
    for path, item in {**selected, **excluded}.items():
        if not path.startswith(prefix):
            return False
        parts = path[len(prefix):].split("/")
        if any(part in ("", ".", "..") or "\0" in part for part in parts):
            return False
        mode, blob = item["mode"], item["git_blob"]
        if mode not in ("100644", "100755") or not re.fullmatch(r"[a-f0-9]{40}", blob):
            return False
        node = tree
        for part in parts[:-1]:
            node = node.setdefault(part, {})
            if not isinstance(node, dict):
                return False
        if parts[-1] in node:
            return False
        node[parts[-1]] = (mode, blob)

    def git_tree_sha(node):
        body = b""
        for name, item in sorted(node.items(), key=lambda v:
                                 (v[0] + ("/" if isinstance(v[1], dict) else "")).encode()):
            mode, sha = ("40000", git_tree_sha(item)) if isinstance(item, dict) else item
            body += mode.encode() + b" " + name.encode() + b"\0" + bytes.fromhex(sha)
        return hashlib.sha1(b"tree " + str(len(body)).encode() + b"\0" + body).hexdigest()

    return git_tree_sha(tree) == entry["tree_sha"]


def audit_source_package_lock(root, manifest, notices, *, isolated=False):
    """Validate the inert package lock and exact notices without fetching or installing."""
    failures = []
    registry_name = "isolated_source_package_lock" if isolated else "source_package_lock"
    lock_path = "isolated-source-packages.lock.json" if isolated else "source-packages.lock.json"
    registry = manifest.get(registry_name)
    if registry is None:
        return ["unregistered source package lock"] if (root / lock_path).exists() else failures
    try:
        if registry["path"] != lock_path:
            return ["invalid source package lock path"]
        raw = (root / registry["path"]).read_bytes()
        if hashlib.sha256(raw).hexdigest() != registry["sha256"]:
            failures.append("source package lock hash mismatch")
        lock = json.loads(raw)
        if lock["schema_version"] != 1:
            failures.append("unsupported source package lock schema")
        summary = []
        seen = set()
        for entry in lock["packages"]:
            name = entry["name"]
            if name in seen:
                failures.append("duplicate source package: " + name)
            seen.add(name)
            summary.append({k: entry[k] for k in ("name", "license", "source_only", "kind", "version", "commit")})
            allowed_licenses = {"Apache-2.0", "BSD-3-Clause"} if isolated else {"MIT"}
            if (entry["license"] not in allowed_licenses or entry["source_only"] is not True
                    or (isolated and (entry.get("isolation") != "external-process-only" or entry["kind"] not in {"git-subtree", "git-file-selection"}))
                    or (not isolated and entry["kind"] == "git-file-selection")
                    or entry["runtime_enabled"] is not False
                    or entry["kind"] not in {"wheel", "git-subdirectory", "git-subtree", "git-file-selection"}):
                failures.append("disallowed source package: " + name)
            if any(item.get("source") == name for item in manifest.get("mcp_entries", [])):
                failures.append("source package must not be an MCP binding: " + name)
            if not all(re.fullmatch(r"[a-f0-9]{40}", entry[k]) for k in ("commit", "tree_sha")):
                failures.append("unverified source package pin: " + name)
            prefix = entry["source_path"] + "/"
            if not entry["files"] or any(
                    not path.startswith(prefix) or ".." in Path(path).parts
                    or not re.fullmatch(r"[a-f0-9]{64}", item["sha256"])
                    or not re.fullmatch(r"[a-f0-9]{40}", item["git_blob"])
                    for path, item in entry["files"].items()):
                failures.append("invalid source package file inventory: " + name)
            if entry["kind"] == "git-file-selection":
                if not selection_matches_tree(entry):
                    failures.append("invalid source selection partition: " + name)
            elif "excluded_files" in entry:
                failures.append("unexpected source selection exclusions: " + name)
            if not entry["licenses"]:
                failures.append("missing source package license inventory: " + name)
            for item in entry["licenses"]:
                heading = "### " + name + ": " + item["path"]
                match = re.search(r"(?m)^" + re.escape(heading) + r"\n\n[^\n]*\n\n`{3}text\n(.*?)^`{3}$", notices, re.DOTALL)
                text = match.group(1) if match else ""
                if item.get("trailing_newline") is False:
                    text = text.removesuffix("\n")
                if not match or hashlib.sha256(text.encode("utf-8")).hexdigest() != item["sha256"]:
                    failures.append("source package license notice mismatch: " + heading)
            if entry["kind"] == "wheel":
                artifact = entry["artifact"]
                if (not re.fullmatch(r"[a-f0-9]{64}", artifact["sha256"])
                        or not artifact["url"].startswith("https://files.pythonhosted.org/")
                        or not artifact["files"]
                        or not artifact["licences"]
                        or any(not re.fullmatch(r"[a-f0-9]{64}", h) for h in artifact["files"].values())
                        or any(artifact["files"].get(path) != digest
                               or digest not in {item["sha256"] for item in entry["licenses"]}
                               for path, digest in artifact["licences"].items())):
                    failures.append("invalid source wheel integrity inventory: " + name)
            elif "artifact" in entry:
                failures.append("unexpected source package artifact: " + name)
            if entry["kind"] == "git-subdirectory":
                expected = f"{name} @ git+{entry['repository']}.git@{entry['commit']}#subdirectory={entry['source_path']}"
                if entry.get("dependency_reference") != expected:
                    failures.append("unpinned source package dependency reference: " + name)
        if summary != registry["packages"]:
            failures.append("source package manifest/lock inventory mismatch")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        failures.append("invalid source package lock: " + str(exc))
    return failures

def audit():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    config = configparser.ConfigParser()
    config.read(ROOT / ".gitmodules", encoding="utf-8")
    # Preserve upstream LF/CRLF bytes; text-mode reads normalize CRLF before digest checks.
    notices = (ROOT / "THIRD_PARTY_NOTICES.md").read_bytes().decode("utf-8")
    failures = []
    gitlinks = {}
    proc = subprocess.run(["git", "ls-tree", "-r", "HEAD"], cwd=ROOT, text=True, capture_output=True)
    if proc.returncode:
        failures.append("cannot inspect Gitlinks: " + proc.stderr.strip())
    else:
        for line in proc.stdout.splitlines():
            prefix, path = line.split("\t", 1)
            mode, kind, sha = prefix.split()
            if mode == "160000" or path.startswith(("external/", "isolated/")):
                gitlinks[path] = (mode, kind, sha)
    paths = {entry["path"] for entry in manifest["submodules"]}
    if set(gitlinks) != paths:
        failures.append("Gitlink paths do not match manifest")
    for entry in manifest["submodules"]:
        path, sha = entry["path"], entry["commit"]
        if not admission_allowed(entry):
            failures.append("disallowed submodule license: " + path)
        if gitlinks.get(path) != ("160000", "commit", sha):
            failures.append("incorrect Gitlink: " + path)
        section = 'submodule "' + path + '"'
        if section not in config or config[section].get("path") != path or config[section].get("url") != entry["url"]:
            failures.append("incorrect .gitmodules: " + path)
        name = entry["name"]
        if path.startswith("isolated/") and any(
                item.get("source") == name for item in manifest.get("mcp_entries", [])):
            failures.append("isolated source must not be an MCP binding: " + name)
        match = re.search(r"(?m)^## " + re.escape(name) + r"\s*\n.*?\x60\x60\x60text\n(.*?)\n\x60\x60\x60", notices, re.DOTALL)
        if not match:
            failures.append("missing exact upstream license in notices: " + name)
        else:
            local = ROOT / path / "LICENSE"
            if not local.is_file():
                failures.append("missing initialized upstream LICENSE: " + name)
            elif local.read_text(encoding="utf-8").strip() != match.group(1).strip():
                failures.append("license drift vs pinned submodule: " + name)
            elif entry.get("license_sha256") and hashlib.sha256(local.read_bytes()).hexdigest() != entry["license_sha256"]:
                failures.append("license hash mismatch: " + name)
        if entry.get("notice_file"):
            notice_path = ROOT / path / entry["notice_file"]
            heading = "### " + name + ": " + entry["notice_file"]
            match = re.search(r"(?m)^" + re.escape(heading) + r"\n\n[^\n]*\n\n`{3}text\n(.*?)^`{3}$", notices, re.DOTALL)
            if (not notice_path.is_file() or not match
                    or notice_path.read_bytes() != match.group(1).encode("utf-8")
                    or hashlib.sha256(notice_path.read_bytes()).hexdigest() != entry.get("notice_sha256")):
                failures.append("upstream notice mismatch: " + name)
    # Detect named nested license files and common copyleft declarations in tracked files.
    nested = {e["path"]: e["license"] for e in manifest.get("nested_licenses", [])}
    seen = set()
    for entry in manifest["submodules"]:
        folder = ROOT / entry["path"]
        if not (folder / ".git").exists():
            continue
        files = subprocess.run(["git", "-C", str(folder), "ls-files"], capture_output=True, text=True, check=True).stdout.splitlines()
        for name in files:
            path = entry["path"] + "/" + name
            base = Path(name).name.lower()
            if name == entry["license_file"] or not base.startswith(("license", "copying")) or base.endswith(".meta"):
                continue
            seen.add(path)
            if nested.get(path) not in {"MIT", "Apache-2.0", "BSD-3-Clause"}:
                failures.append("unclassified nested license: " + path)
            elif (ROOT / path).read_text(encoding="utf-8").strip() not in notices:
                failures.append("missing nested notice: " + path)
        grep = subprocess.run(["git", "-C", str(folder), "grep", "-Il", "-i", "-e", "GNU GENERAL PUBLIC LICENSE", "-e", "GNU AFFERO GENERAL PUBLIC LICENSE", "-e", "CC-BY-NC"], capture_output=True, text=True)
        if grep.returncode == 0:
            failures.extend("copyleft declaration needs review: " + entry["path"] + "/" + line for line in grep.stdout.splitlines())
        elif grep.returncode != 1:
            failures.append("license content scan failed: " + entry["path"])
    if seen != set(nested):
        failures.append("nested license inventory mismatch")
    # The web starter locks may reference only explicitly reviewed package versions.
    lock_inventory = {}
    for entry in manifest.get("external_runtime_dependencies", []):
        key = entry["lock"]
        if entry["license"] not in {"MIT", "Apache-2.0", "BSD-3-Clause"}:
            failures.append("disallowed external runtime license: " + entry["name"])
        lock_inventory.setdefault(key, {})["node_modules/" + entry["name"]] = (entry["version"], entry["license"])
        if f"### {entry['name']}@{entry['version']}" not in notices:
            failures.append("missing external package notice: " + entry["name"])
    for lock_path, expected in lock_inventory.items():
        try:
            packages = json.loads((ROOT / lock_path).read_text(encoding="utf-8"))["packages"]
            actual = {name: (entry.get("version"), entry.get("license")) for name, entry in packages.items() if name}
            if actual != expected:
                failures.append("unreviewed web runtime lock entry: " + lock_path)
            for name, entry in packages.items():
                if name and not entry.get("integrity", "").startswith("sha512-"):
                    failures.append("missing SHA-512 package integrity: " + name)
        except (OSError, ValueError, KeyError) as exc:
            failures.append("cannot read external package lock: " + str(exc))
    failures.extend(audit_source_package_lock(ROOT, manifest, notices))
    failures.extend(audit_source_package_lock(ROOT, manifest, notices, isolated=True))
    # Scope: authored code and tracked upstream files; dependency/model rights need separate audit.
    for path in (ROOT / "pipelines").glob("*.py"):
        if re.search(r"(?i)\b(?:GPL-\d|AGPL-\d)\b", path.read_text(encoding="utf-8")):
            failures.append("prohibited license reference in authored pipeline: " + str(path))
    return failures

if __name__ == "__main__":
    errors = audit()
    print(json.dumps({"status": "pass" if not errors else "fail", "errors": errors}, indent=2))
    sys.exit(bool(errors))
