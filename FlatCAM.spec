# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import collect_data_files, collect_submodules

block_cipher = None

# Collect non-Python data files from packages that load resources at runtime
extra_datas = (
    collect_data_files('vispy') +
    collect_data_files('matplotlib') +
    collect_data_files('PyQt5') +
    collect_data_files('reportlab') +
    collect_data_files('svglib') +
    collect_data_files('ezdxf') +
    collect_data_files('rasterio')
)

tcl_hidden_imports = [
    'tclCommands.TclCommand',
    'tclCommands.TclCommandAddCircle',
    'tclCommands.TclCommandAddPolygon',
    'tclCommands.TclCommandAddPolyline',
    'tclCommands.TclCommandAddRectangle',
    'tclCommands.TclCommandAlignDrill',
    'tclCommands.TclCommandAlignDrillGrid',
    'tclCommands.TclCommandBbox',
    'tclCommands.TclCommandBounds',
    'tclCommands.TclCommandClearShell',
    'tclCommands.TclCommandCncjob',
    'tclCommands.TclCommandCopperClear',
    'tclCommands.TclCommandCutout',
    'tclCommands.TclCommandDelete',
    'tclCommands.TclCommandDrillcncjob',
    'tclCommands.TclCommandExportDXF',
    'tclCommands.TclCommandExportExcellon',
    'tclCommands.TclCommandExportGcode',
    'tclCommands.TclCommandExportGerber',
    'tclCommands.TclCommandExportSVG',
    'tclCommands.TclCommandExteriors',
    'tclCommands.TclCommandFollow',
    'tclCommands.TclCommandGeoCutout',
    'tclCommands.TclCommandGeoUnion',
    'tclCommands.TclCommandGetNames',
    'tclCommands.TclCommandGetPath',
    'tclCommands.TclCommandGetSys',
    'tclCommands.TclCommandHelp',
    'tclCommands.TclCommandImportSvg',
    'tclCommands.TclCommandInteriors',
    'tclCommands.TclCommandIsolate',
    'tclCommands.TclCommandJoinExcellon',
    'tclCommands.TclCommandJoinGeometry',
    'tclCommands.TclCommandListSys',
    'tclCommands.TclCommandMillDrills',
    'tclCommands.TclCommandMillSlots',
    'tclCommands.TclCommandMirror',
    'tclCommands.TclCommandNew',
    'tclCommands.TclCommandNewExcellon',
    'tclCommands.TclCommandNewGeometry',
    'tclCommands.TclCommandNewGerber',
    'tclCommands.TclCommandNregions',
    'tclCommands.TclCommandOffset',
    'tclCommands.TclCommandOpenDXF',
    'tclCommands.TclCommandOpenExcellon',
    'tclCommands.TclCommandOpenGCode',
    'tclCommands.TclCommandOpenGerber',
    'tclCommands.TclCommandOpenProject',
    'tclCommands.TclCommandOpenSVG',
    'tclCommands.TclCommandOptions',
    'tclCommands.TclCommandPaint',
    'tclCommands.TclCommandPanelize',
    'tclCommands.TclCommandPlotAll',
    'tclCommands.TclCommandPlotObjects',
    'tclCommands.TclCommandQuit',
    'tclCommands.TclCommandSaveProject',
    'tclCommands.TclCommandSaveSys',
    'tclCommands.TclCommandScale',
    'tclCommands.TclCommandSetActive',
    'tclCommands.TclCommandSetOrigin',
    'tclCommands.TclCommandSetPath',
    'tclCommands.TclCommandSetSys',
    'tclCommands.TclCommandSkew',
    'tclCommands.TclCommandSubtractPoly',
    'tclCommands.TclCommandSubtractRectangle',
    'tclCommands.TclCommandVersion',
    'tclCommands.TclCommandWriteGCode',
]

a = Analysis(
    ['FlatCAM.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('assets',       'assets'),
        ('locale',       'locale'),
        ('preprocessors','preprocessors'),
        ('defaults.py',  '.'),
    ] + extra_datas,
    hiddenimports=tcl_hidden_imports + [
        # vispy PyQt5 backend
        'vispy.app.backends._pyqt5',
        'vispy.app.backends._qt',
        'vispy.visuals.transforms',
        'vispy.glsl',
        # shapely
        'shapely.geometry',
        'shapely.affinity',
        'shapely.ops',
        # rasterio
        'rasterio.control',
        'rasterio.crs',
        'rasterio.sample',
        'rasterio.vrt',
        # ortools
        'ortools.constraint_solver.pywrapcp',
        # misc
        'dill',
        'simplejson',
        'svg.path',
        'qrcode',
        'freetype',
        'fontTools',
        'ezdxf',
        'reportlab',
        'svglib',
        'serial',
        'lxml',
        'lxml.etree',
        'lxml._elementpath',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=['hooks/rthook_gdal.py'],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='FlatCAM',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='assets/resources/flatcam.icns',
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=False,
    name='FlatCAM',
)

app = BUNDLE(
    coll,
    name='FlatCAM.app',
    icon='assets/resources/flatcam.icns',
    bundle_identifier='org.flatcam.beta',
    info_plist={
        'NSHighResolutionCapable': True,
        'NSPrincipalClass': 'NSApplication',
        'CFBundleShortVersionString': '8.994',
        'CFBundleName': 'FlatCAM',
    },
)
