import re
from linebot.v3.messaging import (
    FlexMessage,
    FlexContainer,
    TextMessage,
    QuickReply,
    QuickReplyItem,
    MessageAction,
)
from data.mock_data import SEATS, SHOP_INFO

_pending: dict[str, dict] = {}


def _quick_reply_counts() -> QuickReply:
    items = [
        QuickReplyItem(action=MessageAction(label=f"{n}名", text=f"{n}名"))
        for n in [1, 2, 3, 4, 5, 6]
    ]
    return QuickReply(items=items)


def _confirmed_bubble(date: str, count: int):
    bubble = {
        "type": "bubble",
        "header": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#27ae60",
            "paddingAll": "16px",
            "contents": [
                {
                    "type": "text",
                    "text": "🎉 仮予約を受け付けました",
                    "color": "#ffffff",
                    "weight": "bold",
                    "size": "md",
                }
            ],
        },
        "body": {
            "type": "box",
            "layout": "vertical",
            "spacing": "md",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "contents": [
                        {"type": "text", "text": "日時", "size": "sm", "color": "#888888", "flex": 1},
                        {"type": "text", "text": date, "size": "sm", "color": "#1a1a1a", "flex": 3},
                    ],
                },
                {
                    "type": "box",
                    "layout": "horizontal",
                    "contents": [
                        {"type": "text", "text": "人数", "size": "sm", "color": "#888888", "flex": 1},
                        {"type": "text", "text": f"{count}名様", "size": "sm", "color": "#1a1a1a", "flex": 3},
                    ],
                },
                {"type": "separator"},
                {
                    "type": "text",
                    "text": f"後ほど {SHOP_INFO['phone']} よりご確認のお電話をいたします。",
                    "size": "xs",
                    "color": "#888888",
                    "wrap": True,
                },
                {
                    "type": "text",
                    "text": "※このデモはモックです",
                    "size": "xs",
                    "color": "#aaaaaa",
                },
            ],
        },
    }
    return FlexMessage(
        alt_text="仮予約を受け付けました",
        contents=FlexContainer.from_dict(bubble),
    )


def handle_reservation(user_id: str, text: str):
    state = _pending.get(user_id, {})

    if not state:
        _pending[user_id] = {"step": "awaiting_date"}
        return TextMessage(
            text="📅 ご予約を承ります！\nご希望の日時を教えてください。\n\n例：5月25日 19時",
        )

    if state["step"] == "awaiting_date":
        _pending[user_id] = {"step": "awaiting_count", "date": text}
        return TextMessage(
            text=f"✅ 日時：{text}\n\n何名様でお越しですか？",
            quick_reply=_quick_reply_counts(),
        )

    if state["step"] == "awaiting_count":
        match = re.search(r"\d+", text)
        count = int(match.group()) if match else None

        if count is None or count < 1 or count > SEATS["max_per_reservation"]:
            return TextMessage(
                text=f"⚠️ 1〜{SEATS['max_per_reservation']}の数字でお答えください。",
                quick_reply=_quick_reply_counts(),
            )

        date = state["date"]
        del _pending[user_id]
        return _confirmed_bubble(date, count)

    del _pending[user_id]
    return TextMessage(text="エラーが発生しました。もう一度「予約」とお送りください。")
