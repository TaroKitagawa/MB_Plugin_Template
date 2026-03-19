from pyfbsdk import*

# 名前でキャラクタを探す
def find_character_by_name(character_name):
    for character in FBSystem().Scene.Characters:
        if character.Name == character_name:
            return character
    return None

# 現在のシーンのディレクトリを取得
def get_scene_directory():
    # 現在のシーンのパスを取得
    scene_path = FBApplication().FBXFileName
    # ファイルパスからディレクトリ部分を抽出
    #scene_directory = os.path.dirname(scene_path)
    return scene_path

# 任意の名前に変更
model_name = "Cube"
model = FBFindModelByLabelName(model_name)
# 結果を確認
if model:
    print(f"モデル {model_name} が見つかりました: {model.Name}")
else:
    print(f"モデル {model_name} は見つかりませんでした")


def get_all_cameras():
    cameras = []
    for comp in FBSystem().Scene.Components:
        if isinstance(comp, FBCamera): #キャラクター＝FBCharacter　#コントロールリグ　＝　FBControlSet
            cameras.append(comp)
    return cameras

# 選択しているオブジェクトのリストを返す
def SelectedModelList():
    ModelList = FBModelList()
    FBGetSelectedModels(ModelList)
    return ModelList
