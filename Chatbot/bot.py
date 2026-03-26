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

# ✅ Chat bubble renderer
def render_chat_bubble(role, content):
    if role == "user":
        st.markdown(
            f"""
            <div style='background-color:#4DB6AC; padding:10px 15px; border-radius:15px; 
                        margin:5px 0; max-width:70%; text-align:right; float:right; clear:both;'>
                <b>You:</b><br>{content}
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f"""
            <div style='background-color:#B39DDB; padding:10px 15px; border-radius:15px; 
                        margin:5px 0; max-width:70%; text-align:left; float:left; clear:both;'>
                <b>Therapist:</b><br>{content}
            </div>
            """,
            unsafe_allow_html=True
        )

def main():
    st.title("🧠 Therapist Chatbot (Groq-powered)")

    if "history" not in st.session_state:
        st.session_state.history = []

    # ✅ Display chat history with bubbles
    for h in st.session_state.history:
        render_chat_bubble(h["role"], h["content"])

    user_input = st.text_input("How are you feeling today?", key="input")

    if st.button("Send"):
        if user_input:
            st.session_state.history.append({"role": "user", "content": user_input})
            with st.spinner("Thinking..."):
                reply = get_response(st.session_state.history)
            st.session_state.history.append({"role": "assistant", "content": reply})
            st.rerun()   # ✅ updated for new Streamlit

if __name__ == "__main__":
    main()

    