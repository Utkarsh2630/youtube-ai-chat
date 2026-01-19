import streamlit as st
import os
from dotenv import load_dotenv
from langchain_community.document_loaders import YoutubeLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableParallel, RunnablePassthrough, RunnableLambda
from langchain_core.output_parsers import StrOutputParser

# 1. Load Environment Variables (API Key)
load_dotenv()

# 2. UI Layout
st.set_page_config(page_title="YouTube AI", layout="centered")
st.title("📺 Chat with any YouTube Video")

# Sidebar for Video URL
with st.sidebar:
    st.header("Upload Video")
    url = st.text_input("Enter YouTube URL:")
    process_button = st.button("Process Video")

# 3. Logic: Process Video only when button is clicked
if process_button and url:
    with st.spinner("Analyzing transcript..."):
        try:
            loader = YoutubeLoader.from_youtube_url(url, language=["en", "hi"])
            docs = loader.load()
            
            splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
            chunks = splitter.split_documents(docs)
            
            embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
            vector_store = FAISS.from_documents(chunks, embeddings)
            
            # Save the retriever in session_state so it stays in memory
            st.session_state.retriever = vector_store.as_retriever()
            st.session_state.processed = True
            st.success("Ready to chat!")
        except Exception as e:
            st.error(f"Error: {e}")

# 4. Logic: Chat Interface
if st.session_state.get("processed"):
    # Initialize message history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat Input
    if prompt := st.chat_input("Ask a question about the video"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # RAG Chain
        llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
        template = "Answer based on context: {context}\n\nQuestion: {question}"
        prompt_template = PromptTemplate.from_template(template)

        chain = (
            RunnableParallel({
                "context": st.session_state.retriever | RunnableLambda(lambda docs: "\n\n".join(d.page_content for d in docs)),
                "question": RunnablePassthrough()
            })
            | prompt_template | llm | StrOutputParser()
        )

        with st.chat_message("assistant"):
            response = chain.invoke(prompt)
            st.markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})
else:
    st.info("👈 Please enter a YouTube URL in the sidebar to begin.")