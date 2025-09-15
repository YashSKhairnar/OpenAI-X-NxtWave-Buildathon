# app.py
import streamlit as st
from legal_content import legal_data, suggested_questions
import textwrap

# Page config
st.set_page_config(page_title="Legal Assistant", page_icon="⚖️", layout="wide")
st.title("⚖️ Indian Law Assistant Prototype")
st.write("Simulated AI assistant for Indian laws with scenario analysis!")

# Initialize chat history
if "history" not in st.session_state:
    st.session_state.history = []

# Sidebar: Choose category
category = st.sidebar.selectbox("Choose category:", list(legal_data.keys()))
st.sidebar.write("💡 Suggested Questions:")
for q in suggested_questions[category]:
    if st.sidebar.button(q):
        st.session_state.history.append(("You", q))
        st.session_state.history.append(("Assistant", legal_data[category][q]))

# Main chat input
user_input = st.text_input("Type your legal question:")

# Image upload + scenario description
uploaded_file = st.file_uploader("Upload an image of the scenario (optional)", type=["png", "jpg", "jpeg"])
scenario_description = st.text_area("Describe the scenario (optional)")

# Submit button
if st.button("Submit"):
    # Process text question
    if user_input.strip() != "":
        answer = legal_data[category].get(user_input.strip(),
                                         "Sorry, answer not found. Try a suggested question.")
        st.session_state.history.append(("You", user_input.strip()))
        st.session_state.history.append(("Assistant", answer))

    # Process scenario description / uploaded image
    if uploaded_file or scenario_description.strip() != "":
        scenario_text = scenario_description.strip() if scenario_description else "Uploaded image scenario"
        st.session_state.history.append(("You", f"Scenario: {scenario_text}"))

        # Offline prototype advice based on keywords
        if "traffic" in scenario_text.lower():
            scenario_advice = "Traffic Law Advice:\n- Wear helmets/seatbelts\n- Follow traffic signals\n- Avoid drunk driving"
        elif "consumer" in scenario_text.lower():
            scenario_advice = "Consumer Rights Advice:\n- Keep receipt\n- Contact seller first\n- File complaint at consumer forum if unresolved"
        elif "harassment" in scenario_text.lower() or "women" in scenario_text.lower():
            scenario_advice = "Women Safety Advice:\n- Contact police or ICC\n- Use emergency helpline 1091\n- Document evidence"
        else:
            scenario_advice = "General Advice:\n- Consult local laws\n- Document the incident\n- Contact authorities if necessary"

        st.session_state.history.append(("Assistant", scenario_advice))

# Display chat
st.write("---")
for sender, msg in st.session_state.history:
    if sender == "You":
        st.markdown(f"**You:** {msg}")
    else:
        st.markdown(f"**Assistant:** {textwrap.fill(msg, width=100)}")

# Download chat history
def save_chat():
    content = ""
    for sender, msg in st.session_state.history:
        content += f"{sender}: {msg}\n"
    return content

st.download_button("💾 Download Chat History", data=save_chat(), file_name="legal_chat.txt")
