import re
from data.mock_data import SEATS, SHOP_INFO

# 予約の簡易ステート管理（本番ではDBを使う）
_pending: dict[str, dict] = {}


def handle_reservation(user_id: str, text: str) -> str:
    """
    予約フローを状態ごとに分岐する。
    状態: なし → awaiting_date → awaiting_count → done
    """
    state = _pending.get(user_id, {})

    if not state:
        # 予約開始
        _pending[user_id] = {"step": "awaiting_date"}
        return (
            "📅 ご予約を承ります！\n\n"
            "ご希望の日時を教えてください。\n"
            "例：5月25日 19時"
        )

    if state["step"] == "awaiting_date":
        _pending[user_id] = {"step": "awaiting_count", "date": text}
        return (
            f"✅ 日時：{text}\n\n"
            f"何名様でお越しですか？\n"
            f"（最大{SEATS['max_per_reservation']}名まで承れます）"
        )

    if state["step"] == "awaiting_count":
        # 数字を抽出
        match = re.search(r"\d+", text)
        count = int(match.group()) if match else None

        if count is None or count < 1 or count > SEATS["max_per_reservation"]:
            return (
                f"⚠️ 1〜{SEATS['max_per_reservation']}の数字でお答えください。\n"
                "例：3"
            )

        date = state["date"]
        del _pending[user_id]  # ステートをリセット

        return (
            f"🎉 ご予約を仮受付しました！\n\n"
            f"📅 日時：{date}\n"
            f"👥 人数：{count}名\n\n"
            f"後ほどお電話にて確定のご連絡をいたします。\n"
            f"📞 {SHOP_INFO['phone']}\n\n"
            "※このデモはモックです。実際の予約は受け付けていません。"
        )

    # 想定外の状態はリセット
    del _pending[user_id]
    return "エラーが発生しました。もう一度「予約」とお送りください。"
