import rasterio

image_path = "data/raw/satellite/sample/sample.tif"

dataset = rasterio.open(image_path)

print("Width :", dataset.width)
print("Height :", dataset.height)
print("Bands :", dataset.count)
print("CRS :", dataset.crs)
print("Resolution :", dataset.res)