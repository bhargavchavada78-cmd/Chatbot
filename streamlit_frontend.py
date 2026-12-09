import streamlit as st
from langgraph_backend import chatbot
from langchain_core.messages import HumanMessage


CONFIG = {'configurable': {'thread_id': 'thread-1'}}

if 'messages_history' not in st.session_state:
    st.session_state['messages_history'] = []


for messages in st.session_state['messages_history']:
    with st.chat_messages(messages['role']):
        st.text(messages['content'])



user_input = st.chat_input('Type here')

if user_input:

    
    st.session_state['messages_history'].append({'role': 'user', 'content': user_input})
    with st.chat_messages('user'):
        st.text(user_input)
    with st.chat_messages('assistant'):
        
        ai_message = st.write_stream(
            messages_chunk.content for messages_chunk, metadata in chatbot.stream(
                {'messages':[HumanMessage(content=user_input)]},
                config = {'configurable' : {'thread_id': 'thread-1'}},
                stream_mod = 'messages'
            )
        )
    st.session_state['messages_history'].append({'role':'assistant','content':ai_messages})   
        

   
