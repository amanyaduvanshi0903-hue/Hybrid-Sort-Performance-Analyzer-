import tkinter as tk
from tkinter import messagebox
import time
import random

# --- Core Sorting Algorithms ---

def insertion_sort(arr, left=0, right=None):
    """Sorts a sub-array using Insertion Sort. Efficient for small arrays."""
    if right is None:
        right = len(arr) - 1
    
    for i in range(left + 1, right + 1):
        key = arr[i]
        j = i - 1
        # Move elements of arr[0..i-1], that are greater than key, to one position ahead
        # of their current position
        while j >= left and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

def merge(arr, left, mid, right):
    """Merges two sorted sub-arrays arr[left..mid] and arr[mid+1..right]."""
    
    # Create temporary copies of the sub-arrays
    n1 = mid - left + 1
    n2 = right - mid
    L = [arr[left + i] for i in range(n1)]
    R = [arr[mid + 1 + i] for i in range(n2)]

    # Merge the temp arrays back into arr[left..right]
    i = j = 0  # Initial index of first and second sub-arrays
    k = left   # Initial index of merged sub-array

    while i < n1 and j < n2:
        if L[i] <= R[j]:
            arr[k] = L[i]
            i += 1
        else:
            arr[k] = R[j]
            j += 1
        k += 1

    # Copy the remaining elements of L[], if any
    while i < n1:
        arr[k] = L[i]
        i += 1
        k += 1

    # Copy the remaining elements of R[], if any
    while j < n2:
        arr[k] = R[j]
        j += 1
        k += 1

def merge_sort_recursive(arr, left, right):
    """Standard recursive implementation of Merge Sort."""
    if left < right:
        mid = left + (right - left) // 2
        
        # Sort first and second halves
        merge_sort_recursive(arr, left, mid)
        merge_sort_recursive(arr, mid + 1, right)
        
        # Merge the sorted halves
        merge(arr, left, mid, right)

def hybrid_sort_recursive(arr, left, right, threshold):
    """
    Hybrid Sort: Uses Insertion Sort for sub-arrays smaller than the threshold, 
    and Merge Sort otherwise.
    """
    if left < right:
        # Check if the sub-array size is small enough for Insertion Sort
        if right - left + 1 <= threshold:
            insertion_sort(arr, left, right)
        else:
            mid = left + (right - left) // 2
            
            # Sort first and second halves
            hybrid_sort_recursive(arr, left, mid, threshold)
            hybrid_sort_recursive(arr, mid + 1, right, threshold)
            
            # Merge the sorted halves
            merge(arr, left, mid, right)

def merge_sort(arr):
    """Wrapper for standard Merge Sort."""
    merge_sort_recursive(arr, 0, len(arr) - 1)

def hybrid_sort(arr, threshold):
    """Wrapper for Hybrid Sort."""
    hybrid_sort_recursive(arr, 0, len(arr) - 1, threshold)

# --- Performance Measurement ---

def generate_random_data(size):
    """Generates a list of random integers of the given size."""
    return [random.randint(0, 100000) for _ in range(size)]

def run_performance_test(size, threshold):
    """
    Runs the two sorting algorithms on identical copies of random data 
    and returns the execution times.
    """
    # 1. Generate primary data
    data = generate_random_data(size)

    # 2. Test Merge Sort
    data_merge = list(data) # Create an exact copy
    start_time_merge = time.perf_counter()
    merge_sort(data_merge)
    end_time_merge = time.perf_counter()
    time_merge = (end_time_merge - start_time_merge) * 1000 # Time in milliseconds

    # 3. Test Hybrid Sort
    data_hybrid = list(data) # Create an exact copy
    start_time_hybrid = time.perf_counter()
    hybrid_sort(data_hybrid, threshold)
    end_time_hybrid = time.perf_counter()
    time_hybrid = (end_time_hybrid - start_time_hybrid) * 1000 # Time in milliseconds
    
    # Optional: Verify correctness (important for debugging)
    # assert data_merge == data_hybrid
    
    return time_merge, time_hybrid

# --- GUI Application ---

