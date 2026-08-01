
# This module initializes and returns the Gemini llm 
import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
load_dotenv(override=True)
# load_dotenv()


def get_llm():
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=os.getenv("GOOGLE_API_KEY"), 
        temperature=0.2
    )



# print(os.getenv("GOOGLE_API_KEY"))