# my-ai-stock-app（AI投資秘書 PRO）

日本株の注目銘柄を毎日スキャンし、ランキングをLINEへ配信する個人用ツールです。

対象の25銘柄について株価データを取得し、RSI、25日移動平均線との乖離、出来高の変化からスコアリングして、注目ランキングTOP10と簡易な解析コメントを生成します。

## 構成

- `my_stock_app.py`：StreamlitのWeb画面。ボタンを押すとランキングを生成し、LINEへ配信します
- `daily_batch.py`：バッチ版。ランキングを生成してLINEへ配信します
- `.github/workflows/daily_report.yml`：GitHub Actionsによる定期実行（毎日08:30 JST、手動実行も可能）
- `.devcontainer/`：開発用コンテナ設定（Python 3.11、Streamlitを8501番ポートで起動）

## セットアップ

Python 3.9以上を用意し、依存関係をインストールします。

```bash
pip install -r requirements.txt
```

LINE配信には、LINE Messaging APIのチャネルアクセストークンを環境変数 `LINE_TOKEN` に設定します。GitHub ActionsではSecretsから渡しています。

認証情報はコードに書かず、環境変数やSecretsで扱ってください。

## 実行方法

### Web画面（Streamlit）

```bash
streamlit run my_stock_app.py
```

ブラウザで `http://localhost:8501` を開きます。画面のボタンを押すと、ランキング生成とLINEへの一斉配信が実行されるため、動作確認の際は注意してください。

### バッチ

```bash
LINE_TOKEN=<チャネルアクセストークン> python daily_batch.py
```

`LINE_TOKEN` が未設定の場合、配信は行われずエラーが表示されます。

### 自動実行

GitHub Actionsが毎日08:30（JST）に `daily_batch.py` を実行します。Actions画面から手動実行もできます。

## テスト

自動テストは未整備です。現状の確認方法は次のとおりです。

- 構文確認：`python -m py_compile my_stock_app.py daily_batch.py`
- Web画面：Streamlitを起動し、画面が表示されることを確認する（ボタンを押すとLINE配信される点に注意）
- バッチ：`LINE_TOKEN` 未設定で実行し、配信されずにエラー表示で終わることを確認する

確認の実施結果は `docs/agent-handoff.md` に記録します。

## 注意

- 株価データはyfinance経由で取得します。データの遅延や欠損があり得ます
- ランキングやコメントは投資助言ではありません。投資判断は自己責任でお願いします

## 開発

共同作業のルールは `AGENTS.md`、現在の引き継ぎは `docs/agent-handoff.md` を参照してください。
