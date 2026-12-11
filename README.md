# To-Cooking — 65%教材

To本体とは別フォルダーに展開してください。既存Toへの上書きは禁止です。Router/Loader/Manager/ConversionJsonHandlerは料理教材用に縮小した新規実装で、元のToの全文ではありません。

## 提供済み
料理の定型入力→JSON、保存、検索、整形、既存の汎用Editor。Editorの保存はブラウザ内でありAPI接続は未実装。

## 課題
TODOのある ai_server.py、routes_knowledge.py、ChatHandler.py、AiChatPanel.tsx、AiChatMessageList.tsx、App.tsx を完成させる。React/Viteの起動設定も課題。APIはローカル限定で実習する。

## Pythonテスト
ZIP展開後、To-Cooking直下で `python -m unittest discover -s tests -v`。

## 接続仕様
KnowledgeManager(base_dir=Path('backend').resolve()) と format_knowledge を KnowledgeRoutesManager に注入する。convert(message) → dict、save(document) → ファイル名、read(name) → dict、preview(document) → 表示用dict、search(query) → items等のdict。入力は料理名：カレー、材料：玉ねぎ、鶏肉（料理名と材料は別行）。保存先は backend/knowledge/recipes。
ConversionJsonHandlerは request または文字列を受け取り、knowledge_note と data.document を返す。UIには initialDocument として渡す。

65%は教材の配分であり実測値ではない。Reactビルド・FastAPI接続は未実装、友達の課題。
