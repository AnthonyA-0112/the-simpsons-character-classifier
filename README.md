# The Simpsons Character Classifier
A full end-to-end machine learning project, combining Pytorch for model development and Tkinter for a clean, interactive desktop interface. The application classifies uploaded images into various chracters from **The Simpsons** in real time using a trained convolutional neural network.

## Technologies
- Python 3
- PyTorch
- Tkinter
- torchvision
- PIL (Pillow)

## Features
- End-to-end image classification pipeline and PyTorch CNN Architecture
- Simple Tkinter desktop interface for real‑time predictions
- Support for uploading any image from the user's device
- Instant model inference with displayed predicted character and model confidence
- Modular code structure separating UI, preprocessing, and model logic
- Exported model weights for fast loading and offline use

## Model Training
The model used in this application was trained in a Kaggle notebook on a dataset of 42 Simpsons characters. It completed training with an accuracy of 97.14% on the dataset images.

[Kaggle Training Notebook](https://www.kaggle.com/code/anthonyalexis0112/the-simpsons-character-classifier)

## Project Motivation
I took on this project as I wanted to start learning about PyTorch and Machine Learning workflows and concepts. My original plan was to follow a simple image classification tutorial that detected playing cards. However, I decided to extend the idea to work on my own Simpsons dataset. I then further extended the project by packaging it into a useable Tkinter application, allowing me to truly understand how artificial intelligence can be developed, trained, and implemented.

## Things I Learned/Practiced
- Designing and training a neural network with PyTorch
- Creating and structuring image datasets
- Using Kaggle Notebooks for reproducible training and experimenting
- Integrating a trained model into a desktop application
- Building a modular backend to separate UI logic from model inference
- Handling image loading, resizing, and preprocessing with PIL and torchvision

## What Can Be Improved/Implemented?
- The app could be packaged into a standalone executable for easier access
- A better UI could be implemented (e.g. Drag/Drop images, Animations, Modernised Interface)
- The model, and dataset it trained on, could be improved for better accuracy, as the model is still prone to mistakes 

## Installation
1. Clone the repository
``` 
git clone https://github.com/AnthonyA-0112/the-simpsons-character-classifier.git
```
2. Install dependencies
``` 
pip install -r requirements.txt
```
3. Run the application
``` 
python GUI.py
```

## Screenshots
A look at the interface and the workflow:

![Screenshot 1](assets/Screenshot1.png)  
*Initial interface when launching the application.*

![Screenshot 2](assets/Screenshot2.png)  
*Response shown when pressing “Predict” with no image uploaded.*

![Screenshot 3](assets/Screenshot3.png)  
*Interface after successfully uploading an image.*

![Screenshot 4](assets/Screenshot4.png)  
*Prediction result for a clear Simpsons character image.*

![Screenshot 5](assets/Screenshot5.png)  
*Prediction result for a less‑clear or lower‑quality character image.*

![Screenshot 6](assets/Screenshot6.png)  
*Example of a misclassification (early Smithers photo predicted as Apu due to skin tone).*

![Screenshot 7](assets/Screenshot7.png)  
*How the model responds to images outside the dataset (unknown characters).*

## License
This project is licensed under the [MIT LICENSE](LICENSE). See the LICENSE file for details.

## Credits
Created by Anthony Alexis.