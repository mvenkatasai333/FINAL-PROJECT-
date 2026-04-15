"""
Title: Cache-Aware Data Structure Optimization Demo
Author: Student Project
Description:
This program compares performance between:
1. Standard Python list (non-optimized)
2. NumPy array (cache-optimized)

It demonstrates how memory layout impacts performance in HPC.
"""
import time
import numpy as np

# CONFIGURATION
DATA_SIZE = 1_000_000  # 1 million elements

# FUNCTION: Non-Optimized (List)
def list_sum():
    """
    Uses a Python list (non-contiguous memory access)
    """
    data_list = list(range(DATA_SIZE))
    
    start_time = time.time()
    
    total = 0
    for value in data_list:
        total += value
    
    end_time = time.time()
    
    execution_time = end_time - start_time
    return total, execution_time

# FUNCTION: Optimized (NumPy)

def numpy_sum():
    """
    Uses NumPy array (contiguous memory, cache-friendly)
    """
    data_array = np.arange(DATA_SIZE)
    
    start_time = time.time()
    
    total = np.sum(data_array)
    
    end_time = time.time()
    
    execution_time = end_time - start_time
    return total, execution_time

# MAIN PROGRAM
def main():
    print("===== HPC Cache Optimization Demo =====\n")
    
    # Run list version
    list_total, list_time = list_sum()
    print(f"List Sum Result: {list_total}")
    print(f"List Execution Time: {list_time:.6f} seconds\n")
    
    # Run NumPy version
    numpy_total, numpy_time = numpy_sum()
    print(f"NumPy Sum Result: {numpy_total}")
    print(f"NumPy Execution Time: {numpy_time:.6f} seconds\n")
    
    # Performance comparison
    improvement = list_time / numpy_time if numpy_time != 0 else 0
    
    print("===== Performance Comparison =====")
    print(f"Speed Improvement: {improvement:.2f}x faster using NumPy")
    
    if numpy_time < list_time:
        print("Conclusion: NumPy (cache-optimized) is faster.")
    else:
        print("Conclusion: No significant improvement observed.")

# RUN PROGRAM
if __name__ == "__main__":
    main()