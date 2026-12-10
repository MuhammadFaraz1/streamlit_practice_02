import streamlit as st
import pandas as pd

# st.logo("CreatorHub",size="medium")
st.title("CreatorHub — Episode & Media Studio")
st.caption("v2.0 • Interactive Episode Planner & Analytics Dashboard")
"""
Welcome to **CreatorHub** — ek *all-in-one* studio jahan aap apne upcoming podcast ya video episodes plan, preview aur analyze kar sakte hain.
- **Episode Form:** Apne episode ki details ek saath submit karein.
- **Media Preview:** Cover art, audio teaser aur video trailer check karein.
- **Live Metrics:** Growth aur channel performance track karein.
"""
st.divider()

st.header("Studio Overview")
container = st.container(border=True)
container1 = st.container(border=True)
container2 = st.container(border=True)
container.metric("Published Episodes","24","+3 this month")
container1.metric("Avg. Listeners / Episode","8,940","+14%")
container2.metric("Production Cost / Episode","$120","-15%")
st.write("🎙️ Studio Status: Season 2 ki recording is week live hone ja rahi hai!")
"---"

st.header("Interactive Episode Builder")
st.subheader("Create New Episode Plan")
with st.form("Episode"):
    st.caption("Episode Details Form")
    st.divider()
    b = st.text_input("Episode Title","AI Tools for Solo Creators")
    c = st.text_area("Episode Show Notes","Is episode mein hum Python aur Streamlit se fast prototypes banane ke tareeqe discuss karenge.")
    d = st.date_input("Publish Date","today")
    e = st.selectbox("Primary Category",("Tech & AI","Product Design","Carrer & Learning","Indie Business"))
    f = st.multiselect("Episode Tags (Select multiple)",["Python","Streamlit","AI","Podcast"],default=["Python","Streamlit"])
    g = st.radio("Recording Format",["Audion Only","Video + Audio","Live Stream"],horizontal=True)
    h = st.number_input("Target Budget ($)",150)
    i = st.slider("Episode Duration: (mins)",1,120,40)
    j = st.checkbox("Enable AI Auto-Captions & Transcript")
    k = st.file_uploader("Upload Cover Art or Raw Audio",accept_multiple_files=True,type="audio")
    l = st.form_submit_button(label="Generate Episode Plan")
if l:
    st.write(f'Plan Ready: {b} ({g} • {i} • Sheduled: {d})')
    st.caption("Generated Episode JSON Payload")
    container3 = st.container(border=True)
    container3.json({
    "title":b,
    "category":e,
    "tags":f,
    "format":g,
    "duration_min":i,
    "budget_usd":h,
    "publish_date":d,
    "auto_caption":j
})
"---"

st.header("Quick Actions & Media Preview")
st.subheader("1. Quick Studio Action")
click = st.button("Publish Draft to Feed",type="secondary")
if click:
    st.success("✅ Draft published to CreatorHub feed!")
st.subheader("2. Featured Episode Cover")
st.image("https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?w=1200&utm_source=chatgpt.com",width=400,caption="Episode #25 Cover — AI Tools for Solo Creators")
st.subheader("3. Audio Teaser")
st.audio("https://remotion.media/audio.mp3?utm_source=chatgpt.com",format="audio/mp3",loop=True)
st.caption("Intro Clip (45 sec • Stereo MP3)")
st.subheader("4. Video Trailer")
st.video("https://remotion.media/video.mp4?utm_source=chatgpt.com",format="video/mp4",autoplay=False)
st.caption("Season 2 Official Trailer (1080p)",text_alignment="center")
"---"

st.header("Analytics & Distribution")
st.subheader("Recent Episodes Performance")
st.write("Pichle 4 episodes ki duration aur views ka interactive record:")
st.caption("Interactive DataFrame (4 rows × 4 cols)")
data = {
    "Episode":["Ep 21: Python Basics","Ep 22: Streamlit UI","Ep 23: AI Agents","Ep 24: Data Apps"],
    "Format":["Audio Only","Video + Audio","Live Stream","Video + Audio"],
    "Duration":[35,48,60,42],
    "Views":["6,200","9,450","11,300","8,810"]
}
df = pd.DataFrame(data)
st.dataframe(df)
st.subheader("Distribution Channels")
data1 = {
    "Platform":["YouTube","Spotify","Apple Podcasts"],
    "Format Support":["Video + Audio","Audio + Video","Audio Only"],
    "Monetization":["AdSense + Memberships","Creator Subscriptions","Paid Channels"]
}
st.table(data1)
st.caption("✨ Is interactive output ko dekh kar ab apna Streamlit code khud likhein!")