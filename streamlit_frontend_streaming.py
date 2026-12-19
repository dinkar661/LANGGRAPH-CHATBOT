import streamlit as st
from langgraph_backend import chatbot
from langchain_core.messages import HumanMessage


#  st.seesion_state  -> dict -> 
CONFIG = {'configurable': {'thread_id': 'thread-1'}}


if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []



# loading the conversational history
for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.text(message['content'])

# {'role': 'user', 'content': 'Hi'}
# {'role': 'user', 'content': 'Hello'}

user_input = st.chat_input('Type here')

if user_input:

    # first add the message to message history
    st.session_state['message_history'].append({'role': 'user', 'content': user_input})
    with st.chat_message('user'):
        st.text(user_input)

    # first add the message to message history
    
    with st.chat_message('assistant'):

        def generate_response():
            for chunk in chatbot.stream(
                {'messages': [HumanMessage(content=user_input)]},
                config={'configurable': {'thread_id': 'thread-1'}},
                stream_mode='messages',
                version='v2',
            ):
                if chunk["type"] == "messages":
                    message_chunk, metadata = chunk["data"]

                    if message_chunk.content:
                        yield message_chunk.content

        ai_message = st.write_stream(generate_response())


    st.session_state['message_history'].append({'role': 'assistant', 'content': ai_message})    









# for chunk in chatbot.stream(
#     {'messages': [HumanMessage(content='What is the reciepe to make pasta ')]},
#     config = {'configurable': {'thread_id': 'thread-1'}},
#     stream_mode= 'messages',
#     version="v2",
# ):
#     if chunk["type"] == "messages":
#         message_chunk, metadata = chunk["data"]

#         if message_chunk.content:
#             print(message_chunk.content, end=" ", flush=True)