from PIL import ImageFont
import streamlit as st
import requests
from PIL import Image, ImageDraw
import base64
import io

# ---------------------------------------------------
# Page Config
# ---------------------------------------------------

st.set_page_config(page_title="PCB Vision AI", layout="wide")

st.title("🔍 PCB Defect Inspection System")
st.write("Upload Template and Test image to detect PCB defects.")

# ---------------------------------------------------
# Upload Section
# ---------------------------------------------------

col1, col2 = st.columns(2)

template_file = col1.file_uploader("Upload Template Image", type=["jpg", "png", "jpeg"])
test_file = col2.file_uploader("Upload Test Image", type=["jpg", "png", "jpeg"])

# ---------------------------------------------------
# Run Inspection
# ---------------------------------------------------

if st.button("🚀 Run Inspection"):

    if template_file and test_file:

        with st.spinner("Analyzing PCB..."):

            files = {
                "template": template_file.getvalue(),
                "test": test_file.getvalue()
            }

            try:
                response = requests.post(
                    "http://127.0.0.1:8000/inspect",
                    files=files
                )

                if response.status_code == 200:

                    data = response.json()

                    if data["status"] == "success":

                        detections = data["detections"]

                        # --------------------------------------
                        # Decode aligned (rotated) image
                        # --------------------------------------

                        image_data = base64.b64decode(data["aligned_image"])
                        image = Image.open(io.BytesIO(image_data)).convert("RGB")

                        draw = ImageDraw.Draw(image)

                        # --------------------------------------
                        # Draw detections
                        # --------------------------------------

                        try:
                            font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 45)                        
                        except:
                            font = ImageFont.load_default()

                        for det in detections:
                            x, y, w, h = det["box"]
                            label = det["label"]
                            confidence = det["confidence"]

                            # Red bounding box
                            draw.rectangle(
                                [x, y, x + w, y + h],
                                outline="red",
                                width=5
                            )

                            # Bigger class name
                            draw.text(
                                (x, y - 50 if y - 50 > 10 else y + 10),
                                f"{label.upper()} ({confidence:.2f})",
                                fill="red",
                                font=font
                            )

                        # --------------------------------------
                        # Show Total Defects
                        # --------------------------------------

                        st.subheader(f"Total Defects Detected: {len(detections)}")

                        st.image(
                            image,
                            caption="Inspection Result",
                            use_container_width=True
                        )

                    else:
                        st.error(data["message"])

                else:
                    st.error("Backend connection failed.")

            except Exception as e:
                st.error(f"Connection Error: {e}")

    else:
        st.warning("Please upload both Template and Test images.")