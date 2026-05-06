import os
import sys

# Point GDAL_DATA at the rasterio gdal_data bundled inside the .app
_base = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
_gdal_data = os.path.join(_base, 'rasterio', 'gdal_data')
if os.path.isdir(_gdal_data):
    os.environ['GDAL_DATA'] = _gdal_data
