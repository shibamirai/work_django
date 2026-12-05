# Python Django 本格入門 補足資料

## CHAPTER 1 開発を始める準備

### 1-3 開発環境の準備 (MinicondaでPython環境を構築)

Miniconda は環境構築が簡単ですが、機械学習以外の仕事の現場ではあまり使われないため、Python のインストールおよび仮想環境の構築は公式の方法で行います。

- [Windows 環境の Python](https://libertytree-seek.com/contents/setup-tools/1265/)
- [MacOS 環境の Python](https://www.python.jp/install/macos/index.html)

この方法の場合、仮想環境はディレクトリごとに用意します。ですので「1-3-2」の 仮想環境の構築と「1-3-3」の Django のインストールは行わず、「1-4-3」でワークスペースを作成した後、そのワークスペースのフォルダで仮想環境を作成・有効化してから Django のインストールを行ってください。

その他、VS Code の設定などはテキスト通りで構いません。

## CHAPTER 2 Django プロジェクトの作成
## CHAPTER 3 基本的なデータ操作 (CRUD 処理)
## CHAPTER 4 ユーザーへの通知 (Message フレームワーク)

### 4-3 画像ファイルの登録方法

MEDIA_ROOT の指定で `os.path.join()` が使用されていますが、Django 3.1 以降の settings.py ではデフォルトで os モジュールではなく pathlib が使用されているため、パスの指定には pathlib を使った方法（BASE_DIR / 'media'）にした方がいいでしょう。

```python
# import os     <-- os モジュールのインポートは不要

・・・既存コード・・・
# メディアファイルのURL
MEDIA_URL = '/media/'
# メディアファイルの保存先を指定
MEDIA_ROOT = BASE_DIR / 'media'
・・・既存コード・・・
```

## CHAPTER 5 入力フォーム (ウィジェット・バリデーション)
## CHAPTER 6 Django 管理画面の使い方
## CHAPTER 7 メニュー画面の作成とデータの表示

### 7-2 静的ページの作成 (TemplateView の使用)

テンプレートファイルのディレクトリ設定も os.path.join ではなく pathlib の書き方にしましょう。

```python
TEMPLATES = [
    {
        ・・・既存コード・・・
        'DIRS': [BASE / 'templates'],
        ・・・既存コード・・・
    }
]
```

### 7-3 データ一覧・詳細表示 (ListView・DetailViewの活用)

sqlite3 コマンドを Windows で使用するには SQLite CLI をインストールする必要があります（Miniconda を使用している場合はすでにインストールされています。Mac には標準でインストールされています）。下記に従ってインストールしておいてください。

[SQLite3インストールガイド](https://zenn.dev/enlog/articles/cc37c08f4b6d3f)

※ SQLite をインストールしなくても VS Code の拡張機能で SQLite の操作をできるもの（SQLite3 Editor など）を使うこともできます。

## CHAPTER 8 データの登録・更新・削除　(更新系処理)
## CHAPTER 9 データ分析の実装
## CHAPTER 10 認証と認可
## CHAPTER 11 データベース操作 (ORM の活用)

### 11-2 データの取得（全件・1件・条件検索）

- リスト11.11 は views.py ではなく urls.py です
- リスト11.16 の34行目は、見かけ上''(シングルクォーテーション)の対がずれているため、VSCode 等のエディタでエラーが表示されます。ですが実際には Django のテンプレートエンジンによって `{% url 'students_where' %}` の部分が先に変換され、最終的には `onclick="location.href='/exe04/students/'"` のように正常な HTML に置き換わるため、エラーは無視してください

## APPENDIX 1 HTML の効率的な管理 (テンプレートの継承)
## APPENDIX 2 アプリ品質の向上 (テストの基礎)
## APPENDIX 3 データ表示の改善 (ページネーション)
