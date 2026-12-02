import os
import time

from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0,
    max_retries=3
)

# llm = ChatGroq(
#     model="openai/gpt-oss-120b",
#     temperature=0,
#     max_retries=3
# )

def main():
    try:
        response = llm.invoke(
            "Explain LangChain in simple words."
        )
        print(response.content)

    except Exception as e:
        print("API Error:", e)

if __name__ == "__main__":
    main()