// Cesium for Unreal C++ 示例
// 包含在项目的 Source/Target/Target.Build.cs 中

#pragma once

#include "CoreMinimal.h"
#include "Cesium/Public/Cesium3DTileset.h"
#include "Cesium/Public/CesiumGeoreference.h"
#include "Cesium/Public/CesiumRuntime.h"
#include "GameFramework/Actor.h"
#include "CesiumExample.generated.h"

UCLASS()
class YOURPROJECT_API ACesiumExample : public AActor
{
    GENERATED_BODY()

public:
    ACesiumExample();

protected:
    virtual void BeginPlay() override;

public:
    virtual void Tick(float DeltaTime) override;

    UPROPERTY(EditAnywhere, Category = "Cesium")
    FString TilesetUrl = TEXT("http://localhost:8000/tileset/tileset.json");

    UPROPERTY(EditAnywhere, Category = "Cesium")
    int64 IonAssetId = 0;

private:
    UPROPERTY()
    ACesium3DTileset* Tileset;
};

void ACesiumExample::BeginPlay()
{
    Super::BeginPlay();

    // 获取或创建 Georeference
    ACesiumGeoreference* Georeference = ACesiumGeoreference::GetDefaultGeoReference(GetWorld());
    if (Georeference)
    {
        Georeference->SetLongitudeLatitudeHeight(116.4074, 39.9042, 0.0);
    }

    // 创建 Tileset
    Tileset = NewObject<ACesium3DTileset>(this);
    if (Tileset)
    {
        Tileset->SetTilesetSource(ECesiumTilesetSource::FromUrl);
        Tileset->SetTilesetURL(TilesetUrl);
        Tileset->RegisterComponent();
    }
}

void ACesiumExample::Tick(float DeltaTime)
{
    Super::Tick(DeltaTime);

    // 可选：运行时更新
}

ACesiumExample::ACesiumExample()
{
    PrimaryActorTick.bCanEverTick = false;
}

// ==================== 交互示例 ====================

UCLASS()
class YOURPROJECT_API ACesiumInteractionExample : public AActor
{
    GENERATED_BODY()

public:
    ACesiumInteractionExample();

protected:
    virtual void BeginPlay() override;

    UFUNCTION()
    void OnTilesetLoaded(ACesium3DTileset* Tileset);

    UFUNCTION()
    void OnFeatureClicked(FCesium3DTileFeature Feature, FVector WorldPosition);

private:
    void SetupClickDetection();
};

void ACesiumInteractionExample::BeginPlay()
{
    Super::BeginPlay();

    SetupClickDetection();
}

void ACesiumInteractionExample::SetupClickDetection()
{
    APlayerController* PC = GetWorld()->GetFirstPlayerController();
    if (!PC) return;

    // 输入处理
    FInputModeOnlyFromGame InputMode;
    PC->SetInputMode(InputMode);
    PC->bShowMouseCursor = true;

    // 点击检测
    if (APlayerCameraManager* CameraMgr = PC->PlayerCameraManager)
    {
        // 自动处理
    }
}

void ACesiumInteractionExample::OnTilesetLoaded(ACesium3DTileset* LoadedTileset)
{
    UE_LOG(LogTemp, Warning, TEXT("Tileset loaded: %s"), *LoadedTileset->GetName());
}

void ACesiumInteractionExample::OnFeatureClicked(FCesium3DTileFeature Feature, FVector WorldPosition)
{
    FString Name;
    if (Feature.GetPropertyAsString(TEXT("name"), Name))
    {
        UE_LOG(LogTemp, Warning, TEXT("Clicked: %s at %s"), *Name, *WorldPosition.ToString());
    }
}

// ==================== 动态加载示例 ====================

UCLASS()
class YOURPROJECT_API ADynamicTilesetLoader : public AActor
{
    GENERATED_BODY()

public:
    UFUNCTION(BlueprintCallable, Category = "Cesium")
    void LoadTilesetByUrl(const FString& Url);

    UFUNCTION(BlueprintCallable, Category = "Cesium")
    void LoadTilesetByIonAssetId(int64 AssetId);

    UFUNCTION(BlueprintCallable, Category = "Cesium")
    void UnloadAllTilesets();

private:
    TArray<ACesium3DTileset*> LoadedTilesets;
};

void ADynamicTilesetLoader::LoadTilesetByUrl(const FString& Url)
{
    ACesium3DTileset* Tileset = NewObject<ACesium3DTileset>(this);
    Tileset->SetTilesetSource(ECesiumTilesetSource::FromUrl);
    Tileset->SetTilesetURL(Url);
    Tileset->RegisterComponent();

    LoadedTilesets.Add(Tileset);
}

void ADynamicTilesetLoader::LoadTilesetByIonAssetId(int64 AssetId)
{
    ACesium3DTileset* Tileset = NewObject<ACesium3DTileset>(this);
    Tileset->SetTilesetSource(ECesiumTilesetSource::FromIon);
    Tileset->SetIonAssetID(AssetId);
    Tileset->RegisterComponent();

    LoadedTilesets.Add(Tileset);
}

void ADynamicTilesetLoader::UnloadAllTilesets()
{
    for (ACesium3DTileset* Tileset : LoadedTilesets)
    {
        if (Tileset)
        {
            Tileset->DestroyComponent(false);
        }
    }
    LoadedTilesets.Empty();
}

// ==================== 坐标转换示例 ====================

#include "Cesium/Public/CesiumHelpers.h"

void CoordinateExamples()
{
    // 获取 Georeference
    ACesiumGeoreference* Georeference = ACesiumGeoreference::GetDefaultGeoReference(
        GWorld->GetWorld());

    if (!Georeference) return;

    // 经纬度转本地
    FVector LocalPosition = Georeference->ConvertLongitudeLatitudeHeightToLocation(
        116.4074, 39.9042, 0.0);

    // 本地转经纬度
    double Longitude, Latitude, Height;
    Georeference->ConvertLocationToLongitudeLatitudeHeight(
        LocalPosition, Longitude, Latitude, Height);

    UE_LOG(LogTemp, Warning,
        TEXT("Lon: %f, Lat: %f, Height: %f"),
        Longitude, Latitude, Height);
}