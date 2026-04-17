# ポモドーロタイマー 段階的実装計画

## Step 1: バックエンド基盤（モデル＋テスト）

**対象機能:** B-5, B-6, B-7, T-1

| ファイル | 内容 |
|---|---|
| `1.pomodoro/models.py` | `PomodoroStore` クラス（`add_session`, `get_today_stats`, `reset`） |
| `1.pomodoro/tests/test_models.py` | PomodoroStore の単体テスト |

**完了基準:** `pytest test_models.py` が全て通る

---

## Step 2: Flask API エンドポイント＋テスト

**対象機能:** B-1, B-2, B-3, B-4, T-2

| ファイル | 内容 |
|---|---|
| `1.pomodoro/app.py` | `create_app()` ファクトリ、`GET /`、`GET /api/stats`、`POST /api/stats` |
| `1.pomodoro/tests/test_app.py` | API エンドポイントのテスト |

**完了基準:** `pytest test_app.py` が全て通る（`index.html` は仮テンプレートでOK）

---

## Step 3: UI テンプレート＋スタイリング

**対象機能:** U-1 〜 U-8

| ファイル | 内容 |
|---|---|
| `1.pomodoro/templates/index.html` | カード型レイアウト、SVG プログレスリング、ボタン、進捗表示エリア |
| `1.pomodoro/static/css/style.css` | 紫系テーマ、円形プログレスリング、ボタンスタイル、レスポンシブ配置 |

**完了基準:** `flask run` でページが表示され、モック画像と同等の見た目になる（まだ動作はしない）

---

## Step 4: タイマーロジック（JavaScript）

**対象機能:** F-1 〜 F-6

| ファイル | 内容 |
|---|---|
| `1.pomodoro/static/js/timer.js` | `PomodoroTimer` クラス（`start`, `pause`, `tick`, `reset`, `getState`、フェーズ切替） |

**完了基準:** DOM 非依存のロジックとして完成

---

## Step 5: DOM 連携＋API 通信

**対象機能:** F-7 〜 F-12

| ファイル | 内容 |
|---|---|
| `1.pomodoro/static/js/app.js` | `setInterval` によるタイマー表示更新、SVG 更新、ボタンイベント登録、`fetch` による進捗取得・記録 |

**完了基準:** ブラウザ上でタイマーが動作し、完了時にサーバーへ記録され、進捗が画面に反映される

---

## 実装順序

```
Step 1 → Step 2 → Step 3 → Step 4 → Step 5
 モデル     API      UI静的    JSロジック   統合
```

- Step 1→2: バックエンドをテスト駆動で固める
- Step 3: 見た目を先に作る
- Step 4→5: 動きを付けて統合する
- 各ステップ完了後に動作確認とテストを実施する
