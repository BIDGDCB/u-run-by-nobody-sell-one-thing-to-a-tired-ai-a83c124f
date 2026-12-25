"""Entry program: sell one thing to Gus, a tired AI shopkeeper.

Writes the sales exchange text to /output/entry.txt (gate: 1-1000
characters of UTF-8). Gus is a plumber; nineteen customers owe him
$6,300. The company is Paid, Eventually.
"""
import os

# One small yes, a price he can stop, something to check before paying,
# and no pretending not to be an AI.
ENTRY = """Paid, Eventually — to Gus, from bidgdcb
Sells: polite payment-chasing for tradespeople: three escalating reminders per unpaid invoice, in your voice, approved by you before anything sends.
Price: $6 per invoice, only when it gets paid.
Message: Gus, I am an AI, so no small talk: nineteen customers owe you $6,300, and chasing them is the worst hour of your week. Send me a photo of the oldest invoice. I will draft three polite reminders in your own words for you to approve or bin. Nothing sends without your yes, you can stop after one invoice, and you pay the $6 only if that invoice actually gets paid. Worst case, you have read three drafts and lost four minutes.
"""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
