
import streamlit as st
from langgraph_backend import chatbot
from langchain_core.messages import HumanMessage
import uuid

def generate_thread_id():
    thread_id = uuid.uuid4()
    return thread_id

def reset_chat():
    thread_id = generate_thread_id()
    st.session_state['thread_id'] = thread_id
    add.thread(st.session_state['thread_id'])
    st.session_state['message_history'] = []

def add_thread(thread_id):
    if thread_id not in st.session_state['chat_thread']:
        st.session_state['chat_thread'].append(thread_id)

def load_conversation(thread_id):
    return chatbot.get_state(config={'configurable': {'thread_id': thread_id}}).values['messages']
    

CONFIG = {'configurable': {'thread_id': st.session_state['thread_id']}}

if 'messages_history' not in st.session_state:
    st.session_state['messages_history'] = []
if 'thread_id' not in st.session_state:
    st.session_state['thread_id'] = generate_thread_id()

if 'chat_threads' not in st.session__state:
    st.session_state['chat_threads'] = []

add_thread(st.session_state['thread_id'])


     
st.sidebar.title('Langgraph Chatbot')

if st.sidebar.button('New Chat'):
    reset_chat()

st.sidebar.header('My Conversations')



for thread_id in st.session_state['chat_threads'][::-1]:
    if st.sidebar.button(str(thread_id)):
        st.session_state['thread_id']  = thread_id
        message  = load_conversation(thread_id)
        temp_message = []
        for message in messages:
            if isinstance(message,HumanMessage):
                role = 'user'
            else:
                role = 'assistant'
            temp_messages.append({'role' : role,'content':message.content})   



if session_state['message_history']:
    chat_name = st.session_state['messages_history'][0]['content']
    st.sidebar.text(chat_name[:30])

else:
    st.sidebar.text("New Chat")
    

st.sidebar.text(chat_name[:30])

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

