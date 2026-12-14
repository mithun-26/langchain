from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser


load_dotenv()

prompt=PromptTemplate(
    template='give a summary of this person {name}',
    input_variables=['name']
)

model = ChatGoogleGenerativeAI(model='gemini-3.8-flash')

parser=StrOutputParser()

chain=prompt|model|parser

result=chain.invoke({'name':'donald trump'})

print('result.content')