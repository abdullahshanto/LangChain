from langchain_community.document_loaders import WebBaseLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from gemini_config import create_gemini_model

model = create_gemini_model()

prompt = PromptTemplate(
    template='Answer the question below using only the provided webpage text.\n\nQuestion: {question}\n\nWebpage text:\n{text}',
    input_variables=['question', 'text'],
)

parser = StrOutputParser()

url = 'https://www.flipkart.com/apple-macbook-air-m2-16-gb-256-gb-ssd-macos-sequoia-mc7x4hn-a/p/itmdc5308fa78421'
loader = WebBaseLoader(url)

docs = loader.load()


chain = prompt | model | parser

print(chain.invoke({
    'question': 'What product is being discussed?',
    'text': docs[0].page_content,
}))