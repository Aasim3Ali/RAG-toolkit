from langchain_ollama import OllamaEmbeddings
from langchain_ollama.llms import OllamaLLM
from langchain.chains import LLMChain
from langchain_community.vectorstores import FAISS
from pypdf import PdfReader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.prompts import PromptTemplate
from prompt_rag_pdf import PROMPT_TEMPLATE

embeddings=OllamaEmbeddings(model="nomic-embed-text")
llm=OllamaLLM(model="llama3:8b")

def get_text_from_pdf(pdf):
    text=""
    pdf_reader=PdfReader(pdf)
    for page in pdf_reader.pages:
        text+=page.extract_text()
    return text

def get_db_from_text(text):
    text_splitter=RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=100)
    chunks=text_splitter.split_text(text)
    vector_db=FAISS.from_texts(chunks,embedding=embeddings)
    vector_db.save_local("pdf_vdb")

get_db_from_text(get_text_from_pdf("911Report.pdf"))

chat_history=[]
db=FAISS.load_local("pdf_vdb",embeddings=embeddings,allow_dangerous_deserialization=True)

while True:
    user_query=input("Enter your query: ")

    if user_query in ["exit","quit"]:
        break

    conversation_history="\n".join(chat_history)
    context=db.similarity_search(user_query)
    prompt=PromptTemplate(
        input_variables=["user_query","context","conversation_history"],
        template=PROMPT_TEMPLATE,
    )
    chain=LLMChain(llm=llm,prompt=prompt)
    response=chain.run(user_query=user_query,context=context,conversation_history=conversation_history)
    print(response)
    chat_history.append(f"User:{user_query}")
    chat_history.append(f"Assistant:{response}")
    
