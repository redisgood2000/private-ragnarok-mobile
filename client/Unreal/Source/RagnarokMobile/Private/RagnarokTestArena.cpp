#include "RagnarokTestArena.h"
#include "Components/SceneComponent.h"
#include "Components/StaticMeshComponent.h"
#include "Engine/StaticMesh.h"
#include "UObject/ConstructorHelpers.h"
ARagnarokTestArena::ARagnarokTestArena()
{
 PrimaryActorTick.bCanEverTick=false;
 SceneRoot=CreateDefaultSubobject<USceneComponent>(TEXT("SceneRoot"));
 SetRootComponent(SceneRoot);
 static ConstructorHelpers::FObjectFinder<UStaticMesh> CubeAsset(TEXT("/Engine/BasicShapes/Cube.Cube"));
 if(CubeAsset.Succeeded()) CubeMesh=CubeAsset.Object;
 Floor=CreateDefaultSubobject<UStaticMeshComponent>(TEXT("ArenaFloor"));
 Floor->SetupAttachment(SceneRoot);
 Floor->SetRelativeLocation(FVector(0.0f,0.0f,-25.0f));
 Floor->SetRelativeScale3D(FVector(24.0f,24.0f,0.5f));
 Floor->SetCollisionProfileName(TEXT("BlockAll"));
 Floor->SetMobility(EComponentMobility::Static);
 if(CubeMesh) Floor->SetStaticMesh(CubeMesh);
 BoundaryWalls.Add(CreateBlock(TEXT("NorthWall"),FVector(0.0f,1200.0f,100.0f),FVector(24.0f,0.5f,2.0f)));
 BoundaryWalls.Add(CreateBlock(TEXT("SouthWall"),FVector(0.0f,-1200.0f,100.0f),FVector(24.0f,0.5f,2.0f)));
 BoundaryWalls.Add(CreateBlock(TEXT("EastWall"),FVector(1200.0f,0.0f,100.0f),FVector(0.5f,24.0f,2.0f)));
 BoundaryWalls.Add(CreateBlock(TEXT("WestWall"),FVector(-1200.0f,0.0f,100.0f),FVector(0.5f,24.0f,2.0f)));
 Landmarks.Add(CreateBlock(TEXT("CenterMarker"),FVector(0.0f,0.0f,50.0f),FVector(1.5f,1.5f,1.0f)));
 Landmarks.Add(CreateBlock(TEXT("NorthEastMarker"),FVector(650.0f,650.0f,50.0f),FVector(1.0f,1.0f,1.0f)));
 Landmarks.Add(CreateBlock(TEXT("SouthWestMarker"),FVector(-650.0f,-650.0f,50.0f),FVector(1.0f,1.0f,1.0f)));
}
UStaticMeshComponent* ARagnarokTestArena::CreateBlock(const FName ComponentName,const FVector& Location,const FVector& Scale)
{
 UStaticMeshComponent* Block=CreateDefaultSubobject<UStaticMeshComponent>(ComponentName);
 Block->SetupAttachment(SceneRoot);
 Block->SetRelativeLocation(Location);
 Block->SetRelativeScale3D(Scale);
 Block->SetCollisionProfileName(TEXT("BlockAll"));
 Block->SetMobility(EComponentMobility::Static);
 if(CubeMesh) Block->SetStaticMesh(CubeMesh);
 return Block;
}
