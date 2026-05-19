from linebot.v3.messaging import FlexMessage, FlexContainer
from data.mock_data import BUSINESS_HOURS, SHOP_INFO


def build_hours_message() -> FlexMessage:
    hour_rows = []
    for day, hours in BUSINESS_HOURS.items():
        hour_rows.append(
            {
                "type": "box",
                "layout": "horizontal",
                "contents": [
                    {
                        "type": "text",
                        "text": day,
                        "size": "sm",
                        "color": "#888888",
                        "flex": 2,
                    },
                    {
                        "type": "text",
                        "text": hours,
                        "size": "sm",
                        "color": "#1a1a1a",
                        "flex": 5,
                        "wrap": True,
                    },
                ],
                "margin": "sm",
            }
        )

    bubble = {
        "type": "bubble",
        "header": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#c0392b",
            "paddingAll": "16px",
            "contents": [
                {
                    "type": "text",
                    "text": "🕐 営業時間",
                    "color": "#ffffff",
                    "weight": "bold",
                    "size": "lg",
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
                    "layout": "vertical",
                    "spacing": "xs",
                    "contents": hour_rows,
                },
                {"type": "separator"},
                {
                    "type": "box",
                    "layout": "vertical",
                    "spacing": "xs",
                    "contents": [
                        {
                            "type": "text",
                            "text": f"📞 {SHOP_INFO['phone']}",
                            "size": "sm",
                            "color": "#1a1a1a",
                        },
                        {
                            "type": "text",
                            "text": f"📍 {SHOP_INFO['address']}",
                            "size": "sm",
                            "color": "#1a1a1a",
                            "wrap": True,
                        },
                    ],
                },
            ],
        },
    }

    return FlexMessage(
        alt_text="営業時間のご案内",
        contents=FlexContainer.from_dict(bubble),
    )
