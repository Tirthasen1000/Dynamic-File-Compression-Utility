# 🚀 Dynamic File Compression Utility

A powerful **Dynamic File Compression Utility** built using **Huffman Coding**, **Binary Trees**, **Priority Queues (Min Heap)**, and **Hash Maps**. This project demonstrates how Data Structures and Algorithms can be applied to solve real-world storage optimization problems through **lossless file compression and decompression**.

---

## 📌 Project Overview

File compression plays a critical role in reducing storage requirements and improving data transmission efficiency. This project implements the **Huffman Coding Algorithm**, a well-known lossless compression technique that assigns shorter binary codes to frequently occurring characters and longer codes to less frequent characters.

The system reads a text file, analyzes character frequencies, constructs a Huffman Tree, generates optimal binary codes, compresses the data, and successfully restores the original content through decompression.

---

## 🎯 Problem Statement

Traditional file storage methods use a fixed number of bits for each character, leading to inefficient storage utilization.

This project addresses that problem by:

* Reducing the number of bits required to store data
* Preserving the original content without any loss
* Demonstrating efficient data encoding techniques
* Applying core DSA concepts in a practical project

---

## ✨ Features

✅ File Compression using Huffman Coding

✅ File Decompression and Original Data Recovery

✅ Character Frequency Analysis

✅ Huffman Tree Construction

✅ Huffman Code Generation

✅ Compression Ratio Calculation

✅ Compression Report Generation

✅ Lossless Data Compression

✅ Beginner-Friendly Implementation

✅ GitHub Portfolio Ready

---

## 🛠 Technologies Used

### Programming Language

* Python 3

### Data Structures

* Hash Map (Dictionary)
* Priority Queue (Min Heap)
* Binary Tree

### Algorithms

* Huffman Coding
* Greedy Algorithm
* Tree Traversal

### Python Modules

* heapq
* collections
* os

---

## 🏗 System Workflow

```text
Input File
     │
     ▼
Frequency Calculation
     │
     ▼
Min Heap Creation
     │
     ▼
Huffman Tree Construction
     │
     ▼
Code Generation
     │
     ▼
Compression
     │
     ▼
Compressed File
     │
     ▼
Decompression
     │
     ▼
Original File Recovery
```

---

## 📂 Project Structure

```text
Dynamic-File-Compression-Utility/
│
├── compressed_files/
│   └── compressed.huff
│
├── decompressed_files/
│   └── decompressed.txt
│
├── images/
│   ├── compression output.png
│   ├── compression_report.png
│   ├── decompressed.png
│   ├── folder_structure.png
│   ├── frequency_table.png
│   └── huffman_codes.png
│
├── input_files/
│   └── sample.txt
│
├── outputs/
│   ├── compression_report.txt
│   ├── frequency_table.txt
│   └── huffman_codes.txt
│
├── main.py
├── README.md
└── requirements.txt
```

---

## 🧠 DSA Concepts Demonstrated

### 1. Hash Map

Used to store character frequencies.

```python
frequency[char] += 1
```

---

### 2. Priority Queue (Min Heap)

Used to repeatedly retrieve the lowest-frequency nodes.

```python
heapq.heappop(heap)
```

---

### 3. Binary Tree

Huffman Tree is built using Binary Tree nodes.

---

### 4. Greedy Algorithm

The algorithm repeatedly merges the two lowest-frequency nodes.

---

### 5. Tree Traversal

Used to generate Huffman binary codes.

---

## 📊 Sample Results

### Compression Statistics

```text
Original Size     : 15656 bits

Compressed Size   : 8698 bits

Compression Ratio : 0.56

Space Saved       : 44.44%
```

### Result

✅ Successful Compression

✅ Successful Decompression

✅ Original File Recovered

✅ 44.44% Space Reduction

---

## 📸 Project Screenshots

### Folder Structure

![Folder Structure](images/folder_structure.png)

---

### Frequency Table

![Frequency Table](images/frequency_table.png)

---

### Huffman Codes

![Huffman Codes](images/huffman_codes.png)

---

### Compression Output

![Compression Output](images/compression%20output.png)

---

### Compression Report

![Compression Report](images/compression_report.png)

---

### Decompressed File

![Decompressed File](images/decompressed.png)

---

## ▶️ How to Run

### Clone Repository

```bash
git clone <repository-url>
```

### Navigate to Project

```bash
cd Dynamic-File-Compression-Utility
```

### Run Application

```bash
python main.py
```

---

## 📁 Input File

Place your text file inside:

```text
input_files/sample.txt
```

---

## 📁 Generated Outputs

After execution:

```text
compressed_files/compressed.huff
decompressed_files/decompressed.txt

outputs/
├── frequency_table.txt
├── huffman_codes.txt
└── compression_report.txt
```

---

## 🎓 Learning Outcomes

Through this project, I gained practical experience in:

* Huffman Coding
* Binary Trees
* Priority Queues
* Greedy Algorithms
* File Handling
* Compression Techniques
* Time and Space Complexity Analysis
* GitHub Project Documentation

---

## 💼 Interview Explanation

**Explain your project in one minute:**

> I developed a Dynamic File Compression Utility using Huffman Coding. The application reads text files, calculates character frequencies, constructs a Huffman Tree using a Min Heap, generates optimal binary codes, compresses the data, and restores the original content through decompression. The project demonstrates Hash Maps, Binary Trees, Priority Queues, Greedy Algorithms, and file handling while achieving approximately 44% space reduction on sample datasets.

---

## 🚀 Future Enhancements

* Binary Bit Packing
* GUI Interface
* Multi-file Compression
* Folder Compression
* Drag-and-Drop Support
* Compression Analytics Dashboard
* Real Binary Storage Format

---

## 👨‍💻 Author

**Tirtha Sen**

Passionate about Data Structures & Algorithms, Software Development, Machine Learning, and building real-world projects that solve practical problems.

---

⭐ If you found this project interesting, consider giving it a star!
