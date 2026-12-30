import test from 'node:test';
import assert from 'node:assert/strict';
import { initial, advance } from './simulation.js';
test('reach goal by deterministic movement', () => {
  let state = initial();
  for (let frame=0; frame<60; frame++) state=advance(state,1,0,.05);
  assert.equal(state.won,true);
});
test('clamp and prevent movement after goal', () => {
  let s=initial();
  for(let f=0; f<100; f++) s=advance(s,-1,1,.05);
  assert.equal(s.x,-4); assert.equal(s.y,2.5);
  assert.equal(advance({...s,won:true},1,0,.05).x,-4);
});
