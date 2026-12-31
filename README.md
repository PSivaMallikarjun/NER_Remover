# NER_Remover

Redact common identifiers from local text. See the [local implementation guide](local-app/README.md).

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

## Original project notes

# NER_Remover

A keyless local implementation is available in [local-app](local-app/README.md).

Run `cd local-app && python3 ui.py`, then open http://127.0.0.1:7860.

See the local guide for tests and limitations.
