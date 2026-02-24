import torch
import torch.nn as nn
import timm
from PIL import Image
import torchvision.transforms as transforms
import json

# Transformations for the input image
transform = transforms.Compose([
    transforms.Resize((256, 256)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])

# Retrieve class names from the JSON file
def load_class_names(path="backend/class_names.json"):
    with open(path, "r") as f:
        return json.load(f)

# Define the model architecture
class SimpsonClassifier(nn.Module):
    def __init__(self, num_classes=42):
        super(SimpsonClassifier, self).__init__()
        self.base_model=timm.create_model('efficientnet_b0', pretrained=True)
        self.features = nn.Sequential(*list(self.base_model.children())[:-1])
        enet_out_size = 1280
        self.classifier = nn.Linear(enet_out_size, num_classes)

    def forward(self, x):
        x = self.features(x)
        output = self.classifier(x)
        return output

# Load the model with pre-trained weights in the front end    
def load_model(weight_path="backend/simpsons_classifier_weights.pth", num_classes=42):
    device = torch.device("cpu")
    model = SimpsonClassifier(num_classes=num_classes)
    model.load_state_dict(torch.load(weight_path, map_location=device))
    model.eval()
    return model

# Inference mode to predict the character from the input image
def predict(model, img_path, class_names, threshold=0.50):
    img = Image.open(img_path).convert("RGB")
    tensor = transform(img).unsqueeze(0)

    with torch.no_grad():
        output = model(tensor)
        probs = torch.softmax(output, dim=1)
        confidence, pred_idx = torch.max(probs, dim=1)

    confidence = confidence.item()
    pred_idx = pred_idx.item()

    if confidence < threshold:
        return "Unknown", confidence

    return class_names[pred_idx], confidence