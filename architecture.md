# ポモドーロタイマー Web アプリ アーキテクチャ

## ディレクトリ構成

```
1.pomodoro/
├── app.py                  # create_app() ファクトリ + ルート登録
├── models.py               # PomodoroStore（ビジネスロジック＋データ管理）
├── static/
│   ├── css/
│   │   └── style.css       # スタイルシート
│   └── js/
│       ├── timer.js        # タイマーロジック（DOM非依存）
│       └── app.js          # DOM操作・イベントバインド・API通信
├── templates/
│   └── index.html          # メインページテンプレート
└── tests/
    ├── test_app.py         # APIエンドポイントのテスト
    └── test_models.py      # PomodoroStoreのユニットテスト
```

## 技術スタック

| レイヤー | 技術 | 担当 |
|---|---|---|
| サーバー | Flask (Python) | ページ配信、進捗データAPI |
| UI | HTML + CSS (SVG) | レイアウト、円形プログレスリング、ボタン |
| ロジック | JavaScript | カウントダウン制御、状態管理、API通信 |

## 設計方針

### Flask（`app.py`）— 軽量バックエンド

- **ファクトリパターン**: `create_app(config=None)` でアプリインスタンスを生成し、テストごとに独立したインスタンスを利用可能にする
- ルーティング:
  - `GET /` — `index.html` を返す
  - `GET /api/stats` — 今日の進捗（完了数・集中時間）を返す
  - `POST /api/stats` — ポモドーロ完了時に進捗を記録する
- データはインメモリで保持（DB不要）

### データ層（`models.py`）— テスタブルなビジネスロジック

- `PomodoroStore` クラスでデータ管理とロジックを集約
- HTTP層に依存しない純粋なPythonクラスとして設計し、単体テストを容易にする

```python
class PomodoroStore:
    def __init__(self):
        self.sessions = []

    def add_session(self, duration_minutes):
        ...

    def get_today_stats(self):
        ...
        return {"count": ..., "total_minutes": ...}

    def reset(self):
        ...
```

### フロントエンド JavaScript — ロジックとUIの分離

#### `timer.js`（純粋ロジック・DOM非依存）

- タイマーの状態管理: `作業中`（25分）⇄ `休憩中`（5分）の切り替え
- `tick()` メソッドで1秒進め、残り時間を返す（`setInterval` や DOM に依存しない）
- Node.js 上でユニットテスト可能

```javascript
class PomodoroTimer {
    constructor(workMinutes = 25, breakMinutes = 5) { ... }
    start() { ... }
    tick() { ... }
    reset() { ... }
    getState() { ... }  // { phase, remainingSeconds, isRunning }
}
```

#### `app.js`（DOM操作・イベントバインド）

- `PomodoroTimer` インスタンスを生成し、`setInterval` で `tick()` を呼ぶ
- ボタンイベント（開始/一時停止、リセット）の登録
- SVG プログレスリングの `stroke-dashoffset` 更新
- `fetch` による API 通信（進捗の取得・記録）

### CSS（`style.css`）— UIモック再現

- 円形プログレスリング: SVG `<circle>` 2つ（背景グレー＋フォアグラウンド紫）を重ねて実現
- カラーテーマ: 紫系グラデーション背景（`#6C63FF` 系）、白カード
- レスポンシブ: `max-width` でカードのサイズを固定、中央寄せ

## データフロー

```
[ブラウザ]                          [Flask]
  │                                   │
  │  ページ読み込み GET /              │
  │ ─────────────────────────────────> │
  │ <───── index.html 返却 ────────── │
  │                                   │
  │  進捗取得 GET /api/stats           │
  │ ─────────────────────────────────> │
  │ <───── {count: 4, minutes: 100} ─ │
  │                                   │
  │  タイマー動作（JS内で完結）        │
  │  ⏱ 25:00 → 0:00                  │
  │                                   │
  │  完了記録 POST /api/stats          │
  │ ─────────────────────────────────> │
  │ <───── 更新された進捗 ──────────── │
```

## テスタビリティ設計

| 項目 | 設計 | テスト上の効果 |
|---|---|---|
| Flaskアプリ生成 | `create_app()` ファクトリ | テストごとに独立インスタンス生成、状態汚染防止 |
| データ管理 | `models.py` の `PomodoroStore` | HTTP層なしで単体テスト可能 |
| JSタイマー | `timer.js`（ロジック）+ `app.js`（DOM） | Node.js上で純粋ユニットテスト可能 |
| テスト配置 | `tests/` ディレクトリ | 構造化されたテスト管理 |
