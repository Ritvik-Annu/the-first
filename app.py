import streamlit as st

st.set_page_config(page_title="Silksong Mini Demo", page_icon="🎶")

st.title("🎶 Silksong Mini Demo")
st.write("A simple mockup inspired by Hollow Knight: Silksong.")

# Character info (fictional placeholder text)
st.header("🦗 Main Character: Hornet")

st.write("""
Hornet is a swift and agile warrior exploring a mysterious new kingdom.  
This demo shows a few fictional abilities and mock stats.
""")

# Fake abilities
abilities = {
    "Silk Dash": "A rapid dash powered by silk energy.",
    "Stinger Strike": "A precise forward attack with sharp reach.",
    "Thread Bind": "Momentarily binds an enemy in silk.",
    "Aerial Weave": "Allows quick repositioning in mid-air."
}

ability = st.selectbox("Choose an ability to view details:", list(abilities.keys()))
st.subheader(ability)
st.write(abilities[ability])

# Mock stats
st.header("📊 Character Stats (Demo Only)")
st.bar_chart({
    "Stats": [80, 60, 90, 70],
    "Values": ["Health", "Speed", "Agility", "Damage"]
})

# Fake zone exploration
st.header("🗺️ Explore a Zone")

zones = {
    "Coral Spire": "A glowing tower of coral growths filled with agile enemies.",
    "Fungal Deep": "Warm caverns with bouncing floors and spore creatures.",
    "The Looming City": "A dense settlement with twisting alleys and hidden dangers."
}

zone = st.radio("Choose a zone to explore:", list(zones.keys()))
st.write(f"**Description:** {zones[zone]}")

# Button action
if st.button("Enter Zone"):
    st.success(f"You venture into the **{zone}**!")
    st.write("Enemies appear... but this is only a demo!")

st.caption("This is a fan-made mock demo with placeholder content.")
