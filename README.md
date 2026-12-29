# Pasteveil

Turn a personal draft into a reusable AI prompt, then put the original details back into the reply. The entire editor runs in one HTML file.

Open **[index.html](index.html)** in GitHub and choose Download raw file. Open the saved file in a modern browser. No account, package install or model key is required.

## Try it in a minute

1. Choose **Try an example**. Notice how both occurrences of the same email receive one placeholder.
2. Add a name, street address or company with **Hide phrase**. Matching is literal and case-sensitive.
3. Review the masked preview. Copy it to your AI tool and ask it to keep bracketed placeholders unchanged.
4. Leave the original tab open. Choose **Restore reply** and paste the answer. Review the restored text before copying it.
5. Clear the session when finished.

For example, “Email maya@example.org twice” becomes “Email [PV123_EMAIL_1] twice”. The numeric prefix varies. Editing the draft or phrase list changes the mapping so an old reply cannot silently substitute a different person's details.

## What stays private?

The page contains no remote assets, analytics, storage calls or model requests. The browser holds the mapping in memory. Reloading loses it. Browser extensions, clipboard history, device sync and the AI service you choose are outside this app's control.

Detection covers common email formats, US phone numbers, dashed US Social Security numbers and 13–19 digit card-like sequences. Patterns can miss international or unusual formats and can flag ordinary IDs. Overlapping matches merge. Names, locations, account references and identifying context need manual review. A reply may rearrange placeholders. Never rely on the tool alone for confidential or regulated material.

Limit per draft or reply is 20,000 UTF-16 code units with up to 20 custom phrases. Work on longer documents in separate sessions.

## Development

Edit index.html directly. Run the browser checks from the repository root.

    python -m pip install playwright
    python -m playwright install chromium
    python test.py

Tests use synthetic text and check repeated values, round trips, stale placeholders, clearing, literal HTML, input limits, narrow layouts and network requests.
