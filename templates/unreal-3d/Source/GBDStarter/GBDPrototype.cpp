#include "GBDPrototype.h"
#include "Camera/CameraComponent.h"
#include "Components/StaticMeshComponent.h"
#include "Components/TextRenderComponent.h"
#include "Engine/DirectionalLight.h"
#include "Engine/StaticMeshActor.h"
#include "Engine/StaticMesh.h"
#include "Engine/World.h"
#include "Engine/Engine.h"
#include "GameFramework/PlayerController.h"
#include "InputCoreTypes.h"
#include "Misc/CommandLine.h"
#include "Misc/Parse.h"
#include "HAL/PlatformMisc.h"
#include "UObject/ConstructorHelpers.h"

namespace
{
    const FVector Start(-300, 0, 35);
    const FVector Goal(300, 0, 35);
}

AGBDPawn::AGBDPawn()
{
    PrimaryActorTick.bCanEverTick = true;
    auto* Body = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("Player"));
    SetRootComponent(Body);
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Cube(TEXT("/Engine/BasicShapes/Cube.Cube"));
    if (Cube.Succeeded()) Body->SetStaticMesh(Cube.Object);
    Body->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    Body->SetWorldScale3D(FVector(.5,.5,.7));
    auto* Camera = CreateDefaultSubobject<UCameraComponent>(TEXT("Camera"));
    Camera->SetupAttachment(Body);
    Camera->SetAbsolute(true,true,true);
    Camera->SetWorldLocation(FVector(0,-1000,1100));
    Camera->SetWorldRotation(FVector(0,1000,-1100).Rotation());
}

void AGBDPawn::BeginPlay()
{
    Super::BeginPlay();
    SetActorLocation(Start);
    if (GEngine) GEngine->AddOnScreenDebugMessage(-1,10,FColor::Yellow,TEXT("Reach the beacon: arrows / WASD; R resets"));
}

void AGBDPawn::ResetPlayer()
{
    SetActorLocation(Start);
    bWon=false;
}

void AGBDPawn::Advance(float X, float Y, float DeltaSeconds)
{
    if (bWon) return;
    FVector Next = GetActorLocation() + FVector(X,Y,0).GetClampedToMaxSize(1) * (300*FMath::Clamp(DeltaSeconds,0.f,.05f));
    Next.X=FMath::Clamp(Next.X,-400.,400.); Next.Y=FMath::Clamp(Next.Y,-250.,250.);
    SetActorLocation(Next);
    bWon=FVector::Dist(Next,Goal)<45;
}

void AGBDPawn::Tick(float DeltaSeconds)
{
    Super::Tick(DeltaSeconds);
    auto* PC = Cast<APlayerController>(GetController());
    if (!PC) return;
    if (FParse::Param(FCommandLine::Get(), TEXT("GBDSmoke")))
    {
        Advance(1,0,.05f);
        if (bWon)
        {
            const FVector Reached=GetActorLocation();
            Advance(-1,0,.05f);
            const bool bFrozen=GetActorLocation().Equals(Reached);
            ResetPlayer();
            if (!bFrozen || bWon || !GetActorLocation().Equals(Start))
            {
                UE_LOG(LogTemp,Error,TEXT("GBD_UNREAL_SMOKE_FAIL"));
                FPlatformMisc::RequestExitWithStatus(false,1);
                return;
            }
            UE_LOG(LogTemp,Display,TEXT("GBD_UNREAL_RUNTIME_PASS"));
            FPlatformMisc::RequestExitWithStatus(false,0);
        }
        else if (++SmokeFrames>100)
        {
            UE_LOG(LogTemp,Error,TEXT("GBD_UNREAL_SMOKE_FAIL timeout"));
            FPlatformMisc::RequestExitWithStatus(false,1);
        }
        return;
    }
    if (PC->WasInputKeyJustPressed(EKeys::R)) ResetPlayer();
    if (bWon) return;
    float X = float(PC->IsInputKeyDown(EKeys::Right) || PC->IsInputKeyDown(EKeys::D))
              - float(PC->IsInputKeyDown(EKeys::Left) || PC->IsInputKeyDown(EKeys::A));
    float Y = float(PC->IsInputKeyDown(EKeys::Up) || PC->IsInputKeyDown(EKeys::W))
              - float(PC->IsInputKeyDown(EKeys::Down) || PC->IsInputKeyDown(EKeys::S));
    Advance(X,Y,DeltaSeconds);
    if (bWon)
    {
        UE_LOG(LogTemp,Display,TEXT("PLAYTEST PASS"));
        if (GEngine) GEngine->AddOnScreenDebugMessage(-1,10,FColor::Green,TEXT("Goal reached!"));
    }
}

AGBDGameMode::AGBDGameMode()
{
    DefaultPawnClass=AGBDPawn::StaticClass();
}
void AGBDGameMode::BeginPlay()
{
    Super::BeginPlay();
    // Reference basic engine shapes at runtime. No engine art is redistributed.
    UStaticMesh* Cube=LoadObject<UStaticMesh>(nullptr,TEXT("/Engine/BasicShapes/Cube.Cube"));
    auto SpawnBlock = [this,Cube](const FVector& Pos,const FVector& Scale)
    {
        auto* Block=GetWorld()->SpawnActor<AStaticMeshActor>(Pos,FRotator::ZeroRotator);
        if (Block && Cube) {
            Block->GetStaticMeshComponent()->SetMobility(EComponentMobility::Movable);
            Block->GetStaticMeshComponent()->SetStaticMesh(Cube);
            Block->SetActorScale3D(Scale);
            Block->SetActorEnableCollision(false);
        }
    };
    SpawnBlock(FVector(0,0,-15),FVector(8.6,5.6,.2));
    SpawnBlock(FVector(300,0,5),FVector(.65,.65,.1));
    GetWorld()->SpawnActor<ADirectionalLight>(FVector(0,0,800),FRotator(-45,-30,0));
    if (auto* Label=GetWorld()->SpawnActor<AActor>(FVector(300,0,80),FRotator(0,-90,0)))
    {
        auto* Text=NewObject<UTextRenderComponent>(Label);
        Label->SetRootComponent(Text);
        Text->SetText(FText::FromString(TEXT("BEACON")));
        Text->SetTextRenderColor(FColor::Yellow);
        Text->SetWorldSize(34);
        Text->RegisterComponent();
        Label->SetActorLocation(FVector(300,0,80));
        Label->SetActorRotation(FRotator(0,-90,0));
    }
}
