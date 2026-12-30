# /// script
# requires-python = ">=3.9"
# dependencies = ["mailmanapi-sdk>=1.11.3"]
# ///
"""Mails every letter in letters.csv once, by US mail. Run it again any time: a letter that went out is never mailed twice.

Without MAILMANAPI_KEY it uses a free test key: letters run the whole way, and nothing is printed or charged.
"""
import csv
import os
import sys

from mailmanapi import MailmanAPI, MailmanAPIError

# The address your letters come from. Put yours here.
FROM = {"name": "Alder Bike Works", "line1": "206 Washington St SW", "city": "Atlanta", "state": "GA", "zip": "30334"}


def rows(path):
    """Your letters. Replace this with a query on your own database: anything that yields these fields will do."""
    with open(path, newline="", encoding="utf-8") as file:
        yield from csv.DictReader(file)


def mail_letter(mailman, row):
    to = {field: row[field] for field in ("name", "line1", "line2", "city", "state", "zip") if row.get(field)}
    return mailman.create_mail({
        "product": "letter",
        "service": "first_class",  # or "certified", or "certified_err" for the signed receipt
        "from": FROM,
        "to": to,
        "document": {"text": row["text"]},  # or {"html": …}, {"pdf_url": …}, {"pdf_base64": …}, {"docx_base64": …}
        "reference": row["id"],
        "send": True,
        "hold_on_warning": True,  # a doubtful address or a blank left in the text waits for you
        "max_total_cents": 500,  # never pay more than $5.00 for one letter
    }, idempotency_key=f"letter-{row['id']}")


def main():
    key = os.environ.get("MAILMANAPI_KEY")
    testing = not key
    mailman = MailmanAPI(api_key=key or MailmanAPI().create_test_key()["key"])
    failed = 0
    for row in rows(sys.argv[1] if len(sys.argv) > 1 else "letters.csv"):
        try:
            letter = mail_letter(mailman, row)
            if testing:
                letter = mailman.simulate(letter["id"], "delivered")
            print(row["id"], letter["state"], letter["preview_url"])
        except MailmanAPIError as error:
            # The rest still go out. A held letter is kept as a draft: open its link to look at it and send it.
            failed += 1
            print(row["id"], "not mailed:", error.message, (error.draft or {}).get("approval_url", ""))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
