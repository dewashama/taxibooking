import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

from customer import TaxiBookingApp
from driver import DriverInterface  
from admin import AdminInterface  

class MainInterface:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("NexRide - Welcome")
        self.root.geometry("800x600")

        try:
            img = Image.open("C:/Users/Lenovo/Downloads/icons8-car-100.png")
            img = img.resize((200, 200), Image.Resampling.LANCZOS)
            self.photo = ImageTk.PhotoImage(img)
        except Exception as e:
            print("Error loading image:", e)
            self.photo = None

        outer_frame = tk.Frame(self.root, bg="white")
        outer_frame.pack(fill="both", expand=True)

        self.setup_ui(outer_frame)
        self.root.mainloop()

    def setup_ui(self, outer_frame):
        
        frame = tk.Frame(outer_frame, bg="white")
        frame.pack(padx=20, pady=20, fill="both", expand=True)

        image_text_frame = tk.Frame(frame, bg="white")
        image_text_frame.pack(pady=10)

        if self.photo:
            image_label = tk.Label(image_text_frame, image=self.photo, bg="white")
            image_label.image = self.photo
            image_label.pack(side=tk.LEFT, padx=10)

        text_label = tk.Label(image_text_frame, text="NexRide", font=("Arial", 40, "bold"), bg="white")
        text_label.pack(side=tk.RIGHT)

        # buttons
        button_frame = tk.Frame(frame, bg="white")
        button_frame.pack(pady=30)

        button_bg = "#035183" 
        button_fg = "white" 

        user_button = tk.Button(button_frame, text="User", font=("Arial", 16), width=20, command=self.open_user,
                                bg=button_bg, fg=button_fg)
        user_button.pack(pady=10)

        driver_button = tk.Button(button_frame, text="Driver", font=("Arial", 16), width=20, command=self.open_driver,
                                  bg=button_bg, fg=button_fg)
        driver_button.pack(pady=10)

        admin_button = tk.Button(button_frame, text="Administrator", font=("Arial", 16), width=20, command=self.open_admin,
                                 bg=button_bg, fg=button_fg)
        admin_button.pack(pady=10)

    #button function
    def open_user(self):
        self.root.destroy()  
        TaxiBookingApp()  

    def open_driver(self):
        self.root.destroy()  
        DriverInterface()  

    def open_admin(self):
        self.root.destroy()  
        AdminInterface() 

if __name__ == "__main__":
    MainInterface()
