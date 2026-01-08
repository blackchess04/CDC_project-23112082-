import streamlit as st
import pickle

# Load models
with open("class_model.pkl", "rb") as f:
    class_model = pickle.load(f)

with open("score_model.pkl", "rb") as f:
    score_model = pickle.load(f)

st.set_page_config(page_title="AutoJudge", layout="centered")

st.title("🧠 AutoJudge – Problem Difficulty Predictor")

st.write("Paste the problem details below:")

title = st.text_area("Problem Title")
description = st.text_area("Problem Description")
input_desc = st.text_area("Input Description")
output_desc = st.text_area("Output Description")

if st.button("Predict Difficulty"):
    full_text = title + " " + description + " " + input_desc + " " + output_desc

    pred_class = class_model.predict([full_text])[0]
    pred_score = score_model.predict([full_text])[0]

    st.success(f"📊 Predicted Difficulty Class: **{pred_class}**")
    st.success(f"🔢 Predicted Difficulty Score: **{pred_score:.2f}**")
