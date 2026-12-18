import tkinter as tk
from tkinter import ttk
from PIL import ImageGrab
import os


class SteamDiagramApp:

    def __init__(self, root):

        self.root = root
        self.root.title("Dow Steam System Diagrams")
        self.root.geometry("950x700")

        notebook = ttk.Notebook(root)
        notebook.pack(fill="both", expand=True)

        self.frame1 = ttk.Frame(notebook)
        self.frame2 = ttk.Frame(notebook)

        notebook.add(self.frame1, text="Simplified Diagram")
        notebook.add(self.frame2, text="PFD Diagram")

        self.notebook = notebook

        self.draw_simplified()
        self.draw_pfd()

        control_frame = tk.Frame(root)
        control_frame.pack(fill="x", pady=5)

        tk.Button(
            control_frame,
            text="Save Both PNGs",
            font=("Arial", 10, "bold"),
            command=self.save_all
        ).pack()

    # ==========================================================
    # Utility Functions
    # ==========================================================

    def box(self, canvas, x1, y1, x2, y2,
            text,
            fill="#DDEEFF"):

        canvas.create_rectangle(
            x1, y1, x2, y2,
            fill=fill,
            width=2
        )

        canvas.create_text(
            (x1 + x2) / 2,
            (y1 + y2) / 2,
            text=text,
            font=("Arial", 10, "bold")
        )

    def arrow(self, canvas,
              x1, y1,
              x2, y2,
              label=None):

        canvas.create_line(
            x1, y1,
            x2, y2,
            width=2,
            arrow=tk.LAST
        )

        if label:
            canvas.create_text(
                (x1 + x2) / 2,
                (y1 + y2) / 2 - 12,
                text=label,
                font=("Arial", 9)
            )

    def save_canvas_png(self, canvas, filename):

        canvas.update()

        x = canvas.winfo_rootx()
        y = canvas.winfo_rooty()

        w = canvas.winfo_width()
        h = canvas.winfo_height()

        ImageGrab.grab(
            bbox=(x, y, x + w, y + h)
        ).save(filename)

        print(f"Saved: {os.path.abspath(filename)}")

    def save_all(self):

        current_tab = self.notebook.index(
            self.notebook.select()
        )

        self.notebook.select(0)
        self.root.update()

        self.save_canvas_png(
            self.canvas1,
            "steam_system_simplified.png"
        )

        self.notebook.select(1)
        self.root.update()

        self.save_canvas_png(
            self.canvas2,
            "steam_system_pfd.png"
        )

        self.notebook.select(current_tab)

        print("Finished exporting PNG files.")

    # ==========================================================
    # SIMPLIFIED DIAGRAM
    # ==========================================================

    def draw_simplified(self):

        topbar = tk.Frame(self.frame1)
        topbar.pack(fill="x")

        self.canvas1 = tk.Canvas(
            self.frame1,
            bg="white",
            width=900,
            height=600
        )

        self.canvas1.pack(fill="both", expand=True)

        tk.Button(
            topbar,
            text="Save Simplified Diagram PNG",
            command=lambda:
            self.save_canvas_png(
                self.canvas1,
                "steam_system_simplified.png"
            )
        ).pack(pady=5)

        c = self.canvas1

        c.create_text(
            450,
            20,
            text="Simplified Steam System Diagram",
            font=("Arial", 14, "bold")
        )

        c.create_text(
            450,
            50,
            text="Natural Gas",
            font=("Arial", 10, "bold")
        )

        self.box(c, 350, 75, 550, 125,
                 "BOILERS\n600-psig Steam")

        self.arrow(c, 450, 60, 450, 75)

        self.box(c, 325, 175, 575, 225,
                 "Main Steam Header")

        self.arrow(c, 450, 125, 450, 175)

        self.box(
            c,
            280, 280,
            620, 350,
            "Process Steam Users\n"
            "(Reactors, Distillation,\n"
            "Evaporators, Process Heaters)"
        )

        self.arrow(
            c,
            450, 225,
            450, 280
        )

    # ==========================================================
    # PFD DIAGRAM
    # ==========================================================

    def draw_pfd(self):

        topbar = tk.Frame(self.frame2)
        topbar.pack(fill="x")

        self.canvas2 = tk.Canvas(
            self.frame2,
            bg="white",
            width=900,
            height=650
        )

        self.canvas2.pack(fill="both", expand=True)

        tk.Button(
            topbar,
            text="Save PFD Diagram PNG",
            command=lambda:
            self.save_canvas_png(
                self.canvas2,
                "steam_system_pfd.png"
            )
        ).pack(pady=5)

        c = self.canvas2

        c.create_text(
            450,
            20,
            text="Steam Generation, Distribution, Power Recovery",
            font=("Arial", 12, "bold")
        )

        c.create_text(
            450,
            50,
            text="Natural Gas",
            font=("Arial", 9, "bold")
        )

        # Boilers
        self.box(
            c,
            380, 80,
            520, 130,
            "Boilers"
        )

        self.arrow(
            c,
            450, 60,
            450, 80
        )

        # Steam Header
        self.box(
            c,
            320, 190,
            580, 250,
            "600-psig Steam Header"
        )

        self.arrow(
            c,
            450, 130,
            450, 190,
            "600 psig"
        )

        # Process Users
        self.box(
            c,
            70, 330,
            270, 400,
            "Process Users\n"
            "(Heaters,\n"
            "Distillation,\n"
            "Reactors)"
        )

        self.arrow(
            c,
            320, 220,
            170, 330
        )

        # Turbine
        self.box(
            c,
            650, 190,
            820, 250,
            "Back-Pressure\nTurbine"
        )

        self.arrow(
            c,
            580, 220,
            650, 220
        )

        # Electricity
        self.box(
            c,
            680, 80,
            790, 130,
            "Electricity"
        )

        self.arrow(
            c,
            735, 190,
            735, 130
        )

        # 200-psig Steam Users
        self.box(
            c,
            650, 330,
            820, 400,
            "200-psig\nSteam Users"
        )

        self.arrow(
            c,
            735, 250,
            735, 330
        )

        # Condensate Recovery
        self.box(
            c,
            380, 470,
            520, 520,
            "Condensate\nRecovery"
        )

        self.arrow(
            c,
            170, 400,
            410, 470
        )

        self.arrow(
            c,
            735, 400,
            490, 470
        )

        # Feedwater Tank
        self.box(
            c,
            380, 560,
            520, 610,
            "Feedwater Tank"
        )

        self.arrow(
            c,
            450, 520,
            450, 560
        )

        # Return Loop
        c.create_line(
            380, 585,
            45, 585,
            45, 110,
            380, 110,
            width=2
        )

        c.create_polygon(
            380, 110,
            368, 104,
            368, 116,
            fill="black"
        )

        c.create_text(
            18,
            350,
            text="Condensate &\nFeedwater\nReturn",
            angle=90,
            font=("Arial", 8, "bold"),
            fill="navy"
        )


if __name__ == "__main__":

    root = tk.Tk()

    app = SteamDiagramApp(root)

    root.mainloop()