from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnableSequence
from dotenv import load_dotenv

load_dotenv()

prompt = PromptTemplate(
    template='Write a tweet about {topic}',
    input_variables=['topic']
)

model = ChatOpenAI()

parser = StrOutputParser()

prompt2 = PromptTemplate(
    template='Write a LinkedIn Post about {topic}',
    input_variables=['text']
)

parallel_chain = RunnableParallel({
    'tweet': RunnableSequence( prompt, model, parser),
    'tweet': RunnableSequence( prompt2, model, parser)
}
)
print(parallel_chain.invoke({'topic': 'AI'}))