# rag.py
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain.schema.runnable import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

# โหลดและเตรียมข้อมูล (ทำครั้งเดียว)
def prepare_vectorstore():
    loader = TextLoader("data.txt", encoding="utf-8")
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
    chunks = splitter.split_documents(documents)

    embedding = OpenAIEmbeddings()
    vectorstore = FAISS.from_documents(chunks, embedding)

    return vectorstore

# สร้าง RAG chain
def create_rag_chain(vectorstore):
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

    prompt = ChatPromptTemplate.from_messages([
        ("system", "คุณคือผู้ช่วย AI ของบริษัท ใช้ข้อมูลจากเอกสารเท่านั้นในการตอบ หากไม่มีข้อมูลให้ตอบว่า 'ขออภัย ข้อมูลนี้ไม่มีในเอกสาร'"),
        ("human", "คำถาม: {question}\nข้อมูลที่เกี่ยวข้อง: {context}")
    ])

    llm = ChatOpenAI(model="gpt-5-mini")
    rag_chain = (
        {"context": retriever, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    return rag_chain

# โหลด vectorstore และ chain
vectorstore = prepare_vectorstore()
rag_chain = create_rag_chain(vectorstore)

# ฟังก์ชันหลักให้ FastAPI เรียก
def ask_question(question: str):
    try:
        response = rag_chain.invoke(question)
        return response
    except Exception as e:
        return f"เกิดข้อผิดพลาด: {str(e)}"
