## The idea: Streamlit turns a Python script into a web page that runs on your PC. 
# The page only handles what you see. Your answer() function still does the work.


import streamlit as st
from answer import answer
from search import collection

st.title("Bank Card Agreement Assistant")

labels = collection.get(include=["metadatas"])["metadatas"]
banks = sorted({label["bank"] for label in labels})
choice = st.sidebar.selectbox("Bank", ["All banks"] + banks)
bank = None if choice == "All banks" else choice

if "messages" not in st.session_state:
    st.session_state.messages = []

def show(message):
    with st.chat_message(message["role"]):
        st.markdown(message["text"].replace("$", "\\$"))
        if message["hits"]:
            with st.expander("Sources given to the model"):
                for hit in message["hits"]:
                    st.write(f"{hit['bank']}, page {hit['page']} (score {hit['score']:.2f})")
                    st.text(hit["text"])

for message in st.session_state.messages:
    show(message)

question = st.chat_input("Ask about a credit card agreement")
if question:
    user_message = {"role": "user", "text": question, "hits": []}
    st.session_state.messages.append(user_message)
    show(user_message)
    with st.spinner("Reading the agreements..."):
        text, hits = answer(question, bank)
    bot_message = {"role": "assistant", "text": text, "hits": hits}
    st.session_state.messages.append(bot_message)
    show(bot_message)