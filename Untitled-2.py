import streamlit as st
import random

# Page config
st.set_page_config(
    page_title="Fake Headline Generator",
    page_icon="📰",
    layout="centered"
)

# Title & subtitle
st.title("📰 Fake Breaking News Generator")
st.subheader("Funny • Random • Entertainment Only 😂")

st.markdown("---")

# Data
subjects = [
    "Nayab",
    "Amna G",
    "Iram",
    "Toper Fiza",
    "A group of pagals",
    "A farmer Zuhaib",
    "Coder Abdullah"
]

actions = [
    "launches",
    "works at",
    "eats",
    "looks at",
    "forgets",
    "dances with",
    "jumps on"
]

place_or_things = [
    "Dom's Cafe ☕",
    "Nathia Gali farms 🌄",
    "toys 🧸",
    "angry dogs 🐕",
    "K2 mountain 🏔️",
    "golgappay near Sports Cafe 🌯",
    "the mirror and gets shocked 😱"
]

# Button
if st.button("🔥 Generate Breaking News"):
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(place_or_things)

    headline = f"🚨 Breaking News: **{subject} {action} {place_or_thing}**"
    st.success(headline)

st.markdown("---")

# Footer
st.markdown(
    """
    💡 *This app is just for fun & entertainment*  
    ✨ **Made by Ayesha Arif**  
    📊 Data Science Student
    """
)

