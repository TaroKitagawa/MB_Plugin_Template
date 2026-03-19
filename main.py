from pyfbsdk import *
from pyfbsdk_additions import *

from PySide6.QtWidgets import QApplication

# uiはuiフォルダ内に別で書こう！
from ui.ui import MainWindow
# uiをMBのウィンドウにドッキングするためのクラス
from mb_libs.mb_ui_join import NativeQtWidgetTool

# valiables
toolName = "TemplateTool"   # アプリ名

# ----------------------------
# Tool起動処理
# ----------------------------
gToolName = toolName

gDEVELOPMENT = True

# 開発中は再生成
if gDEVELOPMENT:
    FBDestroyToolByName(gToolName)

# QApplication確保
app = QApplication.instance()
if not app:
    app = QApplication([])

# Tool生成 or 再利用
if gToolName in FBToolList:
    tool = FBToolList[gToolName]
    ShowTool(tool)
else:
    tool = NativeQtWidgetTool(gToolName, MainWindow)
    FBAddTool(tool)
    ShowTool(tool)
