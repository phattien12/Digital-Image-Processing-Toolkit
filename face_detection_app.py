import cv2
import tkinter as tk
from tkinter import ttk
from tkinter import filedialog
from PIL import Image, ImageTk
from mtcnn.mtcnn import MTCNN

class FaceDetectionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Detection App")

        self.video_source = None  # No default video source
        self.cap = None

        # Dropdown menu for selecting the detection model
        self.model_var = tk.StringVar()
        self.model_var.set("Haar Cascade")
        self.model_menu = ttk.Combobox(root, textvariable=self.model_var, values=["Haar Cascade", "MTCNN"])
        self.model_menu.pack(pady=10)

        # Radio buttons for choosing camera or image
        self.source_var = tk.StringVar()
        self.source_var.set("Image")
        self.image_radio = tk.Radiobutton(root, text="Image", variable=self.source_var, value="Image", command=self.switch_source)
        self.image_radio.pack()

        self.canvas = tk.Canvas(root)
        self.canvas.pack()

        self.btn_exit = tk.Button(root, text="Exit", command=self.exit_app)
        self.btn_exit.pack(pady=10)

        self.detect_faces()

    def switch_source(self):
        if self.source_var.get() == "Image":
            file_path = filedialog.askopenfilename(title="Select an image file", filetypes=[("Image files", "*.jpg;*.png;*.jpeg")])
            if file_path:
                self.video_source = file_path
                self.load_image()
                self.detect_faces()

    def load_image(self):
        if self.video_source:
            img = cv2.imread(self.video_source)
            img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(img)
            img = ImageTk.PhotoImage(image=img)

            self.canvas.config(width=img.width(), height=img.height())
            self.canvas.create_image(0, 0, anchor=tk.NW, image=img)
            self.root.img = img

    def detect_faces(self):
        if self.video_source and isinstance(self.video_source, str):  # Check if source is an image file
            img = cv2.imread(self.video_source)
            img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            self.detect_faces_on_image(img)

    def detect_faces_on_image(self, img):
        if self.model_var.get() == "Haar Cascade":
            gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
            face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
            faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
        elif self.model_var.get() == "MTCNN":
            detector = MTCNN()
            faces = detector.detect_faces(img)
            faces = [face['box'] for face in faces]
        else:
            faces = []

        for (x, y, w, h) in faces:
            cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)

        img = ImageTk.PhotoImage(image=Image.fromarray(img))
        self.canvas.config(width=img.width(), height=img.height())
        self.canvas.create_image(0, 0, anchor=tk.NW, image=img)
        self.root.img = img

    def exit_app(self):
        self.root.destroy()

def main():
    root = tk.Tk()
    app = FaceDetectionApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
