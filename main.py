import os
import time

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0.7,
    max_retries=3
)

def main():
    try:
        response = model.invoke(
            "Explain LangChain in simple words."
        )
        print(response.content)

    except Exception as e:
        print("API Error:", e)

if __name__ == "__main__":
    main()