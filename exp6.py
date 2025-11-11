import tkinter as tk
from tkinter import ttk
import threading
import time

class CounterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Tkinter Counter App")
        self.root.geometry("320x200")

        self.label = ttk.Label(root, text="Counter: 0", font=("Arial", 14))
        self.label.pack(pady=10)

        button_frame = ttk.Frame(root)
        button_frame.pack(pady=10)

        self.start_button = ttk.Button(button_frame, text="Start", command=self.start_counter)
        self.start_button.grid(row=0, column=0, padx=5)

        self.stop_button = ttk.Button(button_frame, text="Stop", command=self.stop_counter)
        self.stop_button.grid(row=0, column=1, padx=5)

        self.reset_button = ttk.Button(button_frame, text="Reset", command=self.reset_counter)
        self.reset_button.grid(row=0, column=2, padx=5)

        self.exit_button = ttk.Button(button_frame, text="Exit", command=self.exit_app)
        self.exit_button.grid(row=0, column=3, padx=5)

        self.running = False
        self.counter = 0

    def update_label(self):
        while self.running:
            time.sleep(1)
            self.counter += 1
            self.label.config(text=f"Counter: {self.counter}")

    def start_counter(self):
        if not self.running:
            self.running = True
            self.counter_thread = threading.Thread(target=self.update_label)
            self.counter_thread.start()

    def stop_counter(self):
        self.running = False

    def reset_counter(self):
        self.running = False
        self.counter = 0
        self.label.config(text="Counter: 0")

    def exit_app(self):
        self.running = False
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = CounterApp(root)
    root.mainloop()
