// Cesium for Unity 示例脚本
// 放置在 Unity 项目的 Assets/Scripts 目录

using UnityEngine;
using CesiumForUnity;

public class CesiumExample : MonoBehaviour
{
    [Header("Tileset 配置")]
    public string tilesetUrl = "http://localhost:8000/tileset/tileset.json";
    public CesiumTilesetSource tilesetSource = CesiumTilesetSource.FromUrl;

    [Header("Ion Asset ID (可选)")]
    public long ionAssetId = 0;

    private Cesium3DTileset tileset;

    void Start()
    {
        LoadTileset();
    }

    void LoadTileset()
    {
        // 创建 tileset GameObject
        GameObject tilesetObj = new GameObject("3DTileset");
        tilesetObj.transform.SetParent(transform);

        // 添加 tileset 组件
        tileset = tilesetObj.AddComponent<Cesium3DTileset>();

        // 配置
        tileset.tilesetSource = tilesetSource;

        if (ionAssetId > 0)
        {
            tileset.tilesetSource = CesiumTilesetSource.FromIon;
            tileset.ionAssetId = ionAssetId;
        }
        else
        {
            tileset.url = tilesetUrl;
        }

        // 设置地理参考
        CesiumGeoreference georeference = FindObjectOfType<CesiumGeoreference>();
        if (georeference != null)
        {
            georeference.longitude = 116.4074;
            georeference.latitude = 39.9042;
            georeference.height = 0;
        }
    }

    // 射线检测
    void Update()
    {
        if (Input.GetMouseButtonDown(0))
        {
            Ray ray = Camera.main.ScreenPointToRay(Input.mousePosition);
            RaycastHit hit;

            if (Physics.Raycast(ray, out hit))
            {
                Cesium3DTileFeature feature = hit.collider.GetComponent<Cesium3DTileFeature>();
                if (feature != null)
                {
                    Debug.Log("选中: " + feature.GetPropertyString("name"));
                }
            }
        }
    }
}

// 动态加载 tileset 示例
public class DynamicTilesetLoader : MonoBehaviour
{
    public string baseUrl = "http://localhost:8000/tileset/";

    public async void LoadTileset(string url)
    {
        GameObject tilesetObj = new GameObject("DynamicTileset");
        var tileset = tilesetObj.AddComponent<Cesium3DTileset>();

        tileset.tilesetSource = CesiumTilesetSource.FromUrl;
        tileset.url = baseUrl + url;

        await tileset.LoadTileset();
    }

    public void UnloadTileset()
    {
        var tilesets = FindObjectsOfType<Cesium3DTileset>();
        foreach (var tileset in tilesets)
        {
            Destroy(tileset.gameObject);
        }
    }
}

// 自定义样式示例
public class CustomStyler : MonoBehaviour
{
    public Cesium3DTileset tileset;

    void Start()
    {
        if (tileset != null)
        {
            tileset.style = new Cesium.Cesium3DTileStyle
            {
                color = new Cesium.CesiumProperty<Cesium.ConstantPropertyColor>(
                    Cesium.Color.FromCssColorString("#FF0000"))
            };
        }
    }
}

// Cesium Manager 单例
public class CesiumManager : MonoBehaviour
{
    public static CesiumManager Instance { get; private set; }

    public CesiumGeoreference Georeference { get; private set; }
    public CesiumCameraController CameraController { get; private set; }

    void Awake()
    {
        Instance = this;
    }

    void Start()
    {
        Georeference = FindObjectOfType<CesiumGeoreference>();
        CameraController = FindObjectOfType<CesiumCameraController>();
    }

    // 坐标转换
    public Vector3 ToLocalPosition(double longitude, double latitude, double height)
    {
        if (Georeference == null) return Vector3.zero;

        return Georeference.TransformEarthFixedToLocal(
            CesiumMath.ToCartesian(longitude, latitude, height));
    }

    public (double lon, double lat, double height) FromLocalPosition(Vector3 localPosition)
    {
        if (Georeference == null) return (0, 0, 0);

        var earthFixed = Georeference.TransformLocalToEarthFixed(localPosition);
        var cartographic = CesiumCartographic.FromCartesian(earthFixed);

        return (
            CesiumMath.ToDegrees(cartographic.longitude),
            CesiumMath.ToDegrees(cartographic.latitude),
            cartographic.height);
    }
}