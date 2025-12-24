from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-4", temperature=1.0, max_completion_tokens=200)
response = model.invoke("tell me about machine learning")

print(response.content)