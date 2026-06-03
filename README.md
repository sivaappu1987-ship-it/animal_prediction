# AnimalVision AI

A modern, dark-mode web application that uses Deep Learning (Transfer Learning with MobileNetV2) to classify images of 10 different animals.

## Dataset
This project uses the Kaggle Animals-10 dataset: [Link](https://www.kaggle.com/datasets/alessiocorrado99/animals10)

Classes:
- Butterfly
- Cat
- Chicken
- Cow
- Dog
- Elephant
- Horse
- Sheep
- Spider
- Squirrel

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Download Dataset
Download the dataset from Kaggle and place the class folders (butterfly, cat, etc.) directly into the `dataset/` directory. Your structure should look like this:
```
AnimalVisionAI/
├── dataset/
│   ├── butterfly/
│   ├── cat/
│   └── ...
```

### 3. Train the Model
Run the training script to train the MobileNetV2 model and generate accuracy/loss graphs:
```bash
python train.py
```
This will save `animal_classifier.h5` inside the `models/` directory.

### 4. Run the Web App
Start the Flask server:
```bash
python app.py
```
Open your browser and navigate to `http://localhost:5000`.

## Architecture
- **Backend:** Flask
- **Model:** TensorFlow/Keras (MobileNetV2 Transfer Learning)
- **Frontend:** HTML, CSS (Vanilla, Dark Mode), JS (Fetch API)

Enjoy the app!
