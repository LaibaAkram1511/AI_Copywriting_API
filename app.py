import streamlit as st
from copy_generator import generate_copy

st.set_page_config(
    page_title="AI Advertising Copy Generator",
    page_icon="✍️",
    layout="wide"
)

st.title("✍️ AI Advertising Copy Generator")
st.write("Generate creative advertising copy using Groq Llama 3.1")

brief = st.text_area(
    "Enter Product Brief",
    placeholder="Example:\nNew luxury perfume for men, brand name: Noir, target: 30-45 year old professionals",
    height=150
)

if st.button("🚀 Generate Copy"):
    if not brief.strip():
        st.warning("Please enter a product brief.")
    else:
        with st.spinner("Generating advertising copy..."):
            result = generate_copy(brief)

        if "error" in result:
            st.error(result["error"])
        else:
            st.success("Copy generated successfully!")

            for key, value in result.items():
                st.subheader(key.replace("_", " ").title())

                st.markdown(f"**Headline:** {value['headline']}")
                st.markdown(f"**Tagline:** {value['tagline']}")
                st.markdown(f"**Body:**")
                st.write(value["body"])
                st.markdown(f"**CTA:** {value['cta']}")

                st.divider()