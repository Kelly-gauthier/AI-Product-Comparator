import streamlit as st
from logic import compare_products   # Importing the logic (model)

# Page Configuration
st.set_page_config(page_title="Product Comparison AI", page_icon="9")

st.title(" AI Product Comparator")
st.markdown("Compare two products to see which one offers more features.")

# UI Layout with two columns
col1, col2 = st.columns(2)

with col1:
    st.header("Product A")
    name1 = st.text_input("Brand/Model A", value= "Phone X")
    feat1 = st.text_area("List features (comma separated", placeholder="OLED, 5G, 128GB", key="p1")

with col2:
    st.header("Product B")
    name2 = st.text_input("Brand/Model B", value= "Phone Y")
    feat2 = st.text_area("List features (comma separated", placeholder="LCD, 4G, 256GB", key="p2")

st.divider()

# Triggering the analysis
if st.button("Run Comparison", use_container_width=True):
    if feat1 and feat2:
      # Calling the Model
      results = compare_products(feat1, feat2)

      st.subheader("Comparison Results")

      # Display Metrics
      c1, c2 = st.columns(2)
      c1.metric(label=f"{name1} features", value= results["p1_count"])
      c2.metric(label=f"{name2} features", value= results["p2_count"])

    # Displaying IA advice
    st.info(f"**IA Insight:** {results['advice']} ")
else:
    st.warning("Please provide features for both products to compare.")

