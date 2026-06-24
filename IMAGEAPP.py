import tkinter as tk
import os
import time
from PIL import Image, ImageTk

# Main Window
root= tk.Tk()
root.title("Photo slideshow Album")
root.geometry("750x500")

# List of image Paths
folder = os.path.dirname(__file__)
image_paths=[
    os.path.join(folder, "img0.jpeg"),
    os.path.join(folder, "img1.JPG"),
    os.path.join(folder, "img2.JPG"),
    os.path.join(folder, "img3.jpeg"),
    os.path.join(folder, "img4.jpg"),
    os.path.join(folder, "img5.jpeg"),
]

image_size= (500, 500)
images= []
for path in image_paths:
    img= Image.open(path)
    img= img.resize(image_size)
    images.append(img)  # Adding each image in the list

# Convert PIL images into Tkinter compatible Image
final_images= []
for img in images:
    photo= ImageTk.PhotoImage(img)
    final_images.append(photo)

# Label  widget  to keep photo
image_label= tk.Label(root)
image_label.pack(pady=30)

# Slideshow function
def start_slideshow():
    for photo in final_images:
        image_label.config(image=photo)
        image_label.image= photo
        root.update()
        time.sleep(0.1)

# Button
play_button= tk.Button(
    root,
    text= "Play the Slideshow",
    font= ("Ariel", 17),
    command=start_slideshow
)    

play_button.pack(pady=40)

root.mainloop()