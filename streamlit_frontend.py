import streamlit as st
import os

os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]

os.environ["LANGSMITH_TRACING"] = "true"
os.environ["LANGSMITH_ENDPOINT"] = st.secrets["LANGSMITH_ENDPOINT"]
os.environ["LANGSMITH_API_KEY"] = st.secrets["LANGSMITH_API_KEY"]
os.environ["LANGSMITH_PROJECT"] = st.secrets["LANGSMITH_PROJECT"]
from langsmith import Client

client = Client()

try:
    print(client.info)
    st.success("LangSmith connection successful")
except Exception as e:
    st.error(f"LangSmith Error: {e}")



from langsmith import Client

client = Client()

if st.button("Check LangSmith Traces"):

    projects = list(client.list_projects())

    st.write("Projects found:")

    for project in projects:
        st.write(project.name)

    runs = list(
        client.list_runs(
            project_name="Chatbot Project",
            limit=5
        )
    )

    st.write("Number of traces:", len(runs))

    for run in runs:
        st.write(run.name, run.run_type)

from langsmith import traceable
from langsmith.run_helpers import tracing_context

@traceable(name="My First Trace")
def test_trace():
    return "Tracing is working!"

if st.button("Test LangSmith"):
    with tracing_context(project_name="Chatbot Project"):
        result = test_trace()

    st.success(result)


from langgraph_backend import chatbot
import streamlit as st
from langgraph_backend import chatbot, retriev_all_thread
from langchain_core.messages import HumanMessage, AIMessage
import uuid

# **************************************** utility functions *************************
st.write("Groq key:", bool(os.environ.get("GROQ_API_KEY")))
st.write("LangSmith key:", bool(os.environ.get("LANGSMITH_API_KEY")))
st.write("Tracing:", os.environ.get("LANGSMITH_TRACING"))
def generate_thread_id():
    thread_id = uuid.uuid4()
    return thread_id

def reset_chat():
    thread_id = generate_thread_id()
    st.session_state['thread_id'] = thread_id
    add_thread(st.session_state['thread_id'])
    st.session_state['message_history'] = []

def add_thread(thread_id):
    if thread_id not in st.session_state['chat_threads']:
        st.session_state['chat_threads'].append(thread_id)

def load_conversation(thread_id):
    state = chatbot.get_state(config={'configurable': {'thread_id': thread_id}})
    # Check if messages key exists in state values, return empty list if not
    return state.values.get('messages', [])


# **************************************** Session Setup ******************************
if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []

if 'thread_id' not in st.session_state:
    st.session_state['thread_id'] = generate_thread_id()

if 'chat_threads' not in st.session_state:
    st.session_state['chat_threads'] = retriev_all_thread()

add_thread(st.session_state['thread_id'])


# **************************************** Sidebar UI *********************************

st.sidebar.title('LangGraph Chatbot')

if st.sidebar.button('New Chat'):
    reset_chat()

st.sidebar.header('My Conversations')

for thread_id in st.session_state['chat_threads'][::-1]:
    if st.sidebar.button(str(thread_id)):
        st.session_state['thread_id'] = thread_id
        messages = load_conversation(thread_id)

        temp_messages = []

        for msg in messages:
            if isinstance(msg, HumanMessage):
                role='user'
            else:
                role='assistant'
            temp_messages.append({'role': role, 'content': msg.content})

        st.session_state['message_history'] = temp_messages
      
    


# loading the conversation history
for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.text(message['content'])

user_input = st.chat_input('Type here')

if user_input:

    # first add the message to message_history
    st.session_state['message_history'].append({'role': 'user', 'content': user_input})
    with st.chat_message('user'):
        st.text(user_input)

    CONFIG = {'configurable': {'thread_id': st.session_state['thread_id']}}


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

    st.session_state['message_history'].append({
        'role': 'assistant',
        'content': ai_messages
    })

