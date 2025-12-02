import tkinter as tk
from tkinter import ttk, messagebox
import subprocess, csv
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import os,subprocess

PROJECT_ROOT = '..'
CSV_PATH = f'{PROJECT_ROOT}/results.csv'

class BenchGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Parallel Sort Benchmark')
        self.geometry('800x600')

        control_frame = ttk.Frame(self, padding=10)
        control_frame.pack(fill=tk.X)

        # Size controls
        ttk.Label(control_frame, text='Array Sizes (comma)').grid(row=0,column=0, sticky='w')
        self.sizes_var = tk.StringVar(value='10000,50000,100000')
        ttk.Entry(control_frame, textvariable=self.sizes_var, width=40).grid(row=0,column=1)

        # Threads controls
        ttk.Label(control_frame, text='Threads (comma)').grid(row=1,column=0, sticky='w')
        self.threads_var = tk.StringVar(value='1,2,4,8')
        ttk.Entry(control_frame, textvariable=self.threads_var, width=40).grid(row=1,column=1)

        # Repeats
        ttk.Label(control_frame, text='Repeats').grid(row=2,column=0, sticky='w')
        self.repeats_var = tk.IntVar(value=3)
        ttk.Spinbox(control_frame, from_=1, to=10, textvariable=self.repeats_var, width=5).grid(row=2,column=1, sticky='w')

        # Buttons
        btn_frame = ttk.Frame(self)
        btn_frame.pack(pady=10)
        ttk.Button(btn_frame, text='Run Benchmarks', command=self.run_bench).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text='Load & Plot CSV', command=self.plot_csv).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text='Quit', command=self.quit).pack(side=tk.LEFT, padx=5)

        # Chart area
        self.fig, self.ax = plt.subplots(figsize=(8,4))
        self.canvas = FigureCanvasTkAgg(self.fig, master=self)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


    def run_bench(self):
        sizes = [s.strip() for s in self.sizes_var.get().split(',') if s.strip()]
        threads = [t.strip() for t in self.threads_var.get().split(',') if t.strip()]
        repeats = self.repeats_var.get()

        # CSV output
        OUT = os.path.join('results.csv')
        with open(OUT, 'w') as f:
            f.write("method,size,threads,time\n")

        bin_path = "../bin/parallel_sort"
        methods = ["serial", "pthread", "openmp"]

        for method in methods:
            for size in sizes:
                for t in threads:
                    for r in range(repeats):
                        # Build command arguments
                        if method in ["serial", "quick"]:
                            cmd = [bin_path, method, size]  # single-thread algorithms
                        else:
                            cmd = [bin_path, method, size, t]  # threaded algorithms

                        try:
                            # Run binary and capture time
                            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
                            time_sec = result.stdout.strip()
                            # Append to CSV
                            with open(OUT, 'a') as f:
                                f.write(f"{method},{size},{t},{time_sec}\n")
                        except subprocess.CalledProcessError as e:
                            print(f"Error running {cmd}: {e}")

    def plot_csv(self):
        import pandas as pd
        try:
            df = pd.read_csv('results.csv')
            # Average time per method, size, threads
            df_avg = df.groupby(['method', 'size', 'threads'], as_index=False)['time'].mean()

            self.ax.clear()
            methods = df_avg['method'].unique()

            for method in methods:
                df_method = df_avg[df_avg['method'] == method]
                # Plot size vs avg time
                x = df_method['size'].astype(int)
                y = df_method['time'].astype(float)
                self.ax.plot(x, y, marker='o', label=method)

            self.ax.set_xscale('log')
            self.ax.set_xlabel('Array Size')
            self.ax.set_ylabel('Average Time (seconds)')
            self.ax.set_title('Parallel Sort Benchmark')
            self.ax.grid(True, which='both', linestyle='--', linewidth=0.5)
            self.ax.legend()
            self.canvas.draw()

        except Exception as e:
            from tkinter import messagebox
            messagebox.showerror('Error', str(e))

if __name__ == '__main__':
    app = BenchGUI()
    app.mainloop()
