import streamlit as st
from transformers import pipeline
from textblob import TextBlob
import pandas as pd

# Load a Hugging Face text2text-generation pipeline (better for instructions)
generator = pipeline("text2text-generation", model="google/flan-t5-small")

# Function to generate a response
def generate_response(user_message):
    try:
        # Add an instruction so the model replies empathetically
        prompt = f"Respond empathetically to the following message: {user_message}"
        result = generator(prompt, max_new_tokens=100)
        return result[0]["generated_text"]
    except Exception as e:
        return f"Error: {str(e)}"

# Sentiment analysis
def analyze_sentiment(text):
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity
    if polarity > 0.5:
        return "Very Positive", polarity
    elif 0.1 < polarity <= 0.5:
        return "Positive", polarity
    elif -0.1 <= polarity <= 0.1:
        return "Neutral", polarity
    elif -0.5 < polarity < -0.1:
        return "Negative", polarity
    else:
        return "Very Negative", polarity

# Coping strategies
def provide_coping_strategy(sentiment):
    strategies = {
        "Very Positive": "Keep up the positive vibes! Consider sharing your good mood with others.",
        "Positive": "It's great to see you're feeling positive. Keep doing what you're doing!",
        "Neutral": "Feeling neutral is okay. Consider engaging in activities you enjoy.",
        "Negative": "It seems you're feeling down. Try to take a break and do something relaxing.",
        "Very Negative": "I'm sorry to hear that you're feeling very negative. Consider talking to a friend or seeking professional help."
    }
    return strategies.get(sentiment, "Keep going, you're doing great!")

# Disclaimer
def display_disclaimer():
    st.sidebar.markdown("## ⚠ Data Privacy Disclaimer")
    st.sidebar.write("This app does not permanently store your data. Please avoid sharing sensitive information.")

# Streamlit app
st.title("🧠 Mental Health Support Chatbot (Empathetic Mode)")

if 'messages' not in st.session_state:
    st.session_state['messages'] = []
if 'mood_tracker' not in st.session_state:
    st.session_state['mood_tracker'] = []

with st.form(key='chat_form'):
    user_message = st.text_input("You:")
    submit_button = st.form_submit_button("Send")

if submit_button and user_message:
    st.session_state['messages'].append(("You", user_message))
    sentiment, polarity = analyze_sentiment(user_message)
    coping_strategy = provide_coping_strategy(sentiment)
    response = generate_response(user_message)
    st.session_state['messages'].append(("Bot", response))
    st.session_state['mood_tracker'].append((user_message, sentiment, polarity))

for sender, message in st.session_state['messages']:
    st.text(f"{sender}: {message}")

if st.session_state['mood_tracker']:
    mood_data = pd.DataFrame(st.session_state['mood_tracker'], columns=["Message", "Sentiment", "Polarity"])
    st.line_chart(mood_data['Polarity'])

if user_message:
    st.write(f"💡 Suggested Coping Strategy: {coping_strategy}")

st.sidebar.title("Resources")
st.sidebar.write("If you need immediate help, please contact:")
st.sidebar.write("1. National Suicide Prevention Lifeline: 1-800-273-8255")
st.sidebar.write("2. Crisis Text Line: Text 'HELLO' to 741741")
st.sidebar.write("[More Resources](https://www.mentalhealth.gov/get-help/immediate-help)")

if st.sidebar.button("Show Session Summary"):
    st.sidebar.write("### Session Summary")
    for i, (message, sentiment, polarity) in enumerate(st.session_state['mood_tracker']):
        st.sidebar.write(f"{i + 1}. {message} - Sentiment: {sentiment} (Polarity: {polarity})")

display_disclaimer()