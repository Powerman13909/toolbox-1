import streamlit as st
from google import genai
from google.genai import types
from PIL import Image
from io import BytesIO
import re
import io
import config_toolbox
client = genai.Client(api_key=config_toolbox.GEMINI_API_KEY)
st.sidebar.title("AI toolbox")
selected_tool = st.sidebar.selectbox("Choose a tool",[
    "AI Teaching Assistant"])

def generate_response(prompt, temperature=0.3):
    try:
        contents = [types.Content(role="user", parts=[types.Part.from_text(text=prompt)])]
        config_params = types.GenerateContentConfig(temperature=temperature)
        response = client.models.generate_content(
            model="gemini-2.0-flash", contents=contents, config=config_params
        )
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"
    
def execute_ai_teaching_mastermind():
    st.title("AI Teaching Assistant")
    st.write("ASk me anything about different things...i will answer")

    if "history_ata" not in st.session_state:
        st.session_state.history_ata = []
    col_clear, col_export = st.columns([1, 2])
    with col_clear:
        if st.button("Clear Conversatioon", key="clear_ata"):
            st.session_state.history_ata = []
    with col_export:
        if st.session_state.history_ata:
            export_text = ""
            for idx, qa in enumerate(st.session_state.history_ata, start=1):
                export_text += f"Q{idx}: {qa['question']}\n"
                export_text += f"A{idx}: {qa['answer']}\n\n"
            bio = io.BytesIO()
            bio.write(export_text.encode("utf-8"))
            bio.seek(0)
            st.download_button(
                label="Export Chat History",
                data=bio,
                file_name="AI_Tutor_Assistant_Conversation.txt",
                mime="text/plain"
            )
    user_input = st.text_input("Enter you'r question here:", key="input_ata")
    if st.button("Ask", key="ask_ata"):
        if user_input.strip():
            with st.spinner("Generating AI response..."):
                response = generate_response(user_input.strip(), temperature=0.3)
            st.session_state.history_ata.append({
                "question": user_input.strip(),
                "answer": response
            })
            st.experimental_rerun()
        else:
            st.warning(" Please enter a question before clicking Ask.")
    st.markdown("Conversation History")
    for idx, qa in enumerate(st.session_state.history_ata, start=1):
        st.markdown(f"**Q{idx}:** {qa['question']}")
        st.markdown(f"**A{idx}:** {qa['answer']}")
        
if selected_tool == "AI Teaching Assistant":
    execute_ai_teaching_mastermind()

else:
    st.title(" Feature Coming Soon")
    st.info("This tool will be added in the next session.")        
    