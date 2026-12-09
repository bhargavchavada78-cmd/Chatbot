
import streamlit as st
from langgraph_backend import chatbot
from langchain_core.messages import HumanMessage

CONFIG = {'configurable': {'thread_id': 'thread-1'}}

if 'messages_history' not in st.session_state:
    st.session_state['messages_history'] = []

# Display previous messages
for messages in st.session_state['messages_history']:
    with st.chat_message(messages['role']):
        st.write(messages['content'])

user_input = st.chat_input('Type here')

if user_input:

    st.session_state['messages_history'].append({
        'role': 'user',
        'content': user_input
    })

    with st.chat_message('user'):
        st.write(user_input)

    with st.chat_message('assistant'):

        ai_messages = st.write_stream(
            messages_chunk.content
            for messages_chunk, metadata in chatbot.stream(
                {'messages': [HumanMessage(content=user_input)]},
                config=CONFIG,
                stream_mode='messages'
            )
            if messages_chunk.content
        )

    st.session_state['messages_history'].append({
        'role': 'assistant',
        'content': ai_messages
    })

