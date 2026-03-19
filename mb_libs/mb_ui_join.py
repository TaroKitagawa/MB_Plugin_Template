# このクラスを入れないとMBでUIが結合できないぞ！

from pyfbsdk import *
from pyfbsdk_additions import *

from shiboken6 import getCppPointer

# MainWindowは外から渡すようにする（これ重要）
class NativeWidgetHolder(FBWidgetHolder):
    def __init__(self, widget_class):
        super().__init__()
        self.widget_class = widget_class

    def WidgetCreate(self, pWidgetParent):
        self.mNativeQtWidget = self.widget_class()
        return getCppPointer(self.mNativeQtWidget)[0]


class NativeQtWidgetTool(FBTool):
    def __init__(self, name, widget_class):
        super(NativeQtWidgetTool, self).__init__(name)

        self.mNativeWidgetHolder = NativeWidgetHolder(widget_class)
        self.BuildLayout()

        self.StartSizeX = 500
        self.StartSizeY = 800

    def BuildLayout(self):
        x = FBAddRegionParam(0, FBAttachType.kFBAttachLeft, "")
        y = FBAddRegionParam(0, FBAttachType.kFBAttachTop, "")
        w = FBAddRegionParam(0, FBAttachType.kFBAttachRight, "")
        h = FBAddRegionParam(0, FBAttachType.kFBAttachBottom, "")

        self.AddRegion("main", "main", x, y, w, h)
        self.SetControl("main", self.mNativeWidgetHolder)
