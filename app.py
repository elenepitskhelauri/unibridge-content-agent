import json
from pathlib import Path
import streamlit as st
from agent import ROOT, generate_pack, load_profile

st.set_page_config(page_title="UniBridge Content Agent", page_icon="🧩", layout="wide")
st.title("🧩 UniBridge — Multi-Step Content Agent")
st.caption("NexLevr Level 3 / Quest 1 · Planner → Researcher → Writer → Reviewer")
st.warning("Drafts are not approved for publishing. Review every factual claim and citation before external use.")
profile = load_profile()
with st.sidebar:
    st.header("Configuration")
    demo = st.toggle("Offline demonstration (no Ollama)", value=True)
    model = st.text_input("Ollama model", value="llama3.2", disabled=demo)
    st.write("**Brand:**", profile["brand"])
    st.write("**Known description:**", profile["description"])
    st.caption("Edit brand_profile.json to add verified details and approved facts.")
    st.caption("Optional source URLs: public HTTPS pages only; no automatic search.")
    urls = st.text_area("Source URLs (one per line, max 3)", value=profile.get("website", ""), height=100)
if st.button("Generate weekly content pack", type="primary"):
    with st.spinner("Running four stages and logging tool calls..."):
        try:
            result = generate_pack(profile, demo=demo, model=model, source_urls=[x.strip() for x in urls.splitlines() if x.strip()])
            st.session_state["result"] = result
        except Exception as exc:
            st.error(f"Run failed: {type(exc).__name__}: {exc}")
if "result" in st.session_state:
    result = st.session_state["result"]
    tabs = st.tabs(["Weekly content pack", "Planner", "Researcher", "Reviewer", "Tool-call log"])
    with tabs[0]:
        st.markdown(result["draft"])
        st.download_button("Download content pack", result["draft"], file_name="weekly_content_pack.md", mime="text/markdown")
    with tabs[1]: st.markdown(result["plan"])
    with tabs[2]: st.markdown(result["research"])
    with tabs[3]:
        st.markdown(result["review"])
        st.json(result["checks"])
        st.download_button("Download reviewer report", Path(result["output_dir"], "reviewer_report.md").read_text(encoding="utf-8"), file_name="reviewer_report.md")
    with tabs[4]:
        st.dataframe(result["log"], use_container_width=True)
        st.download_button("Download tool log", json.dumps(result["log"], indent=2), file_name="tool_calls.json", mime="application/json")
    st.info("All artifacts are also saved in the output/ folder. The app has no publishing or sending action.")
