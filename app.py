import os
from flask import Flask, request, abort
from dotenv import load_dotenv

from linebot.v3 import WebhookHandler
from linebot.v3.exceptions import InvalidSignatureError
from linebot.v3.messaging import (
    ApiClient,
    Configuration,
    MessagingApi,
    ReplyMessageRequest,
    TextMessage,
)
from linebot.v3.webhooks import MessageEvent, TextMessageContent

from handlers.menu import build_menu_message
from handlers.hours import build_hours_message
from handlers.reservation import handle_reservation

load_dotenv()

app = Flask(__name__)

configuration = Configuration(access_token=os.environ["LINE_CHANNEL_ACCESS_TOKEN"])
handler = WebhookHandler(os.environ["LINE_CHANNEL_SECRET"])

MENU_KEYWORDS = ["メニュー", "ラーメン", "料理", "食べ物", "何がある"]
HOURS_KEYWORDS = ["営業時間", "何時", "定休", "休み", "open", "close"]
RESERVATION_KEYWORDS = ["予約", "席", "reserve", "よやく"]


def classify(text: str) -> str:
    lower = text.lower()
    if any(k in lower for k in MENU_KEYWORDS):
        return "menu"
    if any(k in lower for k in HOURS_KEYWORDS):
        return "hours"
    if any(k in lower for k in RESERVATION_KEYWORDS):
        return "reservation"
    return "unknown"


@app.route("/callback", methods=["POST"])
def callback():
    signature = request.headers.get("X-Line-Signature", "")
    body = request.get_data(as_text=True)

    try:
        handler.handle(body, signature)
    except InvalidSignatureError:
        abort(400)

    return "OK"


@handler.add(MessageEvent, message=TextMessageContent)
def handle_message(event: MessageEvent):
    user_id = event.source.user_id
    text = event.message.text.strip()
    intent = classify(text)

    if intent == "menu":
        reply_text = build_menu_message()
    elif intent == "hours":
        reply_text = build_hours_message()
    elif intent == "reservation":
        reply_text = handle_reservation(user_id, text)
    else:
        # 予約フロー中かどうかチェック
        from handlers.reservation import _pending
        if user_id in _pending:
            reply_text = handle_reservation(user_id, text)
        else:
            reply_text = (
                "こんにちは！ラーメン 一番亭のLINE Botです🍜\n\n"
                "以下のキーワードでお答えできます：\n"
                "・「メニュー」→ メニュー一覧\n"
                "・「営業時間」→ 営業時間・定休日\n"
                "・「予約」→ 席のご予約"
            )

    with ApiClient(configuration) as api_client:
        line_bot_api = MessagingApi(api_client)
        line_bot_api.reply_message_with_http_info(
            ReplyMessageRequest(
                reply_token=event.reply_token,
                messages=[TextMessage(text=reply_text)],
            )
        )


@app.route("/", methods=["GET"])
def health_check():
    return "LINE Bot is running!", 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
