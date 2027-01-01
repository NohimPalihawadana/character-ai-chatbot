import streamlit as st

from chatbot.personas import PERSONAS, get_persona
from chatbot.openai_service import create_client, generate_response
from chatbot.config import MAX_HISTORY_MESSAGES


# --------------------------------------------------
# 1. Page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Character AI Chatbot",
    page_icon="🤖",
    layout="centered",
)

st.title("🤖 Character AI Chatbot")
st.caption("Have a conversation with your favourite fictional characters.")


# --------------------------------------------------
# 2. Initialise session state
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "active_persona" not in st.session_state:
    st.session_state.active_persona = "Sherlock Holmes"


# --------------------------------------------------
# 3. Create and cache the OpenAI client
# --------------------------------------------------

@st.cache_resource
def get_cached_client():
    return create_client()


try:
    client = get_cached_client()
except ValueError as error:
    st.error(str(error))
    st.info("Please check your .env file and restart the application.")
    st.stop()


# --------------------------------------------------
# 4. Sidebar - Character selection
# --------------------------------------------------

with st.sidebar:
    st.header("Character Settings")

    selected_persona = st.selectbox(
        "Choose your character:",
        options=list(PERSONAS.keys()),
        index=list(PERSONAS.keys()).index(
            st.session_state.active_persona
        ),
    )

    message_count_placeholder = st.empty()

    message_count_placeholder.metric(
    "Messages in conversation",
    len(st.session_state.messages),
    )

    persona = get_persona(selected_persona)

    st.write(persona["description"])

    st.divider()

    st.caption("Model: gpt-4o-mini")

    if st.button("Reset Conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# --------------------------------------------------
# 5. Handle character changes
# --------------------------------------------------

if selected_persona != st.session_state.active_persona:
    st.session_state.messages = []
    st.session_state.active_persona = selected_persona

    st.rerun()


# --------------------------------------------------
# 6. Display conversation history
# --------------------------------------------------

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# --------------------------------------------------
# 7. Process new user messages
# --------------------------------------------------

user_prompt = st.chat_input(
    f"Talk to {selected_persona}..."
)

if user_prompt:

    # Store the user's message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_prompt,
        }
    )

    message_count_placeholder.metric(
    "Messages in conversation",
    len(st.session_state.messages),
    )

    # Display the user's message
    with st.chat_message("user"):
        st.markdown(user_prompt)

    # Generate the character's response
    with st.chat_message("assistant"):

        with st.spinner(f"{selected_persona} is thinking..."):

            try:
                response = generate_response(
                    client=client,
                    system_prompt=persona["system_prompt"],
                    conversation_history=st.session_state.messages[-MAX_HISTORY_MESSAGES:],
                )

                if not response:
                    raise RuntimeError(
                        "The AI returned an empty response. Please try again."
                    )

                # Store the assistant's response
                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": response,
                    }
                )

                message_count_placeholder.metric(
                    "Messages in conversation",
                    len(st.session_state.messages),
                )

                st.markdown(response)

            except RuntimeError as error:
                st.error(str(error))

            except Exception:
                st.error(
                    "An unexpected error occurred. Please try again."
                )