import tkinter as tk
import time
import urllib.request
import os


class NetworkGUI: # Creates the simulation window
    def __init__(self, number_of_lines):
        self.root = tk.Tk()
        self.root.title("Network Simulation")
        self.root.geometry("1200x850")

        self.labels = []
        self.agent_status = {
            1: "Idle",
            2: "Idle",
            3: "Idle",
            4: "Idle",
            5: "Idle",
            6: "Idle"
        }

        imageFile = "computer.png"
        """
        if not os.path.exists(imageFile):
            urllib.request.urlretrieve(
                "https://cdn-icons-png.flaticon.com/512/4703/4703650.png",
                imageFile
            )
        """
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
            font=("Arial", 15)
        )
        title.pack(pady=2)

        # draws the network topology
        self.canvas = tk.Canvas(
            self.root,
            width=1150,
            height=500
        )
        self.canvas.pack(pady=5)

        # Agent 1
        self.canvas.create_rectangle(
            50,
            140,
            230,
            320,
            width=2,
            tags="agent1Box"
        )

        self.canvas.create_image(
            140,
            185,
            image=self.computer_image
        )

        self.canvas.create_text(
            140,
            270,
            text="Agent 1\n10.10.10.1\nIdle",
            font=("Arial", 10),
            justify="center",
            width=165,
            tags="agent1"
        )

        # Agent 2
        self.canvas.create_rectangle(
            330,
            140,
            510,
            320,
            width=2,
            tags="agent2Box"
        )

        self.canvas.create_image(
            420,
            185,
            image=self.computer_image
        )

        self.canvas.create_text(
            420,
            270,
            text="Agent 2\n10.10.10.2\nRouter\nIdle",
            font=("Arial", 10),
            justify="center",
            width=165,
            tags="agent2"
        )

        # Agent 3
        self.canvas.create_rectangle(
            610,
            20,
            790,
            200,
            width=2,
            tags="agent3Box"
        )

        self.canvas.create_image(
            700,
            65,
            image=self.computer_image
        )

        self.canvas.create_text(
            700,
            150,
            text="Agent 3\n10.10.10.3\nIdle",
            font=("Arial", 10),
            justify="center",
            width=165,
            tags="agent3"
        )

        # Agent 4
        self.canvas.create_rectangle(
            610,
            260,
            790,
            440,
            width=2,
            tags="agent4Box"
        )

        self.canvas.create_image(
            700,
            305,
            image=self.computer_image
        )

        self.canvas.create_text(
            700,
            390,
            text="Agent 4\nIdle",
            font=("Arial", 10),
            justify="center",
            width=165,
            tags="agent4"
        )

        # new Agent 5
        self.canvas.create_rectangle(
            900,
            20,
            1080,
            200,
            width=2,
            tags="agent5Box"
        )
        self.canvas.create_image(
            990,
            65,
            image=self.computer_image
        )
        self.canvas.create_text(
            990, 150,
            text="Agent 5\n10.10.10.5\nIdle",
            font=("Arial", 10),
            justify="center", width=165, tags="agent5"
        )

        # Agent 6
        self.canvas.create_rectangle(
            900,
            260,
            1080,
            440,
            width=2,
            tags="agent6Box"
        )

        self.canvas.create_image(
            990,
            305,
            image=self.computer_image
        )

        self.canvas.create_text(
            990,
            390,
            text="Agent 6\nIdle",
            font=("Arial", 10),
            justify="center",
            width=165,
            tags="agent6"
        )

        # Line 1
        self.line1 = self.canvas.create_line(
            230,
            230,
            330,
            230,
            width=5,
            fill="gray"
        )

        self.canvas.create_text(
            280,
            200,
            text="Line 1",
            font=("Arial", 13)
        )

        self.line1_status = self.canvas.create_text(
            280,
            260,
            text="",
            font=("Arial", 10),
            width=120
        )

        # Line 2
        self.line2 = self.canvas.create_line(
            510,
            230,
            610,
            230,
            width=5,
            fill="gray"
        )

        self.canvas.create_line(
            610,
            230,
            610,
            110,
            width=5,
            fill="gray",
            tags="line2Branch1"
        )

        self.canvas.create_line(
            610,
            230,
            610,
            350,
            width=5,
            fill="gray",
            tags="line2Branch2"
        )

        self.canvas.create_line(
            610,
            110,
            610,
            110,
            width=5,
            fill="gray"
        )

        self.canvas.create_text(
            560,
            200,
            text="Line 2",
            font=("Arial", 13)
        )

        self.line2_status = self.canvas.create_text(
            560,
            260,
            text="",
            font=("Arial", 10),
            width=120
        )

        # Line 3
        self.line3 = self.canvas.create_line(
            420,
            140,
            420,
            8,
            990,
            8,
            990,
            20,
            width=5,
            fill="gray"
        )
        self.canvas.create_text(
            565, 30,
            text="Line 3",
            font=("Arial", 13),
            anchor="n"
        )
        self.line3_status = self.canvas.create_text(
            565,
            35,
            text="",
            font=("Arial", 10),
            width=120
        )

        # Line 4
        self.line4 = self.canvas.create_line(
            790,
            350,
            900,
            350,
            width=5,
            fill="gray"
        )

        # Line 4 shared
        self.canvas.create_line(
            845,
            350,
            845,
            110,
            900,
            110,
            width=5,
            fill="gray",
            tags="line4Branch5"
        )

        self.canvas.create_text(
            845,
            320,
            text="Line 4",
            font=("Arial", 13)
        )

        self.line4_status = self.canvas.create_text(
            845,
            380,
            text="",
            font=("Arial", 10),
            width=120
        )

        # Packet indicators
        self.packet1 = self.canvas.create_oval(
            225,
            222,
            241,
            238,
            fill="green",
            state="hidden"
        )

        self.packet2 = self.canvas.create_oval(
            505,
            222,
            521,
            238,
            fill="green",
            state="hidden"
        )

        self.packet3 = self.canvas.create_oval(
            412,
            132,
            428,
            148,
            fill="green",
            state="hidden"
        )

        self.packet4 = self.canvas.create_oval(
            785,
            342,
            801,
            358,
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
            height=12,
            width=130,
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

        if line == 1:

            if message == "Idle" or message == "Waiting for next packet":
                self.canvas.itemconfig(
                    self.line1,
                    fill="gray"
                )

                self.canvas.itemconfig(
                    self.line1_status,
                    text=""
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
                    230,
                    330,
                    230
                )

        elif line == 2:

            if message == "Idle" or message == "Waiting for next packet":
                self.canvas.itemconfig(
                    self.line2,
                    fill="gray"
                )

                self.canvas.itemconfig(
                    "line2Branch1",
                    fill="gray"
                )

                self.canvas.itemconfig(
                    "line2Branch2",
                    fill="gray"
                )

                self.canvas.itemconfig(
                    self.line2_status,
                    text=""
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
                    "line2Branch1",
                    fill="green"
                )

                self.canvas.itemconfig(
                    "line2Branch2",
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
                    510,
                    610,
                    230
                )

        elif line == 3:

            if message == "Idle" or message == "Waiting for next packet":
                self.canvas.itemconfig(
                    self.line3,
                    fill="gray"
                )

                self.canvas.itemconfig(
                    self.line3_status,
                    text=""
                )

                self.canvas.itemconfig(
                    self.packet3,
                    state="hidden"
                )

            else:
                self.canvas.itemconfig(
                    self.line3,
                    fill="green"
                )

                self.canvas.itemconfig(
                    self.line3_status,
                    text=message
                )

                self.canvas.itemconfig(
                    self.packet3,
                    state="normal"
                )

                self.animate_packet(
                    self.packet3,
                    420,
                    990,
                    8
                )

        elif line == 4:

            if message == "Idle" or message == "Waiting for next packet":
                self.canvas.itemconfig(
                    self.line4,
                    fill="gray"
                )
                self.canvas.itemconfig(
                    "line4Branch5",
                    fill="gray")

                self.canvas.itemconfig(
                    self.line4_status,
                    text="Idle"
                )

                self.canvas.itemconfig(
                    self.packet4,
                    state="hidden"
                )

            else:
                self.canvas.itemconfig(
                    self.line4,
                    fill="green"
                )
                self.canvas.itemconfig(
                    "line4Branch5",
                    fill="green")

                self.canvas.itemconfig(
                    self.line4_status,
                    text=message
                )

                self.canvas.itemconfig(
                    self.packet4,
                    state="normal"
                )

                self.animate_packet(
                    self.packet4,
                    790,
                    900,
                    350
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

        if "testNetworkAgent4.Agent" in message:
            self.update_agent(
                4,
                "Processing"
            )

        if "testNetworkAgent5.Agent" in message:
            self.update_agent(
                5,
                "Processing")

        if "testNetworkAgent6.Agent" in message:
            self.update_agent(
                6,
                "Processing"
            )

        self.log.insert(
            tk.END,
            f"Line {line}: {message}\n"
        )

        self.log.see(tk.END)

        self.root.update_idletasks()
        self.root.update()

        time.sleep(0.05)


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

        elif agent == 4:
            self.canvas.itemconfig(
                "agent4",
                text=f"Agent 4\n{status}"
            )

        elif agent == 5:
            self.canvas.itemconfig(
                "agent5",
                text=f"Agent 5\n10.10.10.5\n{status}"
            )

        elif agent == 6:
            self.canvas.itemconfig(
                "agent6",
                text=f"Agent 6\n{status}"
            )

        self.root.update_idletasks()
        self.root.update()
        time.sleep(0.05)


    def animate_packet(self, packet, start, end, y):

        self.canvas.coords(
            packet,
            start - 8,
            y - 8,
            start + 8,
            y + 8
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

    def show_line_data(self, line, data):

        data = data.replace(chr(0), "")

        if line == 1:
            self.canvas.itemconfig(
                self.line1_status,
                text=repr(data)
            )

        elif line == 2:
            self.canvas.itemconfig(
                self.line2_status,
                text=repr(data)
            )

        elif line == 3:
            self.canvas.itemconfig(
                self.line3_status,
                text=repr(data)
            )

        elif line == 4:
            self.canvas.itemconfig(
                self.line4_status,
                text=repr(data)
            )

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

