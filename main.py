import tkinter as tk
from tkinter import font as tkfont
import random
import time

BG = "#1a0533"
CARD = "#2d0a5e"
ACCENT = "#a855f7"
WHITE = "#ffffff"
DOT = "#ffffff"


class DiceSimulator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Dice Rolling Simulator")
        self.resizable(False, False)
        self.configure(bg=BG)
        self.num_dice = tk.IntVar(value=2)
        self.rolling = False
        self._build()

    def _build(self):
        tk.Label(self, text="🎲  Dice Roller", bg=BG, fg=WHITE,
                 font=tkfont.Font(family="Helvetica", size=22, weight="bold")).pack(pady=(24,10))

        ctrl = tk.Frame(self, bg=BG)
        ctrl.pack(pady=6)
        tk.Label(ctrl, text="Number of Dice:", bg=BG, fg="#c4b5fd",
                 font=tkfont.Font(family="Helvetica", size=12)).pack(side="left", padx=10)
        for n in [1, 2, 3, 4]:
            tk.Radiobutton(ctrl, text=str(n), variable=self.num_dice, value=n,
                           bg=BG, fg=WHITE, selectcolor=ACCENT,
                           activebackground=BG, font=tkfont.Font(family="Helvetica", size=12),
                           command=self._rebuild_dice).pack(side="left", padx=6)

        self.dice_frame = tk.Frame(self, bg=BG)
        self.dice_frame.pack(pady=20)
        self.canvases = []
        self._rebuild_dice()

        self.roll_btn = tk.Button(self, text="🎲  Roll!", command=self._roll,
                                  bg=ACCENT, fg=WHITE, relief="flat",
                                  font=tkfont.Font(family="Helvetica", size=16, weight="bold"),
                                  padx=40, pady=12, cursor="hand2")
        self.roll_btn.pack(pady=10)

        self.total_lbl = tk.Label(self, text="", bg=BG, fg=ACCENT,
                                  font=tkfont.Font(family="Helvetica", size=20, weight="bold"))
        self.total_lbl.pack(pady=(6, 20))

    def _rebuild_dice(self):
        for w in self.dice_frame.winfo_children():
            w.destroy()
        self.canvases = []
        for _ in range(self.num_dice.get()):
            c = tk.Canvas(self.dice_frame, width=120, height=120, bg=CARD,
                          highlightthickness=3, highlightbackground=ACCENT)
            c.pack(side="left", padx=12)
            self.canvases.append(c)
            self._draw_die(c, 1)

    # Dot positions for each face value
    DOT_POSITIONS = {
        1: [(60,60)],
        2: [(35,35),(85,85)],
        3: [(35,35),(60,60),(85,85)],
        4: [(35,35),(85,35),(35,85),(85,85)],
        5: [(35,35),(85,35),(60,60),(35,85),(85,85)],
        6: [(35,35),(85,35),(35,60),(85,60),(35,85),(85,85)],
    }

    def _draw_die(self, canvas, value):
        canvas.delete("all")
        # Rounded rectangle
        canvas.create_rectangle(8, 8, 112, 112, fill=CARD, outline=ACCENT, width=2)
        for (x, y) in self.DOT_POSITIONS.get(value, []):
            canvas.create_oval(x-10, y-10, x+10, y+10, fill=WHITE, outline="")

    def _roll(self):
        if self.rolling:
            return
        self.rolling = True
        self.roll_btn.config(state="disabled")
        self.total_lbl.config(text="")
        self._animate(20)

    def _animate(self, steps):
        if steps > 0:
            for c in self.canvases:
                self._draw_die(c, random.randint(1, 6))
            delay = max(50, 200 - (20 - steps) * 8)
            self.after(delay, lambda: self._animate(steps - 1))
        else:
            results = []
            for c in self.canvases:
                v = random.randint(1, 6)
                self._draw_die(c, v)
                results.append(v)
            total = sum(results)
            self.total_lbl.config(text=f"Total: {total}  {' + '.join(map(str,results))}")
            self.rolling = False
            self.roll_btn.config(state="normal")


if __name__ == "__main__":
    DiceSimulator().mainloop()
