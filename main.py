
import os
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain_groq import ChatGroq

load_dotenv()


def main():

    information = """
    Elon Reeve Musk (born June 28, 1971) is an industrialist.
    He is the CEO of Tesla and SpaceX.

    Born in Pretoria, South Africa, Musk emigrated to Canada in 1989.
    He received bachelor's degrees from the University of Pennsylvania.

    In 1995, he co-founded Zip2.
    Later, he co-founded X.com, which eventually became PayPal.

    In 2002, Musk founded SpaceX.
    He joined Tesla as an investor in 2004 and became its CEO in 2008.

    He co-founded OpenAI in 2015 and later founded xAI.
    In 2022, he acquired Twitter and rebranded it as X.
    """

    summary_template = """
    Given the information below, provide a concise summary
    in 3-4 sentences.

    Information:
    {information}
    """

    summary_prompt_template = PromptTemplate(
        input_variables=["information"],
        template=summary_template
    )

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        temperature=0,
        max_retries=3
    )

    # Alternative: Groq
    # llm = ChatGroq(
    #     model="openai/gpt-oss-120b",
    #     temperature=0,
    #     max_retries=3
    # )

    chain = summary_prompt_template | llm

    response = chain.invoke({
        "information": information
    })

    print("Summary:", response.content)


if __name__ == "__main__":
    main()
