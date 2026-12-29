from langchain_community.document_loaders import TextLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from gemini_config import BASE_DIR, create_gemini_model

model = create_gemini_model()

prompt = PromptTemplate(
    template='Write a concise summary of the following document:\n\n{document}',
    input_variables=['document'],
)

parser = StrOutputParser()

loader = TextLoader(str(BASE_DIR / 'cricket.txt'), encoding='utf-8')

docs = loader.load()



