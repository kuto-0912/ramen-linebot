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
    QuickReply,
    QuickReplyItem,
    MessageAction,
)
from linebot.v3.webhooks import MessageEvent, TextMessageContent

from handlers.menu import build_menu_message
from handlers.hours import build_hours_message
from handlers.reservation import handle_reservation, _pending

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


def _main_menu_quick_reply() -> QuickReply:
    return QuickReply(items=[
        QuickReplyItem(action=MessageAction(label="🍜 メニュー", text="メニュー")),
        QuickReplyItem(action=MessageAction(label="🕐 営業時間", text="営業時間")),
        QuickReplyItem(action=MessageAction(label="📅 予約する", text="予約")),
    ])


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
        reply = build_menu_message()
    elif intent == "hours":
        reply = build_hours_message()
    elif intent == "reservation" or user_id in _pending:
        reply = handle_reservation(user_id, text)
    else:
        reply = TextMessage(
            text=(
                "こんにちは！ラーメン 一番亭です🍜\n"
                "下のボタンからお選びください👇"
            ),
            quick_reply=_main_menu_quick_reply(),
        )

    with ApiClient(configuration) as api_client:
        line_bot_api = MessagingApi(api_client)
        line_bot_api.reply_message_with_http_info(
            ReplyMessageRequest(
                reply_token=event.reply_token,
                messages=[reply],
            )
        )


@app.route("/", methods=["GET"])
def health_check():
    return "LINE Bot is running!", 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
