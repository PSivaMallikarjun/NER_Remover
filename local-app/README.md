# Redact named entities locally

Python 3.12, standard library only. No API keys or network access required.

Run tests from this directory with `python3 test_app.py`. Run `python3 app.py --help` for arguments.

This is a local implementation. Review inputs and results before operational use.

For a local browser interface, run `python3 ui.py` and open http://127.0.0.1:7860. The interface binds to localhost.

## How it works

Redact common identifiers from local text. The local implementation supports email, phone, URL and explicitly supplied name matching.

### Functional flow

```mermaid
flowchart TD
  I["Text and optional names"] --> P["Regex matching and replacement"]
  P --> O["Redacted text"]
```

### Technical architecture

```mermaid
flowchart TD
  U["Browser or CLI"] --> A["redact()"]
  A --> P["Email, phone and URL patterns"]
  A --> N["Optional supplied names"]
  P --> R["Replacement labels"]
  N --> R
  R --> U
```

| Component | Responsibility |
| --- | --- |
| Browser or CLI | Accept input and show results |
| Local Python app | Process the input |
| Regular expressions | Supply data or provide local storage |
| No network or external model | Runtime boundary or constraint |

## Quick start

From local-app, run

```sh
python3 ui.py
# CLI
python3 app.py input.txt --name "Ravi"
```

Open http://127.0.0.1:7860 in your browser.

## Verification

Run `python3 test_app.py` from `local-app`.

## Limitations

Pattern matching can miss names and can produce false positives. Review redacted text before sharing.
