import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import cv2
import pyttsx3
import av

FPS = 30
DURATION = 30
TOTAL_FRAMES = FPS * DURATION

fig, ax = plt.subplots(figsize=(12.8, 7.2), dpi=150)
fig.patch.set_facecolor("#0d1117")

def draw_credit():
    ax.text(9.5, 0.8, "Created by Dr. Alireza Kamali Dehkordi",
            ha="right", va="bottom", fontsize=9, fontweight="bold",
            color="#8b949e", family="sans-serif")

def draw_scene_1(progress):
    """Act I (0-10s): Hardware & Input Evolution"""
    ax.clear()
    ax.set_facecolor("#0d1117")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis("off")

    ax.text(5, 5.6, "ACT I: HOW EARLY CODING WORKED AT THE HARDWARE LEVEL",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#58a6ff", family="monospace")
    ax.axhline(5.3, xmin=0.05, xmax=0.95, color="#30363d", lw=1.5)

    if progress > 0.05:
        alpha = min(1.0, (progress - 0.05) * 5)
        ax.text(2.5, 4.8, "1. Punch Cards (1890s-1960s)", ha="center", fontsize=11,
                fontweight="bold", color="#f0883e", alpha=alpha)
        
        card = patches.FancyBboxPatch((0.7, 2.3), 3.6, 2.1, boxstyle="round,pad=0.05",
                                      facecolor="#d29922", edgecolor="#f0883e", lw=2, alpha=alpha * 0.25)
        ax.add_patch(card)
        
        binary_matrix = [
            [1, 0, 1, 1, 0, 0, 1, 0],
            [0, 1, 0, 0, 1, 1, 0, 1],
            [1, 1, 0, 1, 0, 0, 1, 1]
        ]
        scan_col = int((progress * 24) % 8)
        for r in range(3):
            for c in range(8):
                cx = 1.05 + c * 0.41
                cy = 3.9 - r * 0.55
                is_hole = binary_matrix[r][c] == 1
                is_scanned = (c == scan_col)
                color = "#3fb950" if (is_hole and is_scanned) else ("#0d1117" if is_hole else "#8b949e")
                edge = "#3fb950" if is_scanned else "#6e7681"
                rect = patches.Rectangle((cx - 0.12, cy - 0.18), 0.24, 0.36,
                                         facecolor=color, edgecolor=edge, lw=1.2, alpha=alpha)
                ax.add_patch(rect)

        ax.text(2.5, 1.9, "Mechanical brush passes through hole -> Closes circuit (1)\nCardboard blocks brush -> Open circuit (0)",
                ha="center", va="top", fontsize=8.5, color="#c9d1d9", alpha=alpha)

    if progress > 0.40:
        alpha = min(1.0, (progress - 0.40) * 4)
        ax.text(7.5, 4.8, "2. ENIAC Plugboards & Vacuum Tubes (1945)", ha="center", fontsize=11,
                fontweight="bold", color="#a371f7", alpha=alpha)

        src_box = patches.Rectangle((5.6, 2.5), 1.2, 1.8, facecolor="#161b22", edgecolor="#a371f7", lw=1.5, alpha=alpha)
        dst_box = patches.Rectangle((8.2, 2.5), 1.2, 1.8, facecolor="#161b22", edgecolor="#58a6ff", lw=1.5, alpha=alpha)
        ax.add_patch(src_box)
        ax.add_patch(dst_box)
        ax.text(6.2, 4.05, "ACCUM A", ha="center", fontsize=8, color="#a371f7", fontweight="bold", alpha=alpha)
        ax.text(8.8, 4.05, "ADDER", ha="center", fontsize=8, color="#58a6ff", fontweight="bold", alpha=alpha)

        ports_y = [3.6, 3.2, 2.8]
        for idx, py in enumerate(ports_y):
            ax.scatter([6.5, 8.5], [py, py], color="#f0883e", s=35, zorder=4, alpha=alpha)
            x_curve = np.linspace(6.5, 8.5, 50)
            y_curve = py - 0.25 * np.sin(np.pi * (x_curve - 6.5) / 2.0)
            ax.plot(x_curve, y_curve, color="#6e7681", lw=2, alpha=alpha)
            
            pulse_pos = ((progress * 15 + idx * 0.3) % 1.0)
            px = 6.5 + pulse_pos * 2.0
            py_pulse = py - 0.25 * np.sin(np.pi * pulse_pos)
            ax.scatter([px], [py_pulse], color="#3fb950", s=55, zorder=5, alpha=alpha)

        ax.text(7.5, 1.9, "No stored memory yet: 'Programming' meant physically\nrouting thick coaxial cables between accumulator units.",
                ha="center", va="top", fontsize=8.5, color="#c9d1d9", alpha=alpha)

    ax.add_patch(patches.Rectangle((0.5, 0.5), 9.0 * progress, 0.15, facecolor="#58a6ff"))
    ax.text(0.5, 0.8, f"Act I: Hardware Era | Frame {int(progress * 300)}/300", fontsize=8, color="#8b949e")
    draw_credit()

def draw_scene_2(progress):
    """Act II (10-20s): Compiler & CPU Execution Pipeline"""
    ax.clear()
    ax.set_facecolor("#0d1117")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis("off")

    ax.text(5, 5.6, "ACT II: INSIDE A COMPILER & CPU EXECUTION (x = 5 + 3)",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#3fb950", family="monospace")
    ax.axhline(5.3, xmin=0.05, xmax=0.95, color="#30363d", lw=1.5)

    stages = [
        (0.05, 4.3, "1. SOURCE CODE & AST", "x = 5 + 3  -->  AST: Assign(Target='x', Op=Add(5, 3))", "#58a6ff"),
        (0.25, 3.2, "2. x86-64 ASSEMBLY", "MOV EAX, 5    ; Load 5 into Register EAX\nADD EAX, 3    ; ALU adds 3 to EAX (Result: 8)", "#d2a8ff"),
        (0.50, 2.0, "3. MACHINE CODE (HEX / BIN)", "B8 05 00 00 00   -->  10111000 00000101 ...\n83 C0 03         -->  10000011 11000000 00000011", "#f0883e"),
    ]

    for threshold, y_pos, title, code_text, color in stages:
        if progress >= threshold:
            alpha = min(1.0, (progress - threshold) * 6)
            box = patches.FancyBboxPatch((0.6, y_pos - 0.35), 5.4, 0.85, boxstyle="round,pad=0.06",
                                         facecolor="#161b22", edgecolor=color, lw=1.8, alpha=alpha)
            ax.add_patch(box)
            ax.text(0.8, y_pos + 0.32, title, fontsize=9, fontweight="bold", color=color, alpha=alpha)
            ax.text(0.8, y_pos - 0.08, code_text, fontsize=8.5, family="monospace", color="#e6edf3", alpha=alpha)

    if progress >= 0.65:
        alpha = min(1.0, (progress - 0.65) * 4)
        cpu_box = patches.FancyBboxPatch((6.4, 1.3), 3.1, 3.7, boxstyle="round,pad=0.08",
                                         facecolor="#161b22", edgecolor="#3fb950", lw=2, alpha=alpha)
        ax.add_patch(cpu_box)
        ax.text(7.95, 4.7, "CPU SILICON EXECUTION", ha="center", fontsize=10, fontweight="bold", color="#3fb950", alpha=alpha)

        eax_val = "00000101 (5)" if progress < 0.82 else "00001000 (8)"
        alu_status = "IDLE" if progress < 0.75 else ("ADDING: 5 + 3" if progress < 0.85 else "DONE -> EAX")

        ax.add_patch(patches.Rectangle((6.7, 3.6), 2.5, 0.7, facecolor="#0d1117", edgecolor="#58a6ff", lw=1.5, alpha=alpha))
        ax.text(7.95, 4.08, "REGISTER EAX", ha="center", fontsize=8, color="#58a6ff", alpha=alpha)
        ax.text(7.95, 3.78, eax_val, ha="center", fontsize=9.5, family="monospace", fontweight="bold", color="#ffffff", alpha=alpha)

        ax.add_patch(patches.Rectangle((6.7, 2.4), 2.5, 0.8, facecolor="#0d1117", edgecolor="#f0883e", lw=1.5, alpha=alpha))
        ax.text(7.95, 2.95, "ARITHMETIC LOGIC UNIT (ALU)", ha="center", fontsize=7.5, color="#f0883e", alpha=alpha)
        ax.text(7.95, 2.6, alu_status, ha="center", fontsize=9, family="monospace", fontweight="bold", color="#3fb950", alpha=alpha)

        clock_high = int(progress * 40) % 2 == 0
        clk_color = "#3fb950" if clock_high else "#30363d"
        ax.scatter([7.95], [1.85], s=180, color=clk_color, edgecolor="#ffffff", lw=1, alpha=alpha)
        ax.text(7.95, 1.5, f"CPU CLOCK: {'HIGH (1)' if clock_high else 'LOW (0)'}", ha="center", fontsize=8, color="#8b949e", alpha=alpha)

    ax.add_patch(patches.Rectangle((0.5, 0.5), 9.0 * progress, 0.15, facecolor="#3fb950"))
    ax.text(0.5, 0.8, f"Act II: Compiler & Silicon | Frame {int(progress * 300)}/300", fontsize=8, color="#8b949e")
    draw_credit()

def draw_scene_3(progress):
    """Act III (20-30s): Practical Coding in Action (Variables, Loops, Logic, Output)"""
    ax.clear()
    ax.set_facecolor("#0d1117")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis("off")

    ax.text(5, 5.6, "ACT III: PRACTICAL CODING IN ACTION (PYTHON LOOP & LOGIC)",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#d2a8ff", family="monospace")
    ax.axhline(5.3, xmin=0.05, xmax=0.95, color="#30363d", lw=1.5)

    # Left Box: Python Editor
    editor_box = patches.FancyBboxPatch((0.5, 1.4), 4.7, 3.6, boxstyle="round,pad=0.08",
                                        facecolor="#161b22", edgecolor="#58a6ff", lw=1.8)
    ax.add_patch(editor_box)
    ax.text(0.75, 4.75, "script.py  (CODE EDITOR)", fontsize=9.5, fontweight="bold", color="#58a6ff", family="monospace")

    code_lines = [
        "temps = [72, 85, 91]",
        "for t in temps:",
        "    if t > 80:",
        "        print(f'ALERT: {t}F')",
        "    else:",
        "        print(f'OK: {t}F')"
    ]

    # Determine which iteration (0, 1, 2) and active line
    step = min(2, int(progress * 3))
    temps = [72, 85, 91]
    curr_t = temps[step]
    is_alert = curr_t > 80

    sub_p = (progress * 3) % 1.0
    if progress < 0.1:
        active_line = 0
    elif sub_p < 0.35:
        active_line = 1
    elif sub_p < 0.65:
        active_line = 2
    else:
        active_line = 3 if is_alert else 5

    for idx, line in enumerate(code_lines):
        y_line = 4.2 - idx * 0.48
        if idx == active_line:
            highlight = patches.Rectangle((0.65, y_line - 0.14), 4.4, 0.38,
                                          facecolor="#1f6feb", alpha=0.35)
            ax.add_patch(highlight)
            ax.text(0.68, y_line, ">", fontsize=9.5, fontweight="bold", color="#3fb950", family="monospace")
        ax.text(0.88, y_line, line, fontsize=9, color="#e6edf3", family="monospace")

    # Top-Right Box: Live RAM Memory State
    ram_box = patches.FancyBboxPatch((5.6, 3.3), 3.9, 1.7, boxstyle="round,pad=0.08",
                                     facecolor="#161b22", edgecolor="#f0883e", lw=1.8)
    ax.add_patch(ram_box)
    ax.text(5.85, 4.75, "RAM MEMORY (VARIABLES)", fontsize=9.5, fontweight="bold", color="#f0883e", family="monospace")
    ax.text(5.85, 4.25, "temps  ->  [72, 85, 91]", fontsize=8.8, color="#c9d1d9", family="monospace")
    ax.text(5.85, 3.82, f"t      ->  {curr_t}   (Iteration {step + 1}/3)", fontsize=9, fontweight="bold", color="#3fb950", family="monospace")
    cond_color = "#f85149" if is_alert else "#3fb950"
    ax.text(5.85, 3.45, f"t > 80 ->  {is_alert}", fontsize=8.8, fontweight="bold", color=cond_color, family="monospace")

    # Bottom-Right Box: Live Console Output
    term_box = patches.FancyBboxPatch((5.6, 1.4), 3.9, 1.6, boxstyle="round,pad=0.08",
                                      facecolor="#010409", edgecolor="#3fb950", lw=1.8)
    ax.add_patch(term_box)
    ax.text(5.85, 2.75, "TERMINAL OUTPUT", fontsize=9.5, fontweight="bold", color="#3fb950", family="monospace")

    outputs = [
        ("OK: 72F", "#8b949e"),
        ("ALERT: 85F", "#f85149"),
        ("ALERT: 91F", "#f85149")
    ]
    visible_count = step + (1 if sub_p >= 0.65 else 0)
    for out_idx in range(visible_count):
        txt, col = outputs[out_idx]
        ax.text(5.85, 2.32 - out_idx * 0.36, f"$ {txt}", fontsize=9, fontweight="bold", color=col, family="monospace")

    ax.add_patch(patches.Rectangle((0.5, 0.5), 9.0 * progress, 0.15, facecolor="#d2a8ff"))
    ax.text(0.5, 0.8, f"Act III: Practical Coding | Frame {int(progress * 300)}/300", fontsize=8, color="#8b949e")
    draw_credit()

def update(frame):
    third = TOTAL_FRAMES // 3
    if frame < third:
        draw_scene_1(frame / third)
    elif frame < 2 * third:
        draw_scene_2((frame - third) / third)
    else:
        draw_scene_3((frame - 2 * third) / third)

# 1. Render Video Frames
print("Rendering 30-second MP4 video with OpenCV... This may take 30-45 seconds.")
width, height = 1920, 1080
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
video_out = cv2.VideoWriter("coding_evolution_deep_dive.mp4", fourcc, FPS, (width, height))

for frame in range(TOTAL_FRAMES):
    update(frame)
    fig.canvas.draw()
    img = np.asarray(fig.canvas.buffer_rgba())
    frame_bgr = cv2.cvtColor(img, cv2.COLOR_RGBA2BGR)
    video_out.write(frame_bgr)

video_out.release()
print("Video frames rendered!")

# 2. Generate Voiceover Audio
engine = pyttsx3.init()
engine.setProperty("rate", 160)
narration_script = (
    "Act One: How early coding worked at the hardware level. "
    "In the punch card era, mechanical brushes read holes in cardboard to close electrical circuits as ones and zeros. "
    "Later, on machines like ENIAC, programming meant physically routing thick coaxial cables between accumulator units. "
    "Act Two: Inside a modern compiler and CPU. "
    "When you write X equals five plus three, a compiler lowers your code into assembly instructions, "
    "and then into raw binary machine code, where the CPU adds five and three inside the Arithmetic Logic Unit. "
    "Act Three: Practical coding in action. "
    "In modern programming, developers combine variables, loops, and conditional logic to automate real tasks. "
    "As Python steps through each temperature in memory, it evaluates whether the value exceeds eighty degrees, printing live alerts to the terminal."
)

print("Generating voiceover audio...")
engine.save_to_file(narration_script, "voiceover.wav")
engine.runAndWait()

# 3. Merge Video + Audio into Final MP4
print("Merging video and audio into 'coding_evolution_narrated.mp4'...")
video_in = av.open("coding_evolution_deep_dive.mp4")
audio_in = av.open("voiceover.wav")
output = av.open("coding_evolution_narrated.mp4", mode="w")

in_v = video_in.streams.video[0]
out_v = output.add_stream("libx264", rate=in_v.average_rate)
out_v.width = in_v.width
out_v.height = in_v.height
out_v.pix_fmt = "yuv420p"

in_a = audio_in.streams.audio[0]
out_a = output.add_stream("aac", rate=in_a.rate)

for frame in video_in.decode(in_v):
    for packet in out_v.encode(frame):
        output.mux(packet)
for packet in out_v.encode():
    output.mux(packet)

for frame in audio_in.decode(in_a):
    frame.pts = None
    for packet in out_a.encode(frame):
        output.mux(packet)
for packet in out_a.encode():
    output.mux(packet)

output.close()
video_in.close()
audio_in.close()
print("Done! Saved final 30-second narrated video as 'coding_evolution_narrated.mp4'!")
