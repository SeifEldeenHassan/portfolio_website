import streamlit as st  # to write it st instead of streamlit

import google.generativeai as genai
api_key = st.secrets["GOOGLE_API_KEY"]
genai.configure(api_key= api_key)
model = genai.GenerativeModel("gemini-2.5-flash")

col1, col2 = st.columns(2)    # to devide the page into two parts
with col1:
    st.title("under testing website")           # to run the website we write in terminal->command prompt : streamlit run portfolio_website.py
# if there is error 'streamlit' is not recognized as an internal or external command, operable program or batch file. and (.venv) not existing write this in terminal: .venv\Scripts\activate
    # st.write("...") ---> for very small typing // st.subheader("...") ---> for medium typing
    st.subheader("hii :wave:")  # to write wave imoji -->: :wave:
with col2:
    st.title("title 2")
persona = """                                    
        you are an Ai bot that answer question about me so pretend as me. my name is seif. i am 24 years old. i studied engineering.        
        """                                 # to write about me + in prompt
user_ques = st.text_input("ask me here")
if st.button("ask", use_container_width=400):
    prompt = persona +"Here is the question that the user asked: "+user_ques
    response = model.generate_content(prompt)
    st.write(response.text)

col1, col2 = st.columns(2)
with col1:
    st.subheader("youtube")
    st.write("- test1")
    st.write("- test2")
with col2:
    st.write(" ")
    st.video("https://youtu.be/FPNTWe1A-04?si=zxMiCTIk23vLqKXf")
st.title(" ")
st.slider("programing",0, 100, 70)                # to have a slide
st.file_uploader("upload your file here")         # to upload a file














