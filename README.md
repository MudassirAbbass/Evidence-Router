# Evidence Router

Decide what to do with each question before producing a reply. Four lanes separate answerable questions from those needing more retrieval, clarification or a refusal.

[MiniLM L6 · int8](study.py) · SQuAD 1.1 · [Command-line guide](guide/cli.md) · [Run locally](#run-locally)

![Evidence Router — Decision board](guide/screenshots/decision-board.jpg)

## Trace a routing decision

Submit a mixture of specific, vague and unrelated questions, one per line. Open **Trace** on a card to inspect the top article, similarity and lead over the runner-up. Change the threshold and run the same batch to see which decisions move.

![Evidence Router — Decision trace](guide/screenshots/decision-trace.jpg)

## Decision order

The gate first checks question length. It declines below threshold minus 0.16, requests retrieval below threshold, then asks for clarification when the top two scores differ by less than 0.025. An Answer decision permits a response without verifying it. Use the document router to inspect your own evidence.

### Included reference run

**Questions** 3 · **Answer** 1 · **Sources** 24

The [reference report](reference.json) opens before the first run. Screenshots show fresh local runs. Measurements can vary between machines.

### Files to keep

Each CSV row preserves the question, route, source, score and margin. The document workflow adds an evidence trace for the supplied files. Use the saved-run menu to reopen a result. Download the files you need before deleting a run or signing out.

## Route documents

Enter one question per line. Upload documents or edit the sample sources. Review each routing decision, including the reasoning and any retry, then export the CSV.

![Evidence Router — Route documents](guide/screenshots/route-documents.jpg)

See the [CLI guide](guide/cli.md) for inputs, commands and optional dependencies.

## Run locally

Use Python 3.12 in a fresh environment. The first setup needs internet access for packages and checksum-verified assets.

~~~sh
git clone https://github.com/MudassirAbbass/Evidence-Router.git
cd Evidence-Router
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-service.txt
python fetch_assets.py
python server.py
~~~

On Windows, run `Setup.cmd` once and then `Start.cmd`. In PowerShell, the activation command is `.\.venv\Scripts\Activate.ps1`.

Open [localhost on port 8931](http://127.0.0.1:8931/). The service binds to loopback by default. Set `PORT` to change the port. In VS Code, open [Evidence-Router.code-workspace](Evidence-Router.code-workspace) and use **Terminal → Run Task** after setup.

## Verification

Run `python -m unittest -v` for the 12 Python tests. To exercise the interface, keep the local server running on its default port. In a second terminal at the repository root, run the following with Node.js and npm installed.

~~~sh
npm install --no-save --package-lock=false playwright
npx playwright install chromium
node tests/workflow.cjs
~~~

The browser test runs **Decision board**, opens **Decision trace**, submits the example in **Route documents**, downloads an artifact and checks saved results and narrow-screen layout. It removes its test runs on success. Set `CAPTURE=1` to refresh the three screenshot files.

## Code and storage

- [frontend/](frontend/) contains the browser interface. [server.py](server.py) serves it with Flask and Waitress, manages sessions and indexes runs in SQLite.
- [study.py](study.py) runs MiniLM L6 · int8 on SQuAD 1.1. [fetch_assets.py](fetch_assets.py) defines asset URLs and SHA-256 checks.
- [app.py](app.py) handles inputs for **Route documents**. [main.py](main.py) is the corresponding CLI. Run `python app.py` for that workflow alone.
- Local assets live in `assets/`. Service files stay under `outputs/service/` unless `DATA_DIR` is set. The browser cookie identifies the session. The service retains up to 50 runs per session and cleans expired runs after seven days. Files are unencrypted. Use non-sensitive data only.

The [Dockerfile](Dockerfile) uses internal port 8080 and `/data`. For private network hosting, configure `WORKSPACE_KEY` with at least 24 random characters, terminate TLS, enable `SECURE_COOKIES=1` and use one process per writable data directory. The shared key is a workspace gate. It does not provide per-user accounts. `PUBLIC_DEMO=1` restricts custom uploads when no key is set.

## Data and model credits

- [SQuAD 1.1](https://rajpurkar.github.io/SQuAD-explorer/), Rajpurkar et al., CC BY-SA 4.0. The evaluation samples the first paragraph of each of 24 development articles from Wikipedia. Excerpts, queries and derivative dataset material in the sample report retain the source licence.
- [Xenova MiniLM](https://huggingface.co/Xenova/all-MiniLM-L6-v2), quantized all-MiniLM-L6-v2 from sentence-transformers. Attention-masked mean pooling, 128-token limit, unit normalization.
- Model and dataset downloads are pinned by SHA-256. Upstream licences and attribution requirements continue to apply. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
