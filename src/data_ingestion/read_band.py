import rasterio
from src.config.config import RAW_DATA_DIR

band_path = RAW_DATA_DIR / "satellite" / "B04.jp2"

with rasterio.open(band_path) as src:
    print("Width :", src.width)
    print("Height :", src.height)
    print("Bands :", src.count)
    print("CRS :", src.crs)
    print("Resolution :", src.res)