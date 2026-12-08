# Agent handoff（引き継ぎメモ）

最終更新：2026-12-08（ダニラド）

## 現在の状態

- GitHubを共有ハブにする連携運用を開始した。スマホのダニラドとパソコン（VS Code）のClaudeが、Issue・ブランチ・PRとこのメモで引き継ぐ。
- PR #1（連携運用の土台）はマージ済み。`AGENTS.md`、`CLAUDE.md`、このメモが `main` に入っている。
- Issue #2への対応として、コードと設定の読み取り（静的確認）で実行方法とテスト方法を特定し、`README.md` の追加とこのメモの更新をPRで提出した。コード実行による確認はまだ行っていない。
- アプリは日本株25銘柄のスキャナーで、ランキングTOP10をLINEへ配信する。Web画面はStreamlit、バッチはGitHub Actionsで毎日08:30 JSTに実行される。

## 決めたこと

- 変更はブランチ＋PRで行い、`main` へ直接pushしない。
- Issue、PR、引き継ぎメモは原則日本語、日時はJST。
- マージはユーザーの承認後。
- ダニラド側でコード実行を伴う確認をする場合は、ユーザーの明示的な許可を得てから行う。
- 認証情報は環境変数やSecretsで扱う方針に統一する。現状の見直しは別タスクとする。

## 次にやること

1. Issue #2対応PRのレビューとマージ。
2. コード実行による動作確認（構文確認、Streamlit起動、バッチの未設定時エラー表示）。実施したら結果をこのメモに記録する。
3. 認証情報の扱いの見直し（環境変数への統一）。
4. 自動テストの整備を検討する。

## 確認済みコマンド

静的確認（コードと設定の読み取り）で特定したもの。実行確認は未実施。

- セットアップ：`pip install -r requirements.txt`
- Web画面：`streamlit run my_stock_app.py`（開発コンテナの起動設定で確認。8501番ポート）
- バッチ：`python daily_batch.py`（GitHub Actions設定で確認。環境変数 `LINE_TOKEN` が必要）
- 構文確認：`python -m py_compile my_stock_app.py daily_batch.py`（未実施）

## 未確認事項

- コード実行による動作確認の結果
- `my_stock_app.py` 側の `LINE_TOKEN` の受け渡し方法の統一
- `requirements.txt` の重複行と、現行コードで未使用の依存（scikit-learn、plotly）の整理要否
- Pythonバージョンの統一（GitHub Actionsは3.9、開発コンテナは3.11）

## 検証ログ

- 2026-12-08：ダニラドがGitHub経由でリポジトリの読み取りを確認（コミット履歴、ファイル一覧、Issue一覧）。コードの実行はしていない。
- 2026-12-08：ダニラドが `my_stock_app.py`、`daily_batch.py`、`requirements.txt`、GitHub Actions設定、開発コンテナ設定を読み取り、実行方法とテスト方法を静的に確認した。コードの実行はしていない。
