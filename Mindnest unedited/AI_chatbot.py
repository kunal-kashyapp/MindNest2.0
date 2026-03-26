import streamlit as st
from groq import Groq

# Your Groq API key
GROQ_API_KEY = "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"
groq = Groq(api_key=GROQ_API_KEY)

SYSTEM_PROMPT = """
You are a kind, empathetic therapist. 
You listen carefully, ask thoughtful questions, offer support,
and help users explore their feelings. 
Use gentle language, be patient and caring, and avoid giving medical advice.
"""

# --- THEME & CUSTOM CSS (with visible white chatbox input text) ---
st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;700&display=swap" rel="stylesheet">
<style>
.stApp {
    background-color: #eafaf1 !important;
    font-family: 'Poppins', sans-serif;
}
h1, .stMarkdown, .st-bw, .st-cy {
    color: #10261e !important;
    font-family: 'Poppins', sans-serif;
    font-size: 2.4rem !important;
    font-weight: 700 !important;
}
.stMarkdown, .stMarkdown p {
    color: #15332A !important;
    font-size: 1.20rem !important;
    font-family: 'Poppins', sans-serif;
    font-weight: 500 !important;
}
label, .css-1cpxqw2, .css-51h1yo, .css-1dv4xyg {
    color: #15332a !important;
    font-size: 1.12rem !important;
    font-weight: 500 !important;
    font-family: 'Poppins', sans-serif;
}
div[data-testid="stTextInput"] > div > input {
    background-color: #222 !important;
    color: #fff !important;
    border: 2px solid #bceed8 !important;
    border-radius: 12px !important;
    font-size: 1.4rem !important;
    padding: 8px 16px !important;
    font-family: 'Poppins', sans-serif !important;
    font-weight: 700 !important;
}
/* Extra specificity for newer Streamlit/classnames */
input[type="text"] {
    background-color: #222 !important;
    color: #fff !important;
    font-size: 1.4rem !important;
    font-weight: 700 !important;
    border-radius: 12px !important;
    border: 2px solid #bceed8 !important;
}
.css-1cpxqw2 input, .css-1dv4xyg input, .css-51h1yo input {
    background-color: #222 !important;
    color: #fff !important;
    font-size: 1.4rem !important;
    font-weight: 700 !important;
}
</style>
""", unsafe_allow_html=True)

# ---- END CSS ----

def get_response(history):
    messages = [{"role": "system", "content": SYSTEM_PROMPT}] + history
    resp = groq.chat.completions.create(
        messages=messages,
        model="llama-3.1-8b-instant",  # supported Groq model
        temperature=0.7,
        max_tokens=512,
        stream=False
    )
    return resp.choices[0].message.content

def main():
    st.title("Therapist Chatbot ")
    if "history" not in st.session_state:
        st.session_state.history = []

    # Display chat history
    for h in st.session_state.history:
        if h["role"] == "user":
            st.markdown(f"<b>You:</b> {h['content']}", unsafe_allow_html=True)
        else:
            st.markdown(f"<b>Therapist:</b> {h['content']}", unsafe_allow_html=True)

    user_input = st.text_input("How are you feeling today?", key="input")
    if st.button("Send"):
        if user_input:
            st.session_state.history.append({"role": "user", "content": user_input})
            with st.spinner("Thinking..."):
                reply = get_response(st.session_state.history)
            st.session_state.history.append({"role": "assistant", "content": reply})
            st.rerun()

if __name__ == "__main__":
    main()
