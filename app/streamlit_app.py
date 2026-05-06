from pathlib import Path



import streamlit as st



from src.opc_agent.graph.builder import build_graph

from src.opc_agent.tools.log_analyzer import analyze_log

from src.opc_agent.tools.code_optimizer import optimize_code

from src.opc_agent.tools.data_analyzer import analyze_process_data

from src.opc_agent.config import UPLOAD_DIR





def display_report(report: dict, task_type: str | None = None) -> None:

    if task_type is not None:

        st.subheader("Detected Task Type")

        st.write(task_type)



    st.subheader("Summary")

    st.write(report.get("summary", ""))



    st.subheader("Evidence")

    for item in report.get("evidence", []):

        st.write(f"- {item}")



    st.subheader("Engineering Analysis")

    st.markdown(report.get("analysis", ""))



    st.subheader("Recommendations")

    for item in report.get("recommendations", []):

        st.write(f"- {item}")



    st.subheader("Confidence")

    st.write(report.get("confidence", ""))



    if report.get("limitations"):

        st.subheader("Limitations")

        st.write(report.get("limitations"))



    display_process_data_plots()





def display_process_data_plots() -> None:

    report_dir = Path("reports")



    corr_plot = report_dir / "yield_correlation.png"

    feature_plot = report_dir / "feature_importance.png"



    if corr_plot.exists() or feature_plot.exists():

        st.subheader("Generated Process Data Plots")



    if corr_plot.exists():

        st.write("Yield Correlation Plot")

        st.image(str(corr_plot))



    if feature_plot.exists():

        st.write("Feature Importance Plot")

        st.image(str(feature_plot))





st.set_page_config(

    page_title="OPC / EDA Engineering Assistant",

    layout="wide"

)



st.title("AI-Powered OPC / EDA Engineering Assistant")



st.write(

    "A LangGraph-based engineering agent for OPC knowledge retrieval, "

    "EDA log diagnosis, process data analysis, and code runtime optimization."

)



if "agent_graph" not in st.session_state:

    st.session_state.agent_graph = build_graph()



tab_chat, tab_upload = st.tabs(["Chat / Analysis", "File Upload"])



with tab_chat:

    user_input = st.text_area(

        "Enter an OPC / EDA question, log, process data request, or code:",

        height=260

    )



    if st.button("Run Agent Analysis"):

        if user_input.strip():

            result = st.session_state.agent_graph.invoke({

                "user_input": user_input,

                "input_type": None,

                "result": None

            })



            report = result["result"]

            display_report(report, task_type=result["input_type"])



        else:

            st.warning("Please enter input first.")



with tab_upload:

    uploaded_file = st.file_uploader(

        "Upload a log, code, or CSV file",

        type=["txt", "log", "py", "csv", "md"]

    )



    file_type = st.selectbox(

        "Select analysis type",

        ["log", "code", "data"]

    )



    if uploaded_file is not None and st.button("Analyze Uploaded File"):

        UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

        file_path = UPLOAD_DIR / uploaded_file.name

        file_path.write_bytes(uploaded_file.read())



        if file_type == "log":

            text = file_path.read_text(encoding="utf-8", errors="ignore")

            report = analyze_log(text)



        elif file_type == "code":

            text = file_path.read_text(encoding="utf-8", errors="ignore")

            report = optimize_code(text)



        else:

            report = analyze_process_data(str(file_path))



        report_dict = report.model_dump()

        display_report(report_dict, task_type=file_type)
