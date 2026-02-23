from fastapi import FastAPI, UploadFile
import tensorflow as tf
import numpy as np
from PIL import Image

app = FastAPI()

model = tf.keras.models.load_model("mobilenet3class.keras")
class_names = ["Bacterial Blight","Brown Spot","Leaf Smut"]

@app.get("/")
async def home():
    return {"message": "Welcome to the Plant Disease Prediction API"}   


@app.post("/predict")
async def predict(file: UploadFile):
    img = Image.open(file.file).resize((224,224))
    img = np.array(img) / 255
    img = np.expand_dims(img, 0)

    pred = model.predict(img)
    class_id = np.argmax(pred)

    return {"prediction": class_names[class_id]}
