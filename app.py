# import streamlit as st
# import os
# from dotenv import load_dotenv
# load_dotenv()

# import openai
# from langchain_openai import ChatOpenAI
# from langchain_core.output_parsers import StrOutputParser
# from langchain_core.prompts import ChatPromptTemplate

# ## langchain tracking 
# os.environ['LANGCHAIN_API_KEY'] = os.getenv("LANGCHAIN_API_KEY")
# os.environ['LANGCHAIN_TRACING_V2']='true'
# os.environ['LANGCHAIN_PROJECT']="Simple Q&A Chatbot With OpenAI"
# os.environ['LANGSMITH_ENDPOINT']="https://api.smith.langchain.com"

# # Lets configure Chat prompt
# prompt = ChatPromptTemplate.from_messages([
#     ("system", "You are a AI Assistant SO answer all the user queries on not more than 5 sentences"),
#     ("user","question:{question}")
# ])

# def generateResponse(question, api_key, llmModelName, temperature, max_tokens):
#     print("Analysing...........")
#     openai.api_key = api_key
#     llm = ChatOpenAI(model=llmModelName, temperature=temperature, max_tokens=max_tokens)
#     output_parser = StrOutputParser()
#     chain = prompt | llm | output_parser
#     answer = chain.invoke({"question" :question })
#     return answer

# st.title("Q&A Chatbot without proper context using OpenAI")
# st.sidebar.title("Fill the Form")

# api_key = st.sidebar.text_input("Enter your API key", type="password")

# llmModelName = st.sidebar.selectbox("Select your preferred model", ['gpt-4o', 'gpt-4o-mini', 'gpt-4'])

# temperature = st.sidebar.slider("Temperature :",  min_value=0.0, max_value=1.0, step=0.1, value=0.5)
# max_tokens = st.sidebar.slider("Max Tokens :",  min_value=20, max_value=500, value=70)

# st.write('Ask me a question :')
# user_input = st.text_input("Ask (You):")

# if st.button("Click Me!"):
#     if user_input is not None:
#         response = generateResponse(user_input, api_key, llmModelName, temperature, max_tokens)
#         st.write(response)
#     else:
#         st.write("Please provide a valid query")


import streamlit as st
import os
import webbrowser
from dotenv import load_dotenv
load_dotenv()

import openai
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

## langchain tracking 
os.environ['LANGCHAIN_API_KEY'] = os.getenv("LANGCHAIN_API_KEY")
os.environ['LANGCHAIN_TRACING_V2']='true'
os.environ['LANGCHAIN_PROJECT']="Simple Q&A Chatbot With OpenAI"

# Lets configure Chat prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a AI Assistant SO answer all the user queries on not more than 5 sentences. Dont give me what you think, Just provide me the answer. "),
    ("user","question:{question}")
])

def generateResponse(question, api_key, llmModelName, temperature, max_tokens):
    print(f"Analysing ..... with {llmModelName}")
    llm = ChatGroq(model=llmModelName, temperature=temperature, max_tokens=max_tokens)
    output_parser = StrOutputParser()
    chain = prompt | llm | output_parser
    answer = chain.invoke({"question" :question })
    return answer

def open_link():
    webbrowser.open("https://groq.com/")

st.title("Q&A Chatbot without proper context using Groq ")
st.sidebar.title("Fill the Form")

api_key = '' # st.sidebar.text_input("Enter your API key", type="password")

groq_models = ['llama-3.1-8b-instant',
 'llama-3.3-70b-versatile',
 'meta-llama/llama-guard-4-12b',
 'deepseek-r1-distill-llama-70b',
 'meta-llama/llama-4-maverick-17b-128e-instruct',
 'meta-llama/llama-4-scout-17b-16e-instruct',
 'moonshotai/kimi-k2-instruct',
 'openai/gpt-oss-120b',
 'openai/gpt-oss-20b',
 'qwen/qwen3-32b',
 'compound-beta',
 'compound-beta-mini']

llmModelName = st.sidebar.selectbox("Select your preferred model", groq_models)

temperature = st.sidebar.slider("Temperature :",  min_value=0.0, max_value=1.0, step=0.1, value=0.5)
max_tokens = st.sidebar.slider("Max Tokens :",  min_value=20, max_value=1500, value=70)

st.write('Ask me a question :')
user_input = st.text_input("Ask (You):")

if st.button("Submit"):
    if user_input is not None:
        response = generateResponse(user_input, api_key, llmModelName, temperature, max_tokens)
        st.write(response)
    else:
        st.write("Please provide a valid query")