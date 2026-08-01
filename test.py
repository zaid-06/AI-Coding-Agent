# import os
# from dotenv import load_dotenv
# from langchain_google_genai import ChatGoogleGenerativeAI

# load_dotenv()

# llm = ChatGoogleGenerativeAI(
#     model="gemini-2.5-flash",
#     temperature=0
# )

# response = llm.invoke("Say hello")

# print(response.content)




# from dotenv import load_dotenv
# import os

# # Load .env file and override existing environment variables
# load_dotenv(override=True)


# class Settings:
#     GOOGLE_API_KEY: str = os.environ["GOOGLE_API_KEY"]


# settings = Settings()


# llm = ChatGoogleGenerativeAI(
#     model="gemini-2.5-flash",
#     google_api_key=settings.GOOGLE_API_KEY,
#     temperature=0,
# )

# response = llm.invoke("Say hello")

# print(response.content)


# from dotenv import load_dotenv
# import os

# load_dotenv(override=True)

# key = os.getenv("GOOGLE_API_KEY")

# print("Key prefix:", key[:8] if key else None)
# print("Key length:", len(key) if key else 0)

from dotenv import load_dotenv
import os

load_dotenv(override=True)

key = os.getenv("GOOGLE_API_KEY")

print("Key:", repr(key))
print("Length:", len(key))
print("Starts with:", key[:5])