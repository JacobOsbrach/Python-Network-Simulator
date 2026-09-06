import tkinter as tk
import time
import urllib.request
import os


class NetworkGUI: # Creates the simulation window
    def __init__(self, number_of_lines):
        self.root = tk.Tk()
        self.root.title("Network Simulation")
        self.root.geometry("1100x750")

        self.labels = []
        self.agent_status = {
            1: "Idle",
            2: "Idle",
            3: "Idle"
        }

        imageFile = "computer.png"

        if not os.path.exists(imageFile):
            urllib.request.urlretrieve(
                "https://cdn-icons-png.flaticon.com/512/4703/4703650.png",
                imageFile
            )

        self.computer_image = tk.PhotoImage(
            file=imageFile
        )

        self.computer_image = self.computer_image.subsample(
            8,
            8
        )

        title = tk.Label(
            self.root,
            text="Network Simulation",
            font=("Arial", 25)
        )
        title.pack(pady=10)

        # Canvas used to draw the network topology
        self.canvas = tk.Canvas(
            self.root,
            width=1050,
            height=350
        )
        self.canvas.pack(pady=5)

        # Agent 1
        self.canvas.create_rectangle(
            50,
            70,
            250,
            270,
            width=2,
            tags="agent1Box"
        )

        self.canvas.create_image(
            150,
            115,
            image=self.computer_image
        )

        self.canvas.create_text(
            150,
            200,
            text="Agent 1\n10.10.10.1\nIdle",
            font=("Arial", 14),
            justify="center",
            tags="agent1"
        )

        # Agent 2
        self.canvas.create_rectangle(
            425,
            70,
            625,
            270,
            width=2,
            tags="agent2Box"
        )

        self.canvas.create_image(
            525,
            115,
            image=self.computer_image
        )

        self.canvas.create_text(
            525,
            205,
            text="Agent 2\n10.10.10.2\nRouter\nIdle",
            font=("Arial", 14),
            justify="center",
            tags="agent2"
        )

        # Agent 3
        self.canvas.create_rectangle(
            800,
            70,
            1000,
            270,
            width=2,
            tags="agent3Box"
        )

        self.canvas.create_image(
            900,
            115,
            image=self.computer_image
        )

        self.canvas.create_text(
            900,
            200,
            text="Agent 3\n10.10.10.3\nIdle",
            font=("Arial", 14),
            justify="center",
            tags="agent3"
        )

        # Line 1
        self.line1 = self.canvas.create_line(
            250,
            170,
            425,
            170,
            width=5,
            fill="gray"
        )

        self.canvas.create_text(
            337,
            135,
            text="Line 1",
            font=("Arial", 14)
        )

        self.line1_status = self.canvas.create_text(
            337,
            210,
            text="Idle",
            font=("Arial", 11),
            width=160
        )

        # Line 2
        self.line2 = self.canvas.create_line(
            625,
            170,
            800,
            170,
            width=5,
            fill="gray"
        )

        self.canvas.create_text(
            712,
            135,
            text="Line 2",
            font=("Arial", 14)
        )

        self.line2_status = self.canvas.create_text(
            712,
            210,
            text="Idle",
            font=("Arial", 11),
            width=160
        )

        # Packet indicators
        self.packet1 = self.canvas.create_oval(
            245,
            162,
            261,
            178,
            fill="green",
            state="hidden"
        )

        self.packet2 = self.canvas.create_oval(
            620,
            162,
            636,
            178,
            fill="green",
            state="hidden"
        )

        log_title = tk.Label(
            self.root,
            text="Activity Log",
            font=("Arial", 15)
        )
        log_title.pack(pady=5)

        log_frame = tk.Frame(self.root)
        log_frame.pack(
            padx=10,
            pady=5,
            fill="both",
            expand=True
        )

        scrollbar = tk.Scrollbar(log_frame)
        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.log = tk.Text(
            log_frame,
            height=15,
            width=120,
            yscrollcommand=scrollbar.set
        )

        self.log.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.config(
            command=self.log.yview
        )

        self.log.insert(
            tk.END,
            "Network simulation started\n"
        )
        self.root.update()


    def update_line(self, line, message):

        # Only Lines 1 and 2 are part of the visible topology since the rest are inactive
        if line == 1:

            if message == "Idle" or message == "Waiting for next packet":
                self.canvas.itemconfig(
                    self.line1,
                    fill="gray"
                )
                self.canvas.itemconfig(
                    self.line1_status,
                    text="Idle"
                )
                self.canvas.itemconfig(
                    self.packet1,
                    state="hidden"
                )

            else:
                self.canvas.itemconfig(
                    self.line1,
                    fill="green"
                )
                self.canvas.itemconfig(
                    self.line1_status,
                    text=message
                )
                self.canvas.itemconfig(
                    self.packet1,
                    state="normal"
                )
                self.animate_packet(
                    self.packet1,
                    250,
                    425
                )

        elif line == 2:

            if message == "Idle" or message == "Waiting for next packet":
                self.canvas.itemconfig(
                    self.line2,
                    fill="gray"
                )
                self.canvas.itemconfig(
                    self.line2_status,
                    text="Idle"
                )
                self.canvas.itemconfig(
                    self.packet2,
                    state="hidden"
                )

            else:
                self.canvas.itemconfig(
                    self.line2,
                    fill="green"
                )
                self.canvas.itemconfig(
                    self.line2_status,
                    text=message
                )
                self.canvas.itemconfig(
                    self.packet2,
                    state="normal"
                )
                self.animate_packet(
                    self.packet2,
                    625,
                    800
                )

        if "testNetworkAgent1.Agent" in message:
            self.update_agent(
                1,
                "Processing"
            )

        if "testNetworkAgent2.Agent" in message:
            self.update_agent(
                2,
                "Processing"
            )

        if "testNetworkAgent3.Agent" in message:
            self.update_agent(
                3,
                "Processing"
            )

        self.log.insert(
            tk.END,
            f"Line {line}: {message}\n"
        )

        self.log.see(tk.END)

        self.root.update_idletasks()
        self.root.update()

        time.sleep(0.5)


    def update_agent(self, agent, status):

        self.agent_status[agent] = status

        if agent == 1:
            self.canvas.itemconfig(
                "agent1",
                text=f"Agent 1\n10.10.10.1\n{status}"
            )

        elif agent == 2:
            self.canvas.itemconfig(
                "agent2",
                text=f"Agent 2\n10.10.10.2\nRouter\n{status}"
            )

        elif agent == 3:
            self.canvas.itemconfig(
                "agent3",
                text=f"Agent 3\n10.10.10.3\n{status}"
            )

        self.root.update_idletasks()
        self.root.update()


    def animate_packet(self, packet, start, end):

        self.canvas.coords(
            packet,
            start - 8,
            162,
            start + 8,
            178
        )

        distance = end - start

        steps = 15

        for i in range(steps):

            self.canvas.move(
                packet,
                distance / steps,
                0
            )

            self.root.update_idletasks()
            self.root.update()

            time.sleep(0.08)


    def log_message(self, message):

        self.log.insert(
            tk.END,
            message + "\n"
        )

        self.log.see(tk.END)

        self.root.update_idletasks()
        self.root.update()


    def keep_alive(self):

        self.log.insert(
            tk.END,
            "Simulation complete\n"
        )

        self.log.see(tk.END)

        self.root.update_idletasks()
        self.root.update()

        self.root.mainloop()