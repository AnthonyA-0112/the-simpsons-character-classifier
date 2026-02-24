import tkinter
from tkinter import filedialog
from PIL import Image, ImageTk
import backend.backend as backend

model = backend.load_model()
class_names = backend.load_class_names()

root = tkinter.Tk()
root.title("The Simpsons Character Classifier")
root.geometry("500x650")
root.resizable(False, False)
root.configure(bg="#4ecefc")
root.iconbitmap("assets/icon.ico")

title_img = Image.open("assets/title.png")
title_img = title_img.resize((450, 100))
title_tk = ImageTk.PhotoImage(title_img)

title_label = tkinter.Label(root, image=title_tk, bg="#4ecefc")
title_label.image = title_tk
title_label.pack(pady=10)

image_frame = tkinter.Frame(root, width=300, height=300, borderwidth=2, relief="solid")
image_frame.pack(pady=10)

image_frame.pack_propagate(False)  # prevents shrinking

image_label = tkinter.Label(image_frame, bg="#f0f0f0")
image_label.pack(fill="both", expand=True)

result_label = tkinter.Label(root, text="Prediction: ", font=("Arial", 16), bg="#4ecefc")
result_label.pack(pady=5)

confidence_label = tkinter.Label(root, text="Confidence: ", font=("Arial", 16), bg="#4ecefc")
confidence_label.pack(pady=5)

selected_image_path = None

def upload_image():
    global selected_image_path

    file_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp")]
    )

    if not file_path:
        return

    selected_image_path = file_path

    # Upload and display image
    img = Image.open(file_path)
    img = img.resize((300, 300))
    img_tk = ImageTk.PhotoImage(img)

    image_label.config(image=img_tk)
    image_label.image = img_tk  # keep reference

    # Reset labels
    result_label.config(text="Prediction: ")
    confidence_label.config(text="Confidence: ")

def run_prediction():
    if not selected_image_path:
        result_label.config(text="Prediction: No image selected")
        return

    name, confidence = backend.predict(model, selected_image_path, class_names)

    result_label.config(text=f"Prediction: {name}")
    confidence_label.config(text=f"Confidence: {confidence:.2f}")

upload_button = tkinter.Button(root, text="Upload Photo", command=upload_image, font=("Arial", 14))
upload_button.pack(pady=10)

predict_button = tkinter.Button(root, text="Predict", command=run_prediction, font=("Arial", 14))
predict_button.pack(pady=10)

root.mainloop()