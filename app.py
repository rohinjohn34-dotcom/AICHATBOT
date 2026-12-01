
import streamlit as st
from chatbot import chatbot_response
import time

# Clear Chat Function
def clear_chat():
    st.session_state.messages = []
    st.session_state.pop("pending_prompt", None)


# Page configuration
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="wide"
)


with st.sidebar:

    
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.image("assets/digit_logo.png", width=110)

    st.markdown(
        "<h2 style='text-align:center; color:#6366F1; "
        "font-size:22px;'>Digit Info Solutions</h2>"
        "<p style='text-align:center; font-size:13px;'>"
        "AI-Powered Company Assistant</p>",
        unsafe_allow_html=True
    )



    st.divider()

    st.subheader("About Us")

    st.write(
        "We provide digital solutions to help "
        "businesses grow online."
    )

    st.divider()

    st.subheader("Our Services")

    st.markdown("""
    - Website Design & Development
    - SEO
    - Google Ads
    - Social Media Marketing
    - Content Marketing
    - Custom Software Development
    """)

    st.divider()

    st.markdown(
        "[Visit Our Website](https://digitinfosolutions.com)"
    )

    st.caption("Digit Info Solutions | Version 1.0")

    st.divider()

    st.button(
        "🗑️ Clear Chat",
        use_container_width=True,
        on_click=clear_chat,
        key="clear_chat_button"
    )

# Company Branding
col1, col2 = st.columns([1, 4])

with col1:
    st.image("assets/digit_logo.png", width=120)

with col2:
    st.title("Digit Info Solutions")
    st.caption("AI-Powered Company Assistant")

st.divider()

st.markdown("""
<div style="
    background-color: #1F2937;
    padding: 20px;
    border-radius: 12px;
    text-align: center;
">
    <h2 style="color: #A78BFA;">
        Welcome to Digit Info Solutions! 👋
    </h2>
    <p style="font-size: 16px;">
        Your AI-powered assistant is here to help.
        Ask me about our services, website development,
        digital marketing and more!
    </p>
</div>
""", unsafe_allow_html=True)

# Initialize chat history
if "messages" not in st.session_state:

    st.session_state.messages = []


# Suggested questions
def set_prompt(question):

    st.session_state.pending_prompt = question

# Suggested Questions
if len(st.session_state.messages) == 0:

    st.subheader("💡 How can I help you?")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.button(
            "🤖 What is AI?",
            use_container_width=True,
            on_click=set_prompt,
            args=("What is Artificial Intelligence?",),
            key="ai_button"
        )

        st.button(
            "🧠 What is Machine Learning?",
            use_container_width=True,
            on_click=set_prompt,
            args=("What is Machine Learning?",),
            key="ml_button"
        )

        st.button(
            "🐍 What is Python?",
            use_container_width=True,
            on_click=set_prompt,
            args=("What is Python?",),
            key="python_button"
        )

    with col2:
        st.button(
            "🔬 What is Deep Learning?",
            use_container_width=True,
            on_click=set_prompt,
            args=("What is Deep Learning?",),
            key="dl_button"
        )

        st.button(
            "📊 What is Data Science?",
            use_container_width=True,
            on_click=set_prompt,
            args=("What is Data Science?",),
            key="ds_button"
        )

        st.button(
            "🛡️ What is Cybersecurity?",
            use_container_width=True,
            on_click=set_prompt,
            args=("What is Cybersecurity?",),
            key="cybersecurity_button"
        )

    st.divider()

    st.subheader("🏢 About Our Company", anchor="about-our-company")

    col1, col2 = st.columns(2)

    with col1:
        st.button(
            "🌐 Our Services",
            use_container_width=True,
            on_click=set_prompt,
            args=("What services do you offer?",),
            key="services_button"
        )

        st.button(
            "💻 Website Development",
            use_container_width=True,
            on_click=set_prompt,
            args=("Tell me about website development",),
            key="website_button"
        )

    with col2:
        st.button(
            "📈 Digital Marketing",
            use_container_width=True,
            on_click=set_prompt,
            args=("What is digital marketing?",),
            key="digital_marketing_button"
        )

        st.button(
            "📞 Contact Information",
            use_container_width=True,
            on_click=set_prompt,
            args=("How can I contact your company?",),
            key="contact_button"
        )

# Chat message styling
st.markdown("""
<style>
.user-message {
    display: flex;
    justify-content: flex-end;
    margin: 5px 0;
}

.user-bubble {
    background-color: #4F46E5;
    color: white;
    padding: 12px 18px;
    border-radius: 18px 18px 4px 18px;
    max-width: 70%;
    font-size: 15px;
}

.bot-message {
    display: flex;
    justify-content: flex-start;
    margin: 5px 0;
}

.bot-bubble {
    background-color: #1F2937;
    color: white;
    padding: 12px 18px;
    border-radius: 18px 18px 18px 4px;
    max-width: 75%;
    font-size: 15px;
}
</style>
""", unsafe_allow_html=True)

# Display chat history
for message in st.session_state.messages:

    if message["role"] == "user":

        st.markdown(
            f"""
            <div class="user-message">
                <div class="user-bubble">
                    👤 {message["content"]}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            f"""
            <div class="bot-message">
                <div class="bot-bubble">
                    🤖 {message["content"]}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


# Chat input
user_input = st.chat_input("Ask your question here...")


# Handle suggested question
if "pending_prompt" in st.session_state:

    user_input = st.session_state.pop("pending_prompt")


# Generate chatbot response
if user_input:

    # User message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Assistant response
    # Assistant response
    with st.spinner("🤖 Digit AI is thinking..."):

        time.sleep(3)

        response = chatbot_response(user_input)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    st.rerun()
