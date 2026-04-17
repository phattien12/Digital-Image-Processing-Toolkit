<h1 align="center" style="color:#2c3e50;">🧠 Digital Image Processing Toolkit</h1>

<p align="center" style="font-size:16px;">
A Python-based application that demonstrates <b>Face Detection</b> and <b>Barcode Detection</b> 
using OpenCV and modern computer vision techniques.
</p>

<hr/>

<h2 style="color:#34495e;">🚀 Overview</h2>
<p>
This project includes two main functionalities:
</p>

<ul>
  <li>👤 Face Detection using <b>Haar Cascade</b> and <b>MTCNN</b></li>
  <li>📦 Barcode Detection using <b>pyzbar</b></li>
</ul>

<p>
The application provides a simple graphical interface for detecting faces in images and 
a script-based tool for extracting barcode information.
</p>

<hr/>

<h2 style="color:#34495e;">✨ Features</h2>

<ul>
  <li>🔍 Detect faces using two different models</li>
  <li>🧠 Switch between Haar Cascade and MTCNN dynamically</li>
  <li>🖼️ Load and process image files easily</li>
  <li>📦 Detect and decode barcode data from images</li>
  <li>🟢 Draw bounding boxes around detected objects</li>
  <li>🖥️ Simple GUI using Tkinter</li>
</ul>

<hr/>

<h2 style="color:#34495e;">👤 Face Detection Application</h2>

<h3 style="color:#2c3e50;">📌 Description</h3>
<p>
This application allows users to load an image and detect human faces using either 
Haar Cascade or MTCNN model.
</p>

<h3 style="color:#2c3e50;">⚙️ Detection Models</h3>
<ul>
  <li><b>Haar Cascade:</b> Fast and lightweight, suitable for basic detection</li>
  <li><b>MTCNN:</b> More accurate deep learning-based face detector</li>
</ul>

<h3 style="color:#2c3e50;">🖥️ Usage</h3>

<pre style="background:#ecf0f1;padding:10px;border-radius:8px;">
python face_detection_app.py
</pre>

<ul>
  <li>Select detection model from dropdown</li>
  <li>Choose an image file</li>
  <li>Faces will be detected and highlighted automatically</li>
</ul>

<hr/>

<h2 style="color:#34495e;">📦 Barcode Detection</h2>

<h3 style="color:#2c3e50;">📌 Description</h3>
<p>
This script detects barcodes in an image and extracts the encoded data using pyzbar.
</p>

<h3 style="color:#2c3e50;">🖥️ Usage</h3>

<pre style="background:#ecf0f1;padding:10px;border-radius:8px;">
python barcode_detection.py
</pre>

<ul>
  <li>Specify image path in the script</li>
  <li>Detected barcode data will be printed in console</li>
  <li>Bounding box will be drawn around detected barcode</li>
</ul>

<hr/>

<h2 style="color:#34495e;">🧠 How It Works</h2>

<h3 style="color:#2c3e50;">Face Detection</h3>
<ol>
  <li>Load image using OpenCV</li>
  <li>Convert image to grayscale (Haar)</li>
  <li>Detect faces using selected model</li>
  <li>Draw bounding boxes around faces</li>
</ol>

<h3 style="color:#2c3e50;">Barcode Detection</h3>
<ol>
  <li>Convert image to grayscale</li>
  <li>Use pyzbar to decode barcode</li>
  <li>Extract and print barcode data</li>
  <li>Draw polygon around barcode</li>
</ol>

<hr/>

<h2 style="color:#34495e;">⚙️ Technologies Used</h2>

<ul>
  <li>🐍 Python</li>
  <li>📷 OpenCV</li>
  <li>🧮 NumPy</li>
  <li>🧠 MTCNN</li>
  <li>📦 pyzbar</li>
  <li>🪟 Tkinter (GUI)</li>
  <li>🖼️ PIL (Image Processing)</li>
</ul>

<hr/>

<h2 style="color:#34495e;">📦 Installation</h2>

<pre style="background:#ecf0f1;padding:10px;border-radius:8px;">
pip install opencv-python numpy pillow mtcnn pyzbar
</pre>

<hr/>

<h2 style="color:#34495e;">📌 Notes</h2>

<ul>
  <li>MTCNN may require additional dependencies (TensorFlow)</li>
  <li>Ensure barcode images are clear for better detection</li>
  <li>Haar Cascade is faster but less accurate than MTCNN</li>
</ul>

<hr/>

<h2 style="color:#34495e;">🛠️ Future Improvements</h2>

<ul>
  <li>📹 Add real-time face detection via webcam</li>
  <li>📦 Support multiple barcode formats</li>
  <li>📊 Save detection results to file</li>
  <li>🎯 Improve UI/UX</li>
</ul>

<hr/>

<p align="center" style="color:gray;">
Built with ❤️ using Python & Computer Vision
</p>