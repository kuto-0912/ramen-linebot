from data.mock_data import BUSINESS_HOURS, SHOP_INFO


def build_hours_message() -> str:
    lines = [f"🕐 営業時間のご案内\n"]

    for day, hours in BUSINESS_HOURS.items():
        lines.append(f"【{day}】{hours}")

    lines.append(f"\n📞 お電話：{SHOP_INFO['phone']}")
    lines.append(f"📍 住所：{SHOP_INFO['address']}")
    return "\n".join(lines)
