#include "RagnarokCharacter.h"
#include "Camera/CameraComponent.h"
#include "Components/CapsuleComponent.h"
#include "Components/InputComponent.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "GameFramework/Controller.h"
#include "GameFramework/SpringArmComponent.h"
#include "Math/RotationMatrix.h"
ARagnarokCharacter::ARagnarokCharacter()
{
 PrimaryActorTick.bCanEverTick=false;
 GetCapsuleComponent()->InitCapsuleSize(42.0f,96.0f);
 bUseControllerRotationPitch=false; bUseControllerRotationRoll=false; bUseControllerRotationYaw=false;
 UCharacterMovementComponent* Movement=GetCharacterMovement();
 Movement->bOrientRotationToMovement=true; Movement->RotationRate=FRotator(0.0f,540.0f,0.0f); Movement->MaxWalkSpeed=450.0f; Movement->BrakingDecelerationWalking=1800.0f;
 CameraBoom=CreateDefaultSubobject<USpringArmComponent>(TEXT("CameraBoom")); CameraBoom->SetupAttachment(RootComponent); CameraBoom->SetUsingAbsoluteRotation(true); CameraBoom->TargetArmLength=900.0f; CameraBoom->SetRelativeRotation(FRotator(-55.0f,45.0f,0.0f)); CameraBoom->bUsePawnControlRotation=false; CameraBoom->bDoCollisionTest=true;
 FollowCamera=CreateDefaultSubobject<UCameraComponent>(TEXT("FollowCamera")); FollowCamera->SetupAttachment(CameraBoom,USpringArmComponent::SocketName); FollowCamera->bUsePawnControlRotation=false;
}
void ARagnarokCharacter::SetupPlayerInputComponent(UInputComponent* PlayerInputComponent)
{
 Super::SetupPlayerInputComponent(PlayerInputComponent); check(PlayerInputComponent);
 PlayerInputComponent->BindAxis(TEXT("MoveForward"),this,&ARagnarokCharacter::MoveForward);
 PlayerInputComponent->BindAxis(TEXT("MoveRight"),this,&ARagnarokCharacter::MoveRight);
}
void ARagnarokCharacter::MoveForward(float Value)
{
 if(!CameraBoom || FMath::IsNearlyZero(Value)) return;
 const FRotator CameraYaw(0.0f,CameraBoom->GetComponentRotation().Yaw,0.0f);
 AddMovementInput(FRotationMatrix(CameraYaw).GetUnitAxis(EAxis::X),Value);
}
void ARagnarokCharacter::MoveRight(float Value)
{
 if(!CameraBoom || FMath::IsNearlyZero(Value)) return;
 const FRotator CameraYaw(0.0f,CameraBoom->GetComponentRotation().Yaw,0.0f);
 AddMovementInput(FRotationMatrix(CameraYaw).GetUnitAxis(EAxis::Y),Value);
}
