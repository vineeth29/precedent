# Precedent

Case law for business exceptions. Ask "should I allow this?" and see what you did before,
how it turned out, and where you are being inconsistent.

## Run
    pip install -r requirements.txt
    cp .env.example .env      # add your keys (optional: it runs offline without them)
    streamlit run app.py

## How Hindsight is used
| Step | Call | What it does |
|---|---|---|
| Record a decision | `retain` | Stores the request, decision and reason |
| Record an outcome | `retain` (same `document_id`) | Replaces the case with what happened |
| New request | `recall` | Finds similar past cases |
| New request | `reflect` | Describes the pattern in past decisions |

Groq writes the verdict and contradiction warning from the recalled cases.
`data.json` keeps structured fields and policies for the screen.
Without keys, word matching and simple rules stand in, for previewing the UI only.

After adding keys, click **Reset memory** and load the demo again, so the cases go into Hindsight.

## 60-second demo
1. With no history, check the default request: no precedent.
2. Click **Load demo history**, check again: cases are cited.
3. Point at the inconsistency warning (Ravi was refused).
4. In the timeline, mark Meera's case **Bad**, check again: the verdict changes.

All demo names and data are made up.
