# Mail letters from Python

One file mails every letter in a CSV, or in your database, by US mail.

```bash
git clone https://github.com/mailmanapi/python-mail-letters && cd python-mail-letters && uv run mail_letters.py
```

That gets a free test key and runs the two letters in `letters.csv`. One goes all the way to delivered, and you see the PDF we'd print. The
other still has a blank in it, so it's held. There's no account to make, and nothing is printed or charged.

Without [uv](https://docs.astral.sh/uv/): `pip install mailmanapi-sdk`, then `python mail_letters.py`.

## Use your own letters

Put them in `letters.csv`, or replace `rows()` with a query on your own database. It needs `id`, `name`, `line1`, `city`, `state`, `zip` and
`text`. Run it from cron as often as you like: a letter that went out isn't mailed again.

## Mail real letters

1. Make an account at [mailmanapi.com](https://mailmanapi.com/account) and add funds.
2. Create a live key and choose "My program" under "Who approves each letter?", with a monthly cap.
3. Set `MAILMANAPI_KEY` where the script runs.
4. Put your return address in `mail_letters.py`.

One page by First-Class is $1.49 with postage, and there's no monthly fee: [all prices](https://mailmanapi.com/rates).
You can cancel a letter for 30 minutes after it's sent.

## What keeps it safe

- **Once.** Each letter goes out under your own number for it. Send the same one again and it's still mailed and charged once.
- **Held, not mailed.** If USPS doesn't know the address, or a blank like `[Name]` is still in the text, the letter waits as a draft and you get
  a link to look at it.
- **A price limit.** `max_total_cents` stops a letter that would cost more than you expect.

The API: [mailmanapi.com/developers/api](https://mailmanapi.com/developers/api). MailmanAPI prints the letter, puts it in an envelope and hands it to
USPS. US addresses only.
