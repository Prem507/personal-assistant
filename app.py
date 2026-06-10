import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# Load .env file
load_dotenv()

# Groq Client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Memory
if "memory" not in st.session_state:
    st.session_state.memory = []

# AI Agents

def chat_agent(query):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a helpful AI assistant."},
            {"role": "user", "content": query}
        ]
    )

    return response.choices[0].message.content


def task_agent(query):
    prompt = f"""
Create a task plan for:

{query}

Return:
1. Goal
2. Steps
3. Timeline
4. Priority
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content


def email_agent(query):
    prompt = f"""
Write a professional email for:

{query}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content


def summarize_agent(query):
    prompt = f"""
Summarize the following:

{query}

Use bullet points.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content


# Router

def route_query(query):
    q = query.lower()

    if "email" in q:
        return email_agent(query)

    elif "plan" in q or "roadmap" in q or "schedule" in q:
        return task_agent(query)

    elif "summarize" in q:
        return summarize_agent(query)

    else:
        return chat_agent(query)


# UI

st.set_page_config(page_title="Agentic AI Assistant")

st.title("Agentic AI Personal Assistant")

user_input = st.text_area(
    "Ask anything",
    height=120
)

if st.button("Run Agent"):

    if user_input.strip():

        with st.spinner("Thinking..."):

            result = route_query(user_input)

            st.session_state.memory.append(
                {
                    "question": user_input,
                    "answer": result
                }
            )

            st.subheader("Response")
            st.write(result)

# Memory

st.subheader("Conversation History")

for item in reversed(st.session_state.memory):

    st.markdown(f"**You:** {item['question']}")
    st.markdown(f"**Assistant:** {item['answer']}")
    st.markdown("---")
