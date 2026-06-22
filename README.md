# Interpolation Search on Uniformly Distributed Data

## 📌 Title
Implementation and Performance Analysis of Interpolation Search on Uniformly Distributed Arrays

## 🎯 Objective
This project demonstrates the **Interpolation Search algorithm** on uniformly distributed sorted arrays.  
It generates an array of `n` elements, accepts a search key, and performs interpolation search to locate the key.  
The program also measures execution time, counts comparisons, and plots performance graphs.

---

## 🔍 What is Interpolation Search?
Interpolation Search is an **improved variant of Binary Search** that works efficiently on **uniformly distributed data**.

- **Binary Search** always checks the middle element.
- **Interpolation Search** estimates the position of the key using the formula:



\[
pos = low + \frac{(key - arr[low]) \cdot (high - low)}{arr[high] - arr[low]}
\]



This formula assumes that data values are evenly spaced.  
If the data is **uniformly distributed**, the estimated position is close to the actual index, making the search faster.

---



<img width="691" height="470" alt="download" src="https://github.com/user-attachments/assets/f1b89973-e1a4-4bee-8aaf-71f014855681" />
