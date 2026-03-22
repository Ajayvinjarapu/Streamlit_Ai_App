import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
st.title("AI Text Improver")
user_input = st.text_area("Enter your text")

if st.button("Improve Text"):
    if user_input:
        prompt = f"""
You are an expert writing assistant.

Improve the following text by:
- Fixing grammar
- Making it clear and professional
- Keeping meaning same

Text:
{user_input}
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        output = response.choices[0].message.content
        st.subheader("Improved Text:")
        st.write(output)