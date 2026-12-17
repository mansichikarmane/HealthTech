
import streamlit as st

from agent import investigate
from patient_data import PATIENT_HISTORY

st.set_page_config(
    page_title="MedDetective",
    page_icon="🔎",
    layout="wide"
)

st.title("🔎 MedDetective")

st.subheader(
    "Connecting the dots in healthcare with Agentic AI"
)

st.caption(
    "Educational prototype | Synthetic patient data | "
    "Local AI powered by Qwen 2.5"
)

st.divider()

left, right = st.columns([1, 2], gap="large")

with left:

    st.header("Patient Overview")

    st.write("**Name:**", PATIENT_HISTORY["name"])
    st.write("**Age:**", PATIENT_HISTORY["age"])
    st.write(
        "**Duration:**",
        PATIENT_HISTORY["symptom_duration"]
    )

    st.markdown("**Reported Symptoms**")

    for symptom in PATIENT_HISTORY["symptoms"]:
        st.write("•", symptom)

    st.divider()

    st.header("Investigation Objective")

    objective = st.text_area(
        "What should the AI investigate?",
        value=(
            "Investigate the patient's persistent fatigue. "
            "Review her history, laboratory results and "
            "relevant medical evidence. Identify possible "
            "explanations and missing information."
        ),
        height=160
    )

    start = st.button(
        "Begin AI Investigation",
        type="primary",
        use_container_width=True
    )

    st.divider()

    st.markdown("**System Configuration**")
    st.write("🟢 Local AI model")
    st.write("🔒 Local patient data")
    st.write("💰 No paid API usage")


with right:

    st.header("AI Investigation")

    if start:

        st.session_state.pop("report", None)
        st.session_state["events"] = []

        with st.status(
            "AI agent is investigating...",
            expanded=True
        ) as status:

            def display_event(name, arguments, result):

                labels = {
                    "get_patient_history":
                        "Retrieved patient history",
                    "get_lab_results":
                        "Retrieved laboratory results",
                    "search_medical_evidence":
                        "Searched medical evidence"
                }

                label = labels.get(name, name)

                if isinstance(result, dict) and "error" in result:
                    label = f"Tool issue: {name}"

                st.write(label)

                with st.expander("View tool input and output"):
                    st.json({
                        "tool": name,
                        "arguments": arguments,
                        "result": result
                    })

                st.session_state["events"].append({
                    "tool": name,
                    "arguments": arguments,
                    "result": result
                })

            try:

                report = investigate(
                    objective,
                    on_event=display_event
                )

                st.session_state["report"] = report

                status.update(
                    label="Investigation finished",
                    state="complete",
                    expanded=False
                )

            except Exception as exc:

                status.update(
                    label="Investigation failed",
                    state="error"
                )

                st.error(str(exc))

    if "report" in st.session_state:

        st.header("Clinical Briefing")

        st.markdown(st.session_state["report"])

        with st.expander("Investigation audit trail"):
            st.json(st.session_state.get("events", []))

        st.download_button(
            "Download Briefing",
            data=st.session_state["report"],
            file_name="clinical_briefing.txt",
            mime="text/plain"
        )

    elif not start:

        st.info(
            "Begin an investigation to allow the AI agent "
            "to retrieve and analyze patient information."
        )

st.divider()

st.warning(
    "This application is an educational demonstration "
    "using fictional patient data. It is not intended "
    "for diagnosis, treatment or clinical use. "
    "All findings require qualified clinician review."
)
