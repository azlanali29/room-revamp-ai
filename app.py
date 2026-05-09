
from flask import Flask, render_template, request
import numpy as np
import cv2
import os
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from prediction import get_suggestions   # 👈 suggestion function

app = Flask(__name__)

# load model
model = load_model("room_model.h5")
classes = ["bedroom", "classroom", "livingroom"]

# ensure static folder exists
UPLOAD_FOLDER = "static"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# 🔥 feature extraction function
def extract_features(path):
    img_cv = cv2.imread(path)
    img_cv = cv2.resize(img_cv, (200, 200))

    gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)

    brightness = np.mean(gray)

    edges = cv2.Canny(gray, 50, 150)
    edge_count = np.sum(edges) / 255
    edge_density = edge_count / (200 * 200)

    laplacian = cv2.Laplacian(gray, cv2.CV_64F)
    texture = np.var(laplacian)

    blur = laplacian.var()

    return brightness, edge_density, texture, blur


@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    path = None
    suggestions = []

    if request.method == "POST":
        file = request.files["image"]

        if file.filename == "":
            return "No file selected"

        # save image
        base_dir = os.path.dirname(os.path.abspath(__file__))
        upload_folder = os.path.join(base_dir, "static")

        if not os.path.exists(upload_folder):
            os.makedirs(upload_folder)

        full_path = os.path.join(upload_folder, file.filename)
        file.save(full_path)

        # path for HTML
        path = "static/" + file.filename

        # 🔥 image preprocessing
        img = image.load_img(full_path, target_size=(224, 224))
        img_array = image.img_to_array(img) / 255.0
        img_array = np.expand_dims(img_array, axis=0)

        # 🔥 prediction
        prediction = model.predict(img_array)
        result = classes[np.argmax(prediction)]
        
        # confidence=np.max(prediction)
        # print("confidence:",confidence)

        # 🔥 feature extraction
        brightness, edge_density, texture, blur = extract_features(full_path)

        # 🔥 suggestions
        suggestions = get_suggestions(result, brightness, edge_density, texture, blur)
        #print("suggestions",suggestions)

        # path for HTML
        path = "static/" + file.filename

    return render_template("index.html", result=result, img_path=path, suggestions=suggestions)


if __name__ == "__main__":
    app.run(debug=True)