# 🍜 ラーメン屋 LINE Bot デモ

飲食店（ラーメン屋）向けのLINE Botポートフォリオ作品です。  
Flask + LINE Messaging APIを使って、メニュー案内・営業時間・席予約機能を実装しています。

---

## 機能一覧

| キーワード | 動作 |
|---|---|
| 「メニュー」「ラーメン」など | メニュー一覧を返信 |
| 「営業時間」「何時」など | 営業時間・定休日・住所を返信 |
| 「予約」「席」など | 会話形式で予約情報を受付（モック） |
| その他 | 使い方ガイドを返信 |

### 予約フロー（モック）

```
ユーザー：予約
  Bot：ご希望の日時を教えてください

ユーザー：5月25日 19時
  Bot：何名様でお越しですか？

ユーザー：3名
  Bot：仮予約を受け付けました（確認電話の案内）
```

---

## 技術スタック

| 項目 | 内容 |
|---|---|
| 言語 | Python 3.9 |
| フレームワーク | Flask 3.0 |
| LINE SDK | line-bot-sdk 3.11 |
| デプロイ | Render（無料プラン） |
| 環境変数管理 | python-dotenv |

---

## ディレクトリ構成

```
ramen-linebot/
├── app.py              # メインアプリ（Webhookエンドポイント・キーワード判定）
├── handlers/
│   ├── menu.py         # メニュー案内
│   ├── hours.py        # 営業時間案内
│   └── reservation.py  # 予約受付（会話ステート管理）
├── data/
│   └── mock_data.py    # 店舗情報・メニューのモックデータ
├── requirements.txt
├── Procfile            # Render用起動設定
└── .env.example        # 環境変数のサンプル
```

---

## ローカルでの動かし方

### 1. リポジトリをクローン

```bash
git clone https://github.com/kuto-0912/ramen-linebot.git
cd ramen-linebot
```

### 2. 仮想環境を作成・有効化

```bash
python3 -m venv venv
source venv/bin/activate  # Windowsの場合: venv\Scripts\activate
```

### 3. ライブラリをインストール

```bash
pip install -r requirements.txt
```

### 4. 環境変数を設定

```bash
cp .env.example .env
```

`.env` を開いて、LINE Developersで取得したキーを入力：

```
LINE_CHANNEL_SECRET=あなたのチャンネルシークレット
LINE_CHANNEL_ACCESS_TOKEN=あなたのチャンネルアクセストークン
```

### 5. サーバーを起動

```bash
python3 app.py
```

### 6. ngrokでLINEと接続（ローカルテスト時）

```bash
ngrok http 5000
```

表示されたURLの末尾に `/callback` を付けてLINE DevelopersのWebhook URLに設定します。  
例：`https://xxxx.ngrok.io/callback`

---

## Renderへのデプロイ手順

1. [Render](https://render.com) にサインアップ
2. 「New → Web Service」でこのリポジトリを接続
3. 以下を設定：
   - **Build Command**：`pip install -r requirements.txt`
   - **Start Command**：`gunicorn app:app`
4. 「Environment Variables」に `.env` の内容を入力
5. デプロイ完了後、発行されたURLを LINE DevelopersのWebhook URLに設定

---

## 環境変数

| 変数名 | 説明 | 取得場所 |
|---|---|---|
| `LINE_CHANNEL_SECRET` | チャンネルシークレット | LINE Developers Console |
| `LINE_CHANNEL_ACCESS_TOKEN` | チャンネルアクセストークン | LINE Developers Console |

---

## 注意事項

- このBotはポートフォリオ用のデモです
- 予約機能はモックのため、実際の予約は受け付けていません
- モックデータは `data/mock_data.py` で自由に変更できます

---

## 作者

**kuto-0912**  
ポートフォリオ：制作中
