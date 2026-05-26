import streamlit as st
from models import get_model_response
from evaluator import evaluate_response

st.set_page_config(page_title="AI Model Benchmarking Tool", layout="wide")

st.title("AI Model Benchmarking & Evaluation Framework")

prompt = st.text_area("Enter test prompt")

models = st.multiselect(
    "Select models to compare",
    ["GPT-4", "GPT-3.5", "Claude", "Custom Model"],
    default=["GPT-4", "GPT-3.5"]
)

if st.button("Run Benchmark"):
    if not prompt:
        st.warning("Please enter a prompt")
    else:
        results = {}

        for model in models:
            response = get_model_response(model, prompt)
            score = evaluate_response(prompt, response)

            results[model] = {
                "response": response,
                "score": score
            }

        st.subheader("Results")

        for model, data in results.items():
            st.markdown(f"### {model}")
            st.write("Response:", data["response"])
            st.metric("Score", data["score"])