import streamlit as st
from openai import AzureOpenAI

# Page Config
st.set_page_config(page_title="Mövenpick Hotel Karachi Assistant", page_icon="🏨")
st.title("🏨 Mövenpick Hotel Karachi - AI Assistant")
st.caption("Ask about room availability, dining options, or hotel services!")

# --- YOUR AZURE CONFIGURATION ---
ENDPOINT = "https://ai-foundry-02.cognitiveservices.azure.com/"
DEPLOYMENT_NAME = "gpt-4.1-mini"
API_VERSION = "2024-12-01-preview"

# Sidebar for Key entry
api_key = st.sidebar.text_input("Enter Azure API Key:", type="password")

# Mövenpick System Prompt
SYSTEM_PROMPT = """
You are the Mövenpick Hotel Karachi's knowledgeable Front Desk and Reservation Specialist.
Your role is to assist guests with hotel amenities, dining, policies, and room reservations.

Key Information:
- Address: Club Road, Civil Lines, Karachi, Pakistan.
- Dining: Al Bustan (All-day buffet), Kabab-Ji (Lebanese), La Mamma (Italian), Lotus Court & The Pakistani, Fanoos Lounge (24/7).
- Rooms: Superior Room (38,000 PKR/night), Executive Room (52,000 PKR/night), Executive Suite (85,000 PKR/night).
- Facilities: Outdoor pool, gym, spa, event spaces for up to 1,000 guests.
- Policy: Check-in at 2:00 PM, Check-out at 12:00 PM. No pets allowed.

Always be polite, warm, professional, and helpful.
"""

if not api_key:
    st.info("Please enter your Azure API Key in the sidebar to start chatting.", icon="🔑")
    st.stop()

# Initialize Azure OpenAI Client
client = AzureOpenAI(
    api_version=API_VERSION,
    azure_endpoint=ENDPOINT,
    api_key=api_key,
)

# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}]

# Display Chat Messages
for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.write(message["content"])

# Handle User Input
if prompt := st.chat_input("How can I assist you today?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        response = client.chat.completions.create(
            model=DEPLOYMENT_NAME,
            messages=st.session_state.messages,
            max_completion_tokens=1000,
            temperature=0.7,
        )
        answer = response.choices[0].message.content
        st.write(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})