#pragma once
#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "RagnarokTestArena.generated.h"
class USceneComponent;
class UStaticMesh;
class UStaticMeshComponent;
UCLASS()
class RAGNAROKMOBILE_API ARagnarokTestArena : public AActor
{
 GENERATED_BODY()
public:
 ARagnarokTestArena();
private:
 UPROPERTY(VisibleAnywhere, Category="Arena") TObjectPtr<USceneComponent> SceneRoot;
 UPROPERTY(VisibleAnywhere, Category="Arena") TObjectPtr<UStaticMeshComponent> Floor;
 UPROPERTY(VisibleAnywhere, Category="Arena") TArray<TObjectPtr<UStaticMeshComponent>> BoundaryWalls;
 UPROPERTY(VisibleAnywhere, Category="Arena") TArray<TObjectPtr<UStaticMeshComponent>> Landmarks;
 UPROPERTY(EditDefaultsOnly, Category="Arena") TObjectPtr<UStaticMesh> CubeMesh;
 UStaticMeshComponent* CreateBlock(const FName ComponentName, const FVector& Location, const FVector& Scale);
};
