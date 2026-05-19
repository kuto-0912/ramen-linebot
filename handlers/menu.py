from data.mock_data import MENU, SHOP_INFO


def build_menu_message() -> str:
    lines = [f"🍜 {SHOP_INFO['name']} メニュー\n"]

    for item in MENU:
        line = f"・{item['name']}　¥{item['price']:,}"
        if item["desc"]:
            line += f"\n　{item['desc']}"
        lines.append(line)

    lines.append("\n※価格はすべて税込みです")
    return "\n".join(lines)
