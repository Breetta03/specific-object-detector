import streamlit as st
import requests
from PIL import Image

st.set_page_config(
    page_title="Specific Object Detector",
    layout="wide"
)

st.title("Specific Object Detector")

object_name = st.text_input(
    "Enter Object Name"
)

uploaded_file = st.file_uploader(
    "Upload Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:
    image = Image.open(uploaded_file)

if uploaded_file and object_name:

    if st.button("Detect Object"):

        uploaded_file.seek(0)

        files = {
            "image": (
                uploaded_file.name,
                uploaded_file.getvalue(),
                uploaded_file.type
            )
        }

        data = {
            "object_name": object_name
        }

        with st.spinner("Detecting object..."):

            response = requests.post(
                "http://127.0.0.1:8000/detect",
                files=files,
                data=data
            )

        if response.status_code == 200:

            result = response.json()

            # Duplicate image found
            if not result.get("success"):

                st.error(result["message"])

                if "similarity" in result:

                    st.write(
                        f"Similarity: {result['similarity']}%"
                    )

                if (
                    "uploaded_image" in result and
                    "existing_image" in result
                ):

                    col1, col2 = st.columns(2)

                    with col1:
                        st.subheader(
                            "Uploaded Image"
                        )

                        st.image(
                            result["uploaded_image"],
                            width=300
                        )

                    with col2:
                        st.subheader(
                            "Existing Image"
                        )

                        st.image(
                            result["existing_image"],
                            width=300
                        )

                st.stop()

            # Success message
            st.success(
                f"{result['object'].title()} detected successfully"
            )

            output_path = result["output_image"]

            detected_image = Image.open(
                output_path
            )

            col1, col2 = st.columns(2)

            with col1:

                st.subheader(
                    "Original Image"
                )

                st.image(
                    image,
                    width=450
                )

            with col2:

                st.subheader(
                    "Detected Image"
                )

                st.image(
                    detected_image,
                    width=450
                )

        else:

            try:

                error_data = response.json()

                st.error(
                    error_data.get(
                        "message",
                        "API Error"
                    )
                )

            except:

                st.error(
                    "API Error"
                )

                st.text(
                    response.text
                )