class SortAnalyzerApp:
    def __init__(self, master):
        self.master = master
        master.title("Hybrid Sort Performance Analyzer")
        master.config(bg="#f4f4f9")
        
        # Configure grid weights
        master.grid_columnconfigure(0, weight=1)
        # Configure row 1 (the result frame) to expand vertically
        master.grid_rowconfigure(1, weight=1) 

        # Variables
        self.array_size = tk.StringVar(value="50000")
        self.threshold = tk.StringVar(value="15")
        self.result_text = tk.StringVar()
        self.result_text.set("Enter parameters and click 'Run Analysis'.")

        # --- Input Frame (Row 0) ---
        input_frame = tk.Frame(master, padx=20, pady=15, bg="#ffffff", bd=2, relief=tk.RIDGE)
        input_frame.grid(row=0, column=0, padx=10, pady=10, sticky="ew")
        input_frame.grid_columnconfigure(1, weight=1)

        # Size Input
        tk.Label(input_frame, text="Array Size (N):", bg="#ffffff", font=('Arial', 10, 'bold')).grid(row=0, column=0, padx=10, pady=5, sticky="w")
        tk.Entry(input_frame, textvariable=self.array_size, width=20, bd=1, relief=tk.GROOVE, font=('Arial', 10)).grid(row=0, column=1, padx=10, pady=5, sticky="ew")

        # Threshold Input
        tk.Label(input_frame, text="Hybrid Threshold:", bg="#ffffff", font=('Arial', 10, 'bold')).grid(row=1, column=0, padx=10, pady=5, sticky="w")
        tk.Entry(input_frame, textvariable=self.threshold, width=20, bd=1, relief=tk.GROOVE, font=('Arial', 10)).grid(row=1, column=1, padx=10, pady=5, sticky="ew")

        # Run Button
        tk.Button(input_frame, text="Run Analysis", command=self.run_analysis, bg="#007bff", fg="white", activebackground="#0056b3", activeforeground="white", font=('Arial', 10, 'bold'), relief=tk.RAISED, bd=3).grid(row=2, column=0, columnspan=2, pady=15, sticky="ew")

        # --- Result Display (Row 1) ---
        result_frame = tk.Frame(master, padx=20, pady=10, bg="#e9ecef", bd=1, relief=tk.SUNKEN)
        result_frame.grid(row=1, column=0, padx=10, pady=10, sticky="nsew") # Changed sticky to nsew to fill space

        self.result_label = tk.Label(result_frame, textvariable=self.result_text, bg="#e9ecef", justify=tk.LEFT, wraplength=500, font=('Consolas', 11), anchor="nw")
        self.result_label.pack(fill='both', expand=True)


    def run_analysis(self):
        """Validates input, runs the performance test, and updates the display."""
        try:
            size = int(self.array_size.get())
            threshold = int(self.threshold.get())
        except ValueError:
            messagebox.showerror("Invalid Input", "Array Size and Threshold must be integers.")
            return

        if size <= 0 or threshold <= 0:
            messagebox.showerror("Invalid Input", "Size and Threshold must be positive.")
            return
        
        # Update status message
        self.result_text.set(f"Running test for N={size} with Threshold={threshold}. This may take a moment...")
        self.master.update() # Force GUI update

        try:
            time_merge, time_hybrid = run_performance_test(size, threshold)
            
            # --- Update Result Text ---
            result = (
                f"--- Analysis Complete ---\n"
                f"Array Size (N): {size:,}\n"
                f"Hybrid Threshold (K): {threshold}\n\n"
                f"Standard Merge Sort Time: {time_merge:.2f} ms\n"
                f"Hybrid Sort Time:        {time_hybrid:.2f} ms\n\n"
            )

            # Determine winner and percentage difference
            if time_hybrid < time_merge:
                improvement = ((time_merge - time_hybrid) / time_merge) * 100
                result += f"Hybrid Sort is FASTER by {improvement:.2f}%!"
            elif time_hybrid > time_merge:
                degradation = ((time_hybrid - time_merge) / time_merge) * 100
                result += f"Hybrid Sort is SLOWER by {degradation:.2f}%."
            else:
                result += "The times are effectively equal."

            self.result_text.set(result)
            
        except Exception as e:
            messagebox.showerror("Analysis Error", f"An unexpected error occurred: {e}")
            self.result_text.set("Error during analysis. Check console for details.")


if __name__ == '__main__':
    root = tk.Tk()
    app = SortAnalyzerApp(root)
    
    # Increase DPI scaling for better display clarity on high-res screens
    try:
        root.tk.call('tk', 'scaling', 2.0)
    except Exception:
        pass # Ignore if scaling command fails

    root.mainloop()