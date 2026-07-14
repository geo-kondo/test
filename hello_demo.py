"""Claude Code一巡デモ用サンプルスクリプト。

GitHub手動運用ガイド（20260603）の5章〜7章の流れを
Claude Codeが代行するデモとして追加したファイル。
"""


def greet(name: str) -> str:
    """名前を受け取って挨拶文を返す。"""
    return f"こんにちは、{name}さん！"


if __name__ == "__main__":
    print(greet("ジオ・サーチ"))
