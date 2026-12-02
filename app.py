import os
import streamlit as st
import pypdf
import google.generativeai as genai

st.set_page_config(page_title="RAG Compliance Auditor", page_icon="🛡️", layout="wide")

api_key = os.getenv("GEMINI_API_KEY") or st.sidebar.text_input(
    "Enter your Gemini API Key",
    type="password",
    help="Your key is only used for this session and is never saved.",
)

st.title("Healthcare RAG Compliance Auditor")
st.subheader("Automated Regulatory Risk & Policy Extraction Pipeline")
st.markdown("---")

# Data pipeline
col1, col2 = st.columns([1, 2])

with col1:
    st.header("Document Ingestion")
    uploaded_file = st.file_uploader("Upload a public compliance/policy PDF", type="pdf")

    # Pre-defined audit lenses to give the user quick-click options
    st.header("Audit Configuration")
    audit_query = st.selectbox(
        "Select an administrative audit lens:",
        [
            "Identify any hidden out-of-pocket costs, copays, or coverage exclusions.",
            "Extract all explicit rules regarding emergency room visit coverage.",
            "List all mandatory patient data privacy or documentation protocols mentioned.",
        ],
    )

    custom_query = st.text_input("Or type a custom audit question:")
    final_query = custom_query if custom_query else audit_query

# RAG & guardrails
with col2:
    st.header("Automated Audit Findings")

    if uploaded_file is not None:
        with st.spinner("Extracting unstructured text from PDF..."):
            reader = pypdf.PdfReader(uploaded_file)
            document_text = ""
            for page in reader.pages:
                text = page.extract_text()
                if text:
                    document_text += text

        if not document_text.strip():
            st.warning("No readable text was found in this PDF (it may be a scanned image).")
        else:
            st.info(f"Pipeline Status: Successfully parsed {len(reader.pages)} pages into memory.")

            if st.button("Execute Compliance Audit", type="primary"):
                if not api_key:
                    st.error("Please enter your Gemini API key in the left sidebar to run the audit.")
                    st.stop()

                genai.configure(api_key=api_key)
                model = genai.GenerativeModel("gemini-2.5-flash")

                rag_prompt = f"""
                You are an expert corporate compliance auditor specializing in healthcare administration.
                Analyze the following extracted document text to answer the user's query.

                CRITICAL SAFETY GUARDRAILS:
                1. Base your answer ONLY and DIRECTLY on the provided Document Text below.
                2. If the document does not contain the answer, state clearly: "INFORMATION NOT FOUND IN DOCUMENT."
                3. Do not make up facts, assumptions, or external information (Zero Hallucination).
                4. For every claim or risk you identify, you MUST provide an exact, word-for-word text quote from the document as a citation for audit traceability.

                USER AUDIT QUERY: {final_query}

                DOCUMENT TEXT:
                {document_text}
                """

                with st.spinner("Analyzing document constraints and evaluating risks..."):
                    try:
                        response = model.generate_content(rag_prompt)
                        st.success("Audit Complete!")
                        st.markdown("### Evaluator Report")
                        st.write(response.text)
                    except Exception as e:
                        st.error(f"Pipeline Error: {e}")
    else:
        st.write("Please upload a PDF document in the left panel to begin the audit pipeline.")