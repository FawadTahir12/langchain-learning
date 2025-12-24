from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser


prompt = PromptTemplate(
    template="Generate detail report about {topic}",
    input_variables=["topic"]
)

prompt2 = PromptTemplate(
    template="Get the summary from the following report: {report}"
)
model = ChatOpenAI()
parser = StrOutputParser()


chain = prompt | model | parser | prompt2 | model | parser
chain.invoke({'topic': 'Django Framework'})