# ポモドーロタイマー 実装機能一覧

## バックエンド（Python / Flask）

| # | 機能 | ファイル | 概要 |
|---|---|---|---|
| B-1 | アプリファクトリ | `app.py` | `create_app()` でFlaskインスタンスを生成、ルート登録 |
| B-2 | ページ配信 | `app.py` | `GET /` で `index.html` を返す |
| B-3 | 進捗取得API | `app.py` | `GET /api/stats` で今日の完了数・集中時間をJSON返却 |
| B-4 | 進捗記録API | `app.py` | `POST /api/stats` でポモドーロ完了を記録、更新後の進捗を返却 |
| B-5 | セッション記録 | `models.py` | `PomodoroStore.add_session()` — 完了時刻と作業時間を保存 |
| B-6 | 今日の統計算出 | `models.py` | `PomodoroStore.get_today_stats()` — 今日分のみフィルタして完了数・合計時間を返す |
| B-7 | データリセット | `models.py` | `PomodoroStore.reset()` — 全セッション消去 |

## フロントエンド — JavaScript

| # | 機能 | ファイル | 概要 |
|---|---|---|---|
| F-1 | タイマー初期化 | `timer.js` | 作業時間（25分）・休憩時間（5分）を設定してインスタンス生成 |
| F-2 | カウントダウン | `timer.js` | `tick()` で残り秒数を1秒減算、0到達で完了判定 |
| F-3 | 開始/一時停止 | `timer.js` | `start()` / `pause()` で `isRunning` 状態を切り替え |
| F-4 | リセット | `timer.js` | `reset()` で残り時間を初期値に戻し、停止状態にする |
| F-5 | フェーズ切替 | `timer.js` | 作業完了→休憩、休憩完了→作業に自動切替 |
| F-6 | 状態取得 | `timer.js` | `getState()` で現在のフェーズ・残り秒数・動作状態を返す |
| F-7 | タイマー表示更新 | `app.js` | `setInterval` で毎秒 `tick()` を呼び、`MM:SS` 表示を更新 |
| F-8 | プログレスリング更新 | `app.js` | 残り時間に応じてSVG `stroke-dashoffset` を計算・反映 |
| F-9 | ボタンイベント登録 | `app.js` | 「開始」「リセット」ボタンにクリックイベントをバインド |
| F-10 | フェーズ表示切替 | `app.js` | 「作業中」「休憩中」のラベルをフェーズに応じて切替 |
| F-11 | 進捗取得 | `app.js` | ページ読み込み時に `GET /api/stats` で進捗を取得して表示 |
| F-12 | 進捗記録 | `app.js` | 作業完了時に `POST /api/stats` で記録し、表示を更新 |

## フロントエンド — UI / HTML / CSS

| # | 機能 | ファイル | 概要 |
|---|---|---|---|
| U-1 | ページレイアウト | `index.html` | カード型レイアウト、タイトルバー（ポモドーロタイマー） |
| U-2 | タイマー表示エリア | `index.html` | `MM:SS` テキストとSVG円形プログレスリング |
| U-3 | 操作ボタン | `index.html` | 「開始」「リセット」ボタン |
| U-4 | 進捗表示エリア | `index.html` | 「今日の進捗」セクション（完了数・集中時間） |
| U-5 | 円形プログレスリング | `style.css` | SVG `<circle>` 2層（背景灰色＋前景紫）で実現 |
| U-6 | カラーテーマ | `style.css` | 紫系グラデーション背景、白カード、ボタン配色 |
| U-7 | ボタンスタイル | `style.css` | 「開始」は塗りボタン、「リセット」はアウトラインボタン |
| U-8 | レスポンシブ配置 | `style.css` | カード中央寄せ、`max-width` によるサイズ制御 |

## テスト

| # | 機能 | ファイル | 概要 |
|---|---|---|---|
| T-1 | PomodoroStore単体テスト | `test_models.py` | セッション追加、統計算出、リセットの検証 |
| T-2 | APIエンドポイントテスト | `test_app.py` | `GET /`、`GET /api/stats`、`POST /api/stats` の検証 |
