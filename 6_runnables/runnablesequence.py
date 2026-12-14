from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.parsers import StrOutputParser
from langchain.schema.runnable import RunnableSequence

load_dotenv()

prompt1=PromptTemplate(
    template='tell me a joke {topic}',
    input_variable=['topic']
)

model=ChatGoogleGenerativeAI(model='gemini-2.5-flash')

parser=StrOutputParser()

chain=RunnableSequence(prompt,model,parser)

result=chain.invoke({'topic':'AI'})

print(result)