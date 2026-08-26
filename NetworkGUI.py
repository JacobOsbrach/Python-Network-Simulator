import tkinter as tk

class NetworkGUI: # Creates the network simulation window
    def __init__(self, number_of_lines):
        self.root = tk.Tk()
        self.root.title("Network simulation")
        self.root.geometry("800x450")
        self.labels = []    # Keeps track of the labels

        title = tk.Label(
            self.root,
            text="Network simulation",
            font=("Arial", 25)
        )
        title.pack(pady=10)

        for i in  range(number_of_lines): # Creates a label for each network line
            label = tk.Label(
                self.root,
                text=f"Line {i}: waiting... ",
                font=("Arial", 15)
            )
            label.pack(pady=5)
            self.labels.append(label)

    def update_line(self, line, message):
        self.labels[line].config(
            text=f"Line {line}: {message}"
        )
        self.root.update()