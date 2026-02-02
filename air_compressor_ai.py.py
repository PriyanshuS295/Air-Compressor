import tkinter as tk
from tkinter import ttk
import time

class AirCompressorAgent:
    def __init__(self):
        self.current_pressure = 0
        self.target_pressure = 40
        self.running = False

    def perceive(self):
        return self.current_pressure

    def act(self):
        if self.current_pressure < self.target_pressure:
            return "FILL"
        else:
            return "STOP"

    def update_pressure(self):
        if self.act() == "FILL":
            self.current_pressure += 2


class CompressorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Air Filling Compressor - Simple Reflex Agent")
        self.root.geometry("400x350")

        self.agent = AirCompressorAgent()

        tk.Label(root, text="Air Filling Compressor", font=("Arial", 16, "bold")).pack(pady=10)

        self.pressure_label = tk.Label(root, text="Pressure: 0 PSI", font=("Arial", 12))
        self.pressure_label.pack(pady=5)

        self.status_label = tk.Label(root, text="Status: OFF", font=("Arial", 12), fg="red")
        self.status_label.pack(pady=5)

        self.progress = ttk.Progressbar(root, length=300, maximum=50)
        self.progress.pack(pady=15)

        self.start_btn = tk.Button(root, text="Start Compressor", command=self.start, bg="green", fg="white")
        self.start_btn.pack(pady=5)

        self.stop_btn = tk.Button(root, text="Stop Compressor", command=self.stop, bg="red", fg="white")
        self.stop_btn.pack(pady=5)

        self.reset_btn = tk.Button(root, text="Reset", command=self.reset)
        self.reset_btn.pack(pady=5)

    def start(self):
        self.agent.running = True
        self.run_agent()

    def stop(self):
        self.agent.running = False
        self.status_label.config(text="Status: OFF", fg="red")

    def reset(self):
        self.agent.running = False
        self.agent.current_pressure = 0
        self.update_ui()
        self.status_label.config(text="Status: OFF", fg="red")

    def run_agent(self):
        if self.agent.running:
            action = self.agent.act()

            if action == "FILL":
                self.status_label.config(text="Status: FILLING AIR", fg="green")
                self.agent.update_pressure()
            else:
                self.status_label.config(text="Status: PRESSURE FULL", fg="blue")
                self.agent.running = False

            self.update_ui()
            self.root.after(200, self.run_agent)

    def update_ui(self):
        self.pressure_label.config(
            text=f"Pressure: {self.agent.current_pressure} PSI"
        )
        self.progress["value"] = self.agent.current_pressure


if __name__ == "__main__":
    root = tk.Tk()
    app = CompressorGUI(root)
    root.mainloop()
