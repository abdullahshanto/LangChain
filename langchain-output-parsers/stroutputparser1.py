
load_dotenv()


model = ChatGoogleGenerativeAI(model="gemini-2.0-flash")



# 2nd prompt -> summary
template2 = PromptTemplate(
    template='Write a 5 line summary on the following text. /n {text}',
    input_variables=['text']
)


