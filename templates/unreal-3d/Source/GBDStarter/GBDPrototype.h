#pragma once
#include "CoreMinimal.h"
#include "GameFramework/Pawn.h"
#include "GameFramework/GameModeBase.h"
#include "GBDPrototype.generated.h"

UCLASS()
class GBDSTARTER_API AGBDPawn : public APawn
{
    GENERATED_BODY()
public:
    AGBDPawn();
    virtual void BeginPlay() override;
    virtual void Tick(float DeltaSeconds) override;
private:
    bool bWon = false;
};

UCLASS()
class GBDSTARTER_API AGBDGameMode : public AGameModeBase
{
    GENERATED_BODY()
public:
    AGBDGameMode();
    virtual void BeginPlay() override;
};
