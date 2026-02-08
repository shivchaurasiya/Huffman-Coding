# Huffman Coding Data Compression Web Application

A complete web application for text compression using the Huffman Coding algorithm, built with Python Flask backend and HTML/CSS/JavaScript frontend.

## 📋 Table of Contents
- [Features](#features)
- [How Huffman Coding Works](#how-huffman-coding-works)
- [Project Structure](#project-structure)
- [Installation & Setup](#installation--setup)
- [Usage Instructions](#usage-instructions)
- [Algorithm Explanation](#algorithm-explanation)
- [Code Overview](#code-overview)

## ✨ Features

- **Text Compression**: Enter any text and compress it using Huffman Coding
- **Frequency Analysis**: View character frequency distribution
- **Huffman Codes Display**: See the binary codes generated for each character
- **Compression Statistics**: 
  - Original size (in bits)
  - Compressed size (in bits)
  - Compression ratio (%)
- **Binary Output**: View the complete compressed binary string
- **Decompression**: Convert compressed binary back to original text
- **Clean UI**: Modern, responsive design with gradient colors
- **Real-time Processing**: Instant compression and decompression

## 🔬 How Huffman Coding Works

Huffman Coding is a lossless data compression algorithm that assigns variable-length codes to characters based on their frequency of occurrence.

### Step-by-Step Process:

1. **Frequency Analysis**: 
   - Count how many times each character appears in the text
   - Example: "hello" → h:1, e:1, l:2, o:1

2. **Build Priority Queue**:
   - Create a node for each character with its frequency
   - Add all nodes to a min-heap (priority queue)

3. **Construct Huffman Tree**:
   - Extract two nodes with minimum frequency
   - Create a parent node with combined frequency
   - Add parent back to priority queue
   - Repeat until one node remains (root)

4. **Generate Binary Codes**:
   - Traverse the tree from root to each leaf
   - Left edge = '0', Right edge = '1'
   - Path to each character becomes its code

5. **Encode Text**:
   - Replace each character with its Huffman code
   - Frequently used characters get shorter codes

6. **Result**:
   - Compressed binary string uses fewer bits than original ASCII

### Example:

**Input**: "AAABBC"

**Frequency**: A:3, B:2, C:1

**Huffman Tree**:
```
        (6)
       /   \
      A(3) (3)
           / \
         B(2) C(1)
```

**Codes**: A:0, B:10, C:11

**Compressed**: 000101011 (9 bits instead of 48 bits in ASCII)

**Compression Ratio**: 81.25%

## 📁 Project Structure

```
huffman_compression/
│
├── app.py                      # Flask backend with Huffman algorithm
├── requirements.txt            # Python dependencies
├── README.md                   # This file
│
├── templates/
│   └── index.html             # Frontend HTML template
│
└── static/
    └── css/
        └── style.css          # CSS styling
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Step 1: Clone or Download the Project
```bash
# Download the project files to your computer
cd path/to/huffman_compression
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
python app.py
```

### Step 5: Open in Browser
Open your web browser and navigate to:
```
http://localhost:5000
```

You should see the Huffman Coding application interface!

## 📖 Usage Instructions

### Compressing Text:

1. **Enter Text**: Type or paste any text into the text area
2. **Click Compress**: Click the "🗜️ Compress" button
3. **View Results**: 
   - See character frequency table
   - View Huffman codes for each character
   - Check compression statistics
   - See the compressed binary output

### Decompressing Text:

1. **After Compression**: The "🔄 Decompress" button becomes enabled
2. **Click Decompress**: Click to convert binary back to original text
3. **Verify**: Compare decompressed text with original input

### Clearing:

- Click "🗑️ Clear" to reset the application and start over

## 🧮 Algorithm Explanation

### Node Class
```python
class Node:
    def __init__(self, char, freq):
        self.char = char      # Character
        self.freq = freq      # Frequency
        self.left = None      # Left child
        self.right = None     # Right child
```

### Key Functions:

#### 1. Calculate Frequency
```python
def calculate_frequency(self, text):
    return dict(Counter(text))
```
- Uses Python's Counter to count character occurrences
- Returns dictionary: {character: frequency}

#### 2. Build Huffman Tree
```python
def build_huffman_tree(self, frequency):
    heap = []
    
    # Add all characters to heap
    for char, freq in frequency.items():
        heapq.heappush(heap, Node(char, freq))
    
    # Combine nodes until one remains
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = Node('\0', left.freq + right.freq)
        merged.left = left
        merged.right = right
        heapq.heappush(heap, merged)
    
    return heap[0]
```
- Uses heapq (min-heap) for priority queue
- Combines lowest frequency nodes repeatedly
- Returns root of Huffman tree

#### 3. Generate Codes (Recursive)
```python
def generate_codes_helper(self, node, current_code):
    if node.char != '\0':  # Leaf node
        self.codes[node.char] = current_code
        return
    
    # Traverse left (0) and right (1)
    self.generate_codes_helper(node.left, current_code + '0')
    self.generate_codes_helper(node.right, current_code + '1')
```
- Recursively traverses tree
- Builds codes by concatenating 0's and 1's
- Stores codes in dictionary

#### 4. Compress
```python
def compress(self, text):
    frequency = self.calculate_frequency(text)
    root = self.build_huffman_tree(frequency)
    codes = self.generate_codes(root)
    compressed = ''.join([codes[char] for char in text])
    return compressed
```
- Combines all steps to compress text
- Returns binary string

#### 5. Decompress
```python
def decompress(self, compressed_data, codes):
    reverse_map = {code: char for char, code in codes.items()}
    current_code = ''
    decoded_text = ''
    
    for bit in compressed_data:
        current_code += bit
        if current_code in reverse_map:
            decoded_text += reverse_map[current_code]
            current_code = ''
    
    return decoded_text
```
- Creates reverse mapping (code → character)
- Reads bits one by one
- When valid code found, adds character to output

## 💻 Code Overview

### Backend (app.py)

**Key Components:**

1. **Node Class**: Represents tree nodes with character, frequency, and children
2. **HuffmanCoding Class**: 
   - `calculate_frequency()`: Counts character occurrences
   - `build_huffman_tree()`: Constructs tree using priority queue
   - `generate_codes()`: Creates binary codes via tree traversal
   - `compress()`: Full compression pipeline
   - `decompress()`: Converts binary back to text

3. **Flask Routes**:
   - `/`: Renders main page
   - `/compress`: API endpoint for compression
   - `/decompress`: API endpoint for decompression

### Frontend (index.html + style.css)

**Key Features:**

1. **HTML Structure**:
   - Input section with textarea
   - Button controls (Compress, Decompress, Clear)
   - Results section with statistics
   - Tables for frequency and codes
   - Binary output display

2. **JavaScript Functions**:
   - Event handlers for buttons
   - Async API calls to Flask backend
   - Dynamic result rendering
   - Table generation for data display

3. **CSS Styling**:
   - Gradient backgrounds
   - Responsive grid layouts
   - Hover effects and animations
   - Mobile-friendly design

## 🎯 Time & Space Complexity

- **Building Huffman Tree**: O(n log n) where n = number of unique characters
- **Generating Codes**: O(n) where n = number of unique characters
- **Encoding**: O(m) where m = length of text
- **Decoding**: O(m) where m = length of compressed data
- **Space**: O(n) for storing tree and codes

## 🔍 Example Usage

**Input Text**: 
```
"HELLO WORLD"
```

**Expected Output**:
- Frequency: H:1, E:1, L:3, O:2, W:1, R:1, D:1, (space):1
- Huffman Codes: L:0, O:10, etc.
- Original Size: 88 bits (11 characters × 8 bits)
- Compressed Size: ~30-35 bits
- Compression Ratio: ~60-65%

## 🛠️ Troubleshooting

**Port Already in Use**:
```bash
# Change port in app.py
app.run(debug=True, port=5001)
```

**Module Not Found**:
```bash
pip install -r requirements.txt
```

**Permission Denied**:
```bash
# Use sudo on Linux/Mac or run as Administrator on Windows
```

## 📝 Notes

- Huffman Coding is **lossless** - original text is perfectly recoverable
- Compression works best with text that has varied character frequencies
- Very short texts or texts with uniform character distribution may not compress well
- This implementation uses ASCII (8 bits per character) as baseline

## 🎓 Learning Resources

- [Huffman Coding - Wikipedia](https://en.wikipedia.org/wiki/Huffman_coding)
- [Priority Queue - Python heapq](https://docs.python.org/3/library/heapq.html)
- [Flask Documentation](https://flask.palletsprojects.com/)

## 📄 License

This project is open source and available for educational purposes.

---

**Enjoy compressing data with Huffman Coding! 🎉**
