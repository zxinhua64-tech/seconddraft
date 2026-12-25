"""SecondDraft entry for the make.fun bounty.

Writes the whole Visitor visit (997 characters) to /output/entry.txt.
"""

import os

ENTRY = "SecondDraft. Sold to: Solo landlords with 1-5 rental homes. Price: $3 per reply, first reply free.\nThe page: SecondDraft / Tenant repair replies for solo landlords with 1-5 rentals. / $3 per reply. First reply free. One free rewrite if the tone is off. / You send: your rough…\nThe Visitor, 74 out of 100: The price is clear, but I still can't tell whether the tenant reply goes out by email or by text.\nThe page now: SecondDraft / Tenant repair replies for solo landlords with 1-5 rentals. / $3 per reply. First reply free. One free rewrite if the tone is off. / You send: your rough 2-3 line note — what broke, when you can come, anything unsure. No tenant surname or door number needed. / You get back within 1 hour: one ready-to-send reply as plain text, to paste into your own text message or email. We never message your tenant. It confirms the visit…\nThe Visitor, 86 out of 100, it stays: Plain text I paste into my own text or email, first reply free, and I can pick the tone. I'll try one."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
