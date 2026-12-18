import secrets
import tkinter as tk

YAO_TYPES = {
    0: "老阴",
    1: "少阳",
    2: "少阴",
    3: "老阳",
}

positions = ["初爻", "二爻", "三爻", "四爻", "五爻", "上爻"]
yaos = []


def toss_coin():
    return secrets.randbits(1)


def generate_yao():
    coins = [toss_coin() for _ in range(3)]
    return {
        "coins": coins,
        "name": YAO_TYPES[sum(coins)],
    }


def on_click():
    position = positions[len(yaos)]
    yao = generate_yao()
    yaos.append(yao)

    tk.Label(
        results,
        text=f"{position}  {yao['name']}  {yao['coins']}",
    ).pack(anchor="w")

    if len(yaos) == len(positions):
        button.config(text="六爻已生成", state=tk.DISABLED)


window = tk.Tk()
window.title("三枚铜钱起卦")
window.geometry("300x260")

button = tk.Button(window, text="生成一爻", command=on_click)
button.pack(pady=12)

results = tk.Frame(window)
results.pack(fill="x", padx=24)

window.mainloop()
