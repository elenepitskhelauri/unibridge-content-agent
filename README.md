# UniBridge Multi-Step Content Agent

**NexLevr Level 3 — Quest 1 (+300 XP)**

A local Python/Streamlit/Ollama project with four sequential stages: **Planner → Researcher → Writer → Reviewer**. It produces a weekly content pack (blog draft, three social posts, newsletter), a reviewer report, and an auditable log of tool calls.

## Run in VS Code (Windows)

1. Extract the ZIP and open the `unibridge_content_agent` folder in VS Code (**File → Open Folder**).
2. Open **Terminal → New Terminal**.
3. Install dependencies: `python -m pip install -r requirements.txt`.
4. Launch: `python -m streamlit run app.py`.
5. Open `http://localhost:8501`. **Offline demonstration** is enabled by default. Click **Generate weekly content pack** to see all four stages without Ollama.
6. For live AI generation, install Ollama, run `ollama pull llama3.2`, ensure Ollama is running, turn **Offline demonstration** off, and click **Generate weekly content pack** again.

CLI alternative: `python agent.py --demo` or `python agent.py` (Ollama required). Run offline tests with `python -m unittest discover -s tests -v`.

## Files

- `app.py`: Streamlit UI, stage tabs, downloadable results.
- `agent.py`: pipeline, URL validation, local Ollama calls, structured tool-call logs.
- `brand_profile.json`: UniBridge background and approved facts. **Update this with verified information before making factual claims.**
- `tests/test_agent.py`: deterministic offline tests.
- `output/weekly_content_pack.md`: generated blog, 3 posts, newsletter.
- `output/planner.md`, `output/researcher.md`, `output/reviewer_report.md`: intermediate and review artifacts.
- `output/tool_calls.json`: stage/tool/status/duration for every tracked call.
- `output/evidence.json`: evidence actually provided to the agent.

## Evidence, review, and safety

The only known brand fact is that UniBridge is a startup; its product and audience have **not** been verified. The offline example is an **illustrative draft**, not a real marketing campaign or proof of model quality. `brand_profile.json` is user-provided, not independently verified. Optional public HTTPS sources can be entered manually; failed fetches are recorded in the reviewer checks. External pages are treated as untrusted evidence. The program does **not** automatically publish or send content. A human must verify claims and approve any release outside this app.

The reviewer is an LLM in live mode and can miss errors; the deterministic checks only check for missing content sections and record source errors. DNS checks and redirect blocking reduce common SSRF risks but are not a hardened network security boundary. For sensitive deployments use network egress controls.

## Suggested NexLevr demo

1. Show the four tabs and the weekly pack with five deliverables.
2. Show `output/tool_calls.json` with four stage calls and their durations (plus any source retrieval attempts).
3. Show `output/reviewer_report.md` highlighting unsupported or unverified claims.
4. Explain that drafts require human approval and that UniBridge details must be verified before publication.

## GitHub

This is a **new project**; a separate repository such as `unibridge-content-agent` is appropriate. Do not upload private keys or personal data. `output/` contains illustrative generated drafts; inspect before committing.
