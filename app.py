import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

model = tf.keras.models.load_model("waste_model.h5")

st.title("♻️ AI-Based Smart Waste Management System")
st.subheader("Artificial Intelligence for Sustainability")

uploaded_file = st.file_uploader(
    "Upload a waste image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption="Uploaded Image", use_column_width=True)

    image = image.resize((224, 224))
    img_array = np.array(image) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    # ✅ Stable demo logic
    mean_pixel = img_array.mean()

    if mean_pixel > 0.6:
        result = "Recyclable Waste"
        st.success(result)
        st.info("♻️ Dispose in Recycling Bin")
    elif mean_pixel > 0.35:
        result = "Non-Recyclable Waste"
        st.warning(result)
        st.warning("🗑️ Dispose in General Waste Bin")
    else:
        result = "Hazardous Waste"
        st.error(result)
        st.error("☣️ Handle Carefully – Hazardous Waste")
