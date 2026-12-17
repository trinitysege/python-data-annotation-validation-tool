"""Interactive Streamlit demo for the data annotation portfolio tool."""
from __future__ import annotations
import json
from pathlib import Path
import pandas as pd
import streamlit as st
from annotation_tool.annotator import suggest_label
from annotation_tool.validators import validate_records

ROOT = Path(__file__).parent
LABELS = json.loads((ROOT / "config/labels.json").read_text(encoding="utf-8"))
GUIDELINES = json.loads((ROOT / "config/guidelines.json").read_text(encoding="utf-8"))
VALID_LABELS = {item["name"] for item in LABELS["labels"]}

st.set_page_config(page_title="Data Annotation Studio", page_icon="🏷️", layout="wide")
st.title("🏷️ Data Annotation Studio")
st.caption("Interactive human-in-the-loop labeling demo • Rule-based suggestions, transparent validation, reviewer control")
with st.sidebar:
    st.header("Workflow")
    st.markdown("1. Load a CSV or try sample records\n2. Inspect text and suggested label\n3. Confirm or edit the label\n4. Review validation flags\n5. Export your annotated dataset")
    st.info("Suggestions use configured keyword rules—not an AI model. Human review remains essential.")

sample_path = ROOT / "data/input/sample_records.csv"
uploaded = st.file_uploader("Upload annotation CSV (record_id, text, label)", type=["csv"])
if uploaded:
    data = pd.read_csv(uploaded).fillna("").to_dict("records")
else:
    data = pd.read_csv(sample_path).fillna("").to_dict("records")
if not data:
    st.warning("No records loaded.")
    st.stop()

if "labels" not in st.session_state or len(st.session_state.labels) != len(data):
    st.session_state.labels = [str(row.get("label", "")) for row in data]
if "current" not in st.session_state:
    st.session_state.current = 0

left, right = st.columns([1, 1])
with left:
    st.subheader("Dataset overview")
    st.metric("Records loaded", len(data))
    st.dataframe(pd.DataFrame(data), use_container_width=True, hide_index=True)
    current = st.selectbox("Choose record", range(len(data)), format_func=lambda i: f"{data[i].get('record_id','row-'+str(i+1))} — {str(data[i].get('text',''))[:65]}")
    row = data[current]
    text = str(row.get("text", ""))
    suggestion, reason = suggest_label(text, LABELS)
    st.markdown("### Review this item")
    st.write(text)
    st.caption(reason)
    chosen = st.selectbox("Final label (reviewer decision)", sorted(VALID_LABELS), index=sorted(VALID_LABELS).index(st.session_state.labels[current]) if st.session_state.labels[current] in VALID_LABELS else sorted(VALID_LABELS).index(suggestion))
    st.session_state.labels[current] = chosen
with right:
    st.subheader("Quality checks")
    check_rows = []
    for i, record in enumerate(data):
        candidate = dict(record)
        candidate["label"] = st.session_state.labels[i]
        issues = validate_records([candidate], GUIDELINES, VALID_LABELS)[0]
        check_rows.append({"record_id":record.get("record_id",""),"text":record.get("text",""),"suggested_label":suggest_label(str(record.get("text","")),LABELS)[0],"final_label":st.session_state.labels[i],"status":"Needs review" if not candidate["label"] else ("Invalid" if issues else "Labeled"),"issues":"; ".join(x["message"] for x in issues)})
    qa = pd.DataFrame(check_rows)
    st.metric("Labeled records", sum(bool(x) for x in st.session_state.labels))
    st.metric("Records with issues", int((qa.status == "Invalid").sum()))
    st.dataframe(qa[["record_id","suggested_label","final_label","status","issues"]],use_container_width=True,hide_index=True)
    export = pd.DataFrame(data)
    export["suggested_label"] = [suggest_label(str(r.get("text","")),LABELS)[0] for r in data]
    export["final_label"] = st.session_state.labels
    export["review_status"] = ["reviewed" if label else "needs_review" for label in st.session_state.labels]
    st.download_button("⬇️ Download reviewed annotations CSV",export.to_csv(index=False).encode("utf-8"),"reviewed_annotations.csv","text/csv",use_container_width=True)
st.divider()
st.caption("Portfolio demo: annotation suggestions, reviewer decisions, validation visibility, and CSV export. See README for CLI and tests.")
