import os
import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing.image import load_img, img_to_array

# Define constants
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'models', 'animal_classifier.h5')
IMG_SIZE = (128, 128)

# The 10 classes in alphabetical order based on the Kaggle dataset's Italian folder names:
# cane (Dog), cavallo (Horse), elefante (Elephant), farfalla (Butterfly), 
# gallina (Chicken), gatto (Cat), mucca (Cow), pecora (Sheep), ragno (Spider), scoiattolo (Squirrel)
CLASSES = ['Dog', 'Horse', 'Elephant', 'Butterfly', 'Chicken', 'Cat', 'Cow', 'Sheep', 'Spider', 'Squirrel']

# Load model lazily
model = None

def get_model():
    global model
    if model is None:
        if os.path.exists(MODEL_PATH):
            model = tf.keras.models.load_model(MODEL_PATH)
        else:
            raise FileNotFoundError(f"Model not found at {MODEL_PATH}. Please train the model first.")
    return model

def predict_image(image_path):
    """
    Predicts the animal in the given image.
    Returns a list of dictionaries with top 3 predictions and probabilities.
    """
    model = get_model()
    
    # Load and preprocess image
    img = load_img(image_path, target_size=IMG_SIZE)
    img_array = img_to_array(img)
    # The MobileNetV2 expects values between -1 and 1 or 0 and 255 depending on preprocessing.
    # Since we are training it, we will use standard Rescaling(1./255) in train.py, so we divide by 255 here.
    img_array = img_array / 255.0
    img_array = np.expand_dims(img_array, axis=0) # Create a batch
    
    # Predict
    predictions = model.predict(img_array)[0]
    
    # Get top 3 indices
    top_3_indices = np.argsort(predictions)[::-1][:3]
    
    results = []
    for i in top_3_indices:
        results.append({
            'class': CLASSES[i],
            'probability': float(predictions[i]) * 100
        })
        
    return results

if __name__ == "__main__":
    # Test block
    print("Testing model load...")
    try:
        get_model()
        print("Model loaded successfully.")
    except Exception as e:
        print(e)
