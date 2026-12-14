from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain.output_parsers import StructuredOutputParser,ResponseSchema

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="google/gemma-2-2b-it",
    task="text-generation"
)

model = ChatHuggingFace(llm=llm)

schema=[
    ResponseSchema(name='fact1',desciption='fact1 about the topic'),
    ResponseSchema(name='fact2',desciption='fact2 about the topic'),
    ResponseSchema(name='fact3',desciption='fact3 about the topic'),
    
]

parser=StructuredOutputParser.from_response_schema(schema)

template=PromptTemplate(
    template='give 3 fact about {topic} \n {format_instructions}',
    input_variables=['topic'],
    partial_variables={'format_instruction':parser.get_format_instructions()}
)

chain = template | model | parser

result=chain.invoke({'topic':'black hole'})

print(result)

