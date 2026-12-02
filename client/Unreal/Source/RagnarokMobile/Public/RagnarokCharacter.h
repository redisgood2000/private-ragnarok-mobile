#pragma once
#include "CoreMinimal.h"
#include "GameFramework/Character.h"
#include "RagnarokCharacter.generated.h"
class UCameraComponent;
class UInputComponent;
class USpringArmComponent;
UCLASS()
class RAGNAROKMOBILE_API ARagnarokCharacter : public ACharacter
{
 GENERATED_BODY()
public:
 ARagnarokCharacter();
protected:
 virtual void SetupPlayerInputComponent(UInputComponent* PlayerInputComponent) override;
private:
 void MoveForward(float Value);
 void MoveRight(float Value);
 UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Camera", meta=(AllowPrivateAccess="true")) TObjectPtr<USpringArmComponent> CameraBoom;
 UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Camera", meta=(AllowPrivateAccess="true")) TObjectPtr<UCameraComponent> FollowCamera;
};
