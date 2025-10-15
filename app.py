import streamlit as st
import re

# Function to check password strength
def analyze_password(password):
    strength = 0
    suggestions = []

    # Check length
    if len(password) >= 8:
        strength += 1
    else:
        suggestions.append("Use at least 8 characters.")

    # Uppercase check
    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        suggestions.append("Add at least one uppercase letter.")

    # Lowercase check
    if re.search(r"[a-z]", password):
        strength += 1
    else:
        suggestions.append("Add at least one lowercase letter.")

    # Number check
    if re.search(r"[0-9]", password):
        strength += 1
    else:
        suggestions.append("Add at least one number.")

    # Special character check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1
    else:
        suggestions.append("Add at least one special character.")

    # Strength level
    if strength <= 2:
        level = "Weak 🔴"
    elif strength == 3 or strength == 4:
        level = "Medium 🟠"
    else:
        level = "Strong 🟢"

    return level, suggestions


# Streamlit UI
st.title("🔒 Password Analyzer")
st.write("Type your password below to check its strength and get suggestions:")

password = st.text_input("Enter Password", type="password")

if st.button("Analyze"):
    if password:
        level, suggestions = analyze_password(password)
        st.success(f"Password Strength: {level}")
        if suggestions:
            st.warning("Suggestions to improve your password:")
            for s in suggestions:
                st.write(f"- {s}")
        else:
            st.balloons()
    else:
        st.error("Please enter a password!")

# Footer Message
st.markdown("---")
st.markdown("<h5 style='text-align: center; color: grey;'>Made with ❤️ by Surya pratap Singh</h5>", unsafe_allow_html=True)
