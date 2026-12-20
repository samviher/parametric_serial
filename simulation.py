
import numpy as np


import time

import csv
import os


# Simulation parameters
N_FRAMES = int(os.environ.get("N_FRAMES", "2000"))
N_POINTS = int(os.environ.get("N_POINTS", "5000"))
OUTPUT_DIR = "results"

T_MAX = 2 * np.pi

B_MIN = 1
B_MAX = 10



# Mathematical computation

def calculate_frame(frame):

    #Generate t vals
    t = np.linspace(0, T_MAX, N_POINTS)

    #Generate B for frame
    b = B_MIN + (frame / (N_FRAMES - 1)) * (B_MAX - B_MIN)


    x = np.cos(t) + np.cos(b*t)
    y = np.sin(t) + np.sin(b*t)

    

    return x,y,b

def calculate_arc_length(x, y):
    dx = np.diff(x)
    dy = np.diff(y)

    return np.sum(np.sqrt(dx**2 + dy**2))

def run_simulation():
    total_start = time.perf_counter()

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    print("Number of workers: 1")
    print(f"Number of frames: {N_FRAMES}")
    print(f"Points per frame: {N_POINTS}")

    with open(f"{OUTPUT_DIR}/arc_lengths.csv", "w") as file:
        writer = csv.writer(file)

        writer.writerow(["frame", "b", "arc_length"])

        for frame in range(N_FRAMES):
            x, y, b = calculate_frame(frame)

            arc_length = calculate_arc_length(x, y)

            writer.writerow([frame, b, arc_length])

    total_end = time.perf_counter()

    print(f"Total runtime: {total_end - total_start:.6f} seconds")
    print("Simulation completed successfully")


if __name__ == "__main__":
    run_simulation()
