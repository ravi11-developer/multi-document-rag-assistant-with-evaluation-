import json
from pathlib import Path

import streamlit as st


log_path = Path("logs/runs.jsonl")
eval_path = Path("data/processed/eval_results.json")
failure_path = Path("data/processed/failure_summary.json")


def load_latest_run() -> dict | None:
    if not log_path.exists():
        return None
    lines = log_path.read_text(encoding="utf-8").splitlines()
    if not lines:
        return None
    return json.loads(lines[-1])


def load_json(path: Path) -> dict | None:
    if not path.exists():
                return None
    return json.loads(path.read_text(encoding="utf-8"))


def load_runs() -> list[dict]:
    if not log_path.exists():
        return []
    return [
        json.loads(line)
        for line in log_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def render_retrieval_panel(run: dict | None) -> None:
    st.markdown("**Retrieval detail**")
    if not run:
        st.write("No retrieval data yet.")
        return

    retrieved = run.get("retrieved", [])
    if not retrieved:
        st.write("No retrieved chunks logged.")
        return

    for item in retrieved:
        st.markdown(
            f"- chunk_id: `{item.get('chunk_id')}` | distance: {item.get('distance')} | "
            f"doc: {item.get('doc_id')} page: {item.get('page')}"
        )


def apply_styles() -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&display=swap');

        :root {
          --bg-1: #f5f2ea;
          --bg-2: #f0e5d1;
          --ink: #1c1a17;
          --muted: #6a6158;
          --accent: #0f5a5f;
          --accent-2: #d67a2c;
          --card: rgba(255, 255, 255, 0.8);
        }

        html, body, [class*="css"] {
          font-family: 'Space Grotesk', sans-serif !important;
          color: var(--ink);
        }

        .stApp {
          background: radial-gradient(1200px 600px at 10% 10%, var(--bg-2), transparent),
                      radial-gradient(1000px 700px at 90% 10%, #efe7f5, transparent),
                      linear-gradient(180deg, var(--bg-1), #fff8f0);
        }

        .hero {
          background: var(--card);
          border: 1px solid rgba(0,0,0,0.08);
          border-radius: 16px;
          padding: 20px 24px;
          box-shadow: 0 10px 30px rgba(0,0,0,0.06);
        }

        .label {
          font-size: 12px;
          letter-spacing: 0.12em;
          text-transform: uppercase;
          color: var(--muted);
        }

        .title {
          font-size: 28px;
          font-weight: 700;
          margin: 6px 0 12px 0;
        }

        .pill {
          display: inline-block;
          padding: 4px 10px;
          border-radius: 999px;
          background: #0f5a5f;
          color: white;
          font-size: 12px;
          margin-left: 8px;
        }

        .answer-box {
          background: var(--card);
          border-radius: 12px;
          padding: 16px;
          border: 1px solid rgba(0,0,0,0.08);
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


st.set_page_config(page_title="RAG Observability", layout="wide")
apply_styles()

st.markdown(
    """
    <div class="hero">
      <div class="label">RAG Observability</div>
      <div class="title">Multi-Doc Assistant <span class="pill">v0.1</span></div>
      <div>Type a query, inspect the latest answer, and track basic retrieval metadata.</div>
    </div>
    """,
    unsafe_allow_html=True,
)

latest = load_latest_run()
eval_results = load_json(eval_path)
failure_results = load_json(failure_path)
runs = load_runs()

tab_chat, tab_analytics, tab_debug = st.tabs(["Chat", "Analytics", "Debug"])

with tab_chat:
    col_left, col_right = st.columns([1.2, 1])

    with col_left:
        query = st.text_input("Query", placeholder="ask a question about your docs")
        if st.button("Run (manual)"):
            st.info("Run the backend script first: python scripts/answer_query.py ...")

    with col_right:
        if latest:
            st.markdown("**Latest run**")
            st.json(
                {
                    "query": latest.get("query"),
                    "latency_ms": latest.get("latency_ms"),
                    "retrieved": len(latest.get("retrieved", [])),
                }
            )
        else:
            st.markdown("**Latest run**")
            st.write("No log data yet.")

    st.write("")

    st.markdown("**Answer**")
    if latest:
        st.markdown(
            f"<div class='answer-box'>{latest.get('answer','')}</div>",
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            "<div class='answer-box'>Run the pipeline to see answers here.</div>",
            unsafe_allow_html=True,
        )

    st.write("")
    render_retrieval_panel(latest)

with tab_analytics:
    st.markdown("**Metrics**")

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("**Evaluation**")
        if eval_results:
            st.metric("precision@k", eval_results.get("precision_at_k", 0.0))
            st.metric("mrr", eval_results.get("mrr", 0.0))
        else:
            st.write("No evaluation results yet.")

    with col_b:
        st.markdown("**Failure summary**")
        if failure_results:
            st.metric("ok", failure_results.get("ok", 0))
            st.metric("retrieval_failure", failure_results.get("retrieval_failure", 0))
            st.metric("generation_failure", failure_results.get("generation_failure", 0))
        else:
            st.write("No failure summary yet.")

with tab_debug:
    st.markdown("**Traceability**")
    if latest:
        trace = {
            "query": latest.get("query"),
            "retrieved": latest.get("retrieved", []),
            "answer": latest.get("answer"),
            "latency_ms": latest.get("latency_ms"),
        }
        st.json(trace)
    else:
        st.write("No trace data yet.")

    st.write("")
    st.markdown("**Failure cases**")
    if failure_results:
        failed = [
            run for run in runs if run.get("answer", "").lower().find("do not know") >= 0
        ]
        if failed:
            for run in failed:
                st.write(run.get("query"))
        else:
            st.write("No failure cases logged yet.")
    else:
        st.write("No failure summary yet.")
