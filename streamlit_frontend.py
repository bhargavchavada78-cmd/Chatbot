import streamlit as st
from langgraph_backend import chatbot
from langchain_core.messages import HumanMessage


CONFIG = {'configurable': {'thread_id': 'thread-1'}}

if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []


for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.text(message['content'])



user_input = st.chat_input('Type here')

if user_input:

    
    st.session_state['message_history'].append({'role': 'user', 'content': user_input})
    with st.chat_message('user'):
        st.text(user_input)
    with st.chat_massage('assistant'):
        
        ai_massage = st.write_stream(
            massage_chunk.content for massage_chunk, metadata in chatbot.stream(
                {'massage':[HumanMessage(content=user_input)]},
                config = {'configurable' : {'thread_id': 'thread-1'}},
                stream_mod = 'message'
            )
        )
     st.session_state['message_history'].append({'role':'assistant','content':ai_message})   
        

   
