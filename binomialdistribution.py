import random
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

def gen_one_case(s: int, t: int) -> int:
    success_rate: int = 0
    for i in range(t):
        n = random.randint(0, 100)
        if n <= s:
            success_rate += 1
    return success_rate

s_init = 95
t = 50
tt = 100
total_testcases = {}

fig, ax = plt.subplots()
plt.subplots_adjust(bottom=0.25)

ax_slider = plt.axes([0.25, 0.1, 0.65, 0.03])
s_slider = Slider(ax=ax_slider, label='Success Rate', valmin=0, valmax=100, valinit=s_init, valfmt='%d')

def update(val):
    global total_testcases
    current_s = int(s_slider.val)
    total_testcases.clear()
    
    for i in range(tt):
        c = gen_one_case(current_s, t)
        if c in total_testcases:
            total_testcases[c] += 1
        else:
            total_testcases[c] = 1

    ax.cla()
    ax.bar(total_testcases.keys(), total_testcases.values(), color='darkorange', edgecolor='black')
    ax.set_xlabel('Successes per Trial')
    ax.set_ylabel('Frequency')
    ax.set_title(f'Binomial Distribution Simulation (s={current_s})')
    fig.canvas.draw_idle()

s_slider.on_changed(update)
update(s_init)
plt.show()
