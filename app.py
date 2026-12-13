
import streamlit as st
import torch
import torch.nn as nn
import torch.nn.functional as F
import numpy as np
import matplotlib.pyplot as plt

from PIL import Image
from torchvision import models, transforms

st.set_page_config(
    page_title="DefectVision",
    page_icon="🔍",
    layout="wide"
)

CLASS_NAMES = [
    "crazing",
    "inclusion",
    "patches",
    "pitted_surface",
    "rolled-in_scale",
    "scratches"
]

DEVICE = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

@st.cache_resource
def load_model():
    model = models.resnet50(weights=None)
    model.fc = nn.Linear(model.fc.in_features, 6)

    checkpoint = torch.load(
        "resnet50_best.pth",
        map_location=DEVICE,
        weights_only=False
    )

    model.load_state_dict(checkpoint["model_state_dict"])
    model.to(DEVICE)
    model.eval()

    return model

model = load_model()

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        [0.485, 0.456, 0.406],
        [0.229, 0.224, 0.225]
    )
])

st.title("🔍 DefectVision")
st.subheader("AI-Powered Industrial Surface Defect Classification")

st.write(
    "Upload a steel surface image to identify potential "
    "surface defects using a fine-tuned ResNet50 model."
)

st.info(
    "Research prototype trained on the NEU-DET dataset. "
    "Predictions should be reviewed by a qualified inspector."
)

uploaded_file = st.file_uploader(
    "Upload a steel surface image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")
    input_tensor = transform(image).unsqueeze(0).to(DEVICE)

    col1, col2 = st.columns(2)

    with col1:
        st.image(
            image,
            caption="Uploaded surface image",
            use_container_width=True
        )

    activations = {}
    gradients = {}

    target_layer = model.layer4[-1]

    def forward_hook(module, inputs, output):
        activations["value"] = output

    def backward_hook(module, grad_input, grad_output):
        gradients["value"] = grad_output[0]

    forward_handle = target_layer.register_forward_hook(
        forward_hook
    )
    backward_handle = target_layer.register_full_backward_hook(
        backward_hook
    )

    model.zero_grad(set_to_none=True)

    with torch.enable_grad():
        input_tensor.requires_grad_(True)
        outputs = model(input_tensor)
        probabilities = torch.softmax(outputs, dim=1)

        predicted_idx = outputs.argmax(dim=1).item()
        outputs[0, predicted_idx].backward()

    probs = probabilities[0].detach().cpu().numpy()

    # Grad-CAM
    weights = gradients["value"].mean(
        dim=(2, 3), keepdim=True
    )

    cam = (
        weights * activations["value"]
    ).sum(dim=1, keepdim=True)

    cam = F.relu(cam)

    cam = F.interpolate(
        cam,
        size=(224, 224),
        mode="bilinear",
        align_corners=False
    )[0, 0].detach().cpu().numpy()

    if cam.max() > cam.min():
        cam = (cam - cam.min()) / (cam.max() - cam.min())
    else:
        cam = np.zeros_like(cam)

    forward_handle.remove()
    backward_handle.remove()

    with col2:
        st.success(
            f"Predicted defect: {CLASS_NAMES[predicted_idx]}"
        )
        st.metric(
            "Prediction confidence",
            f"{probs[predicted_idx] * 100:.2f}%"
        )

    st.divider()

    left, right = st.columns(2)

    with left:
        st.markdown("### Top 3 predictions")

        top_indices = np.argsort(probs)[::-1][:3]

        for idx in top_indices:
            st.write(
                f"**{CLASS_NAMES[idx]}** — "
                f"{probs[idx] * 100:.2f}%"
            )
            st.progress(float(probs[idx]))

    with right:
        st.markdown("### Grad-CAM explanation")

        fig, ax = plt.subplots(figsize=(6, 5))
        ax.imshow(cam, cmap="jet")
        ax.axis("off")
        st.pyplot(fig)
        plt.close(fig)

    st.caption(
        "Grad-CAM highlights image regions that influenced "
        "the selected model prediction. It is not a defect "
        "segmentation mask or proof of causality."
    )

st.divider()

st.caption(
    "DefectVision | Deep Learning Project | "
    "NEU-DET Surface Defect Classification"
)
