from linebot.v3.messaging import FlexMessage, FlexContainer
from data.mock_data import MENU, SHOP_INFO
import json


def build_menu_message() -> FlexMessage:
    bubbles = []

    for item in MENU:
        bubble = {
            "type": "bubble",
            "size": "kilo",
            "body": {
                "type": "box",
                "layout": "vertical",
                "spacing": "sm",
                "contents": [
                    {
                        "type": "text",
                        "text": item["name"],
                        "weight": "bold",
                        "size": "md",
                        "color": "#1a1a1a",
                    },
                    {
                        "type": "text",
                        "text": f"¥{item['price']:,}（税込）",
                        "size": "sm",
                        "color": "#c0392b",
                        "weight": "bold",
                    },
                ],
            },
        }
        if item["desc"]:
            bubble["body"]["contents"].append(
                {
                    "type": "text",
                    "text": item["desc"],
                    "size": "xs",
                    "color": "#888888",
                    "wrap": True,
                }
            )
        bubbles.append(bubble)

    carousel = {
        "type": "carousel",
        "contents": bubbles,
    }

    return FlexMessage(
        alt_text=f"{SHOP_INFO['name']} メニュー一覧",
        contents=FlexContainer.from_dict(carousel),
    )
