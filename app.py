"""
Huffman Coding Web Application
A Flask-based web app for text compression using Huffman Coding algorithm
"""

from flask import Flask, render_template, request, jsonify
import heapq
from collections import defaultdict, Counter

app = Flask(__name__)


# ==================== HUFFMAN CODING ALGORITHM ====================

class Node:
    """
    Node class for Huffman Tree
    Each node contains a character, its frequency, and left/right children
    """
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None
    
    # Define comparison operators for priority queue (min-heap)
    def __lt__(self, other):
        return self.freq < other.freq
    
    def __eq__(self, other):
        return self.freq == other.freq


class HuffmanCoding:
    """
    Main class implementing Huffman Coding algorithm
    """
    
    def __init__(self):
        self.codes = {}  # Dictionary to store character -> code mapping
        self.reverse_codes = {}  # Dictionary to store code -> character mapping
    
    def calculate_frequency(self, text):
        """
        Calculate frequency of each character in the text
        Returns: Dictionary {character: frequency}
        """
        return dict(Counter(text))
    
    def build_huffman_tree(self, frequency):
        """
        Build Huffman Tree using priority queue (min-heap)
        
        Algorithm Steps:
        1. Create a leaf node for each character and add to priority queue
        2. Extract two nodes with minimum frequency
        3. Create internal node with these two nodes as children
        4. Add new node back to priority queue
        5. Repeat until only one node remains (root)
        
        Returns: Root node of Huffman Tree
        """
        # Create min-heap priority queue
        heap = []
        
        # Step 1: Add all characters as leaf nodes to heap
        for char, freq in frequency.items():
            node = Node(char, freq)
            heapq.heappush(heap, node)
        
        # Step 2-5: Build tree by combining nodes
        while len(heap) > 1:
            # Extract two minimum frequency nodes
            left = heapq.heappop(heap)
            right = heapq.heappop(heap)
            
            # Create internal node with combined frequency
            # Use '\0' as placeholder for internal nodes
            merged = Node('\0', left.freq + right.freq)
            merged.left = left
            merged.right = right
            
            # Add merged node back to heap
            heapq.heappush(heap, merged)
        
        # Return root node
        return heap[0] if heap else None
    
    def generate_codes_helper(self, node, current_code):
        """
        Recursive helper function to generate Huffman codes
        Traverse tree: left = '0', right = '1'
        """
        if node is None:
            return
        
        # If leaf node (character node), store the code
        if node.char != '\0':
            self.codes[node.char] = current_code if current_code else '0'
            self.reverse_codes[current_code if current_code else '0'] = node.char
            return
        
        # Recursively traverse left (add '0') and right (add '1')
        self.generate_codes_helper(node.left, current_code + '0')
        self.generate_codes_helper(node.right, current_code + '1')
    
    def generate_codes(self, root):
        """
        Generate Huffman codes for all characters
        Returns: Dictionary {character: binary_code}
        """
        self.codes = {}
        self.reverse_codes = {}
        
        if root is None:
            return {}
        
        # Special case: only one unique character
        if root.left is None and root.right is None:
            self.codes[root.char] = '0'
            self.reverse_codes['0'] = root.char
            return self.codes
        
        # Generate codes using recursion
        self.generate_codes_helper(root, '')
        return self.codes
    
    def compress(self, text):
        """
        Compress text using Huffman Coding
        
        Returns: Dictionary containing:
        - frequency: character frequency table
        - codes: Huffman codes for each character
        - compressed: compressed binary string
        - original_size: size in bits (8 bits per character)
        - compressed_size: size in bits
        - compression_ratio: percentage of compression
        """
        if not text:
            return {
                'frequency': {},
                'codes': {},
                'compressed': '',
                'original_size': 0,
                'compressed_size': 0,
                'compression_ratio': 0
            }
        
        # Step 1: Calculate character frequencies
        frequency = self.calculate_frequency(text)
        
        # Step 2: Build Huffman Tree
        root = self.build_huffman_tree(frequency)
        
        # Step 3: Generate Huffman codes
        codes = self.generate_codes(root)
        
        # Step 4: Encode the text
        compressed = ''.join([codes[char] for char in text])
        
        # Step 5: Calculate statistics
        original_size = len(text) * 8  # Each character = 8 bits in ASCII
        compressed_size = len(compressed)
        compression_ratio = ((original_size - compressed_size) / original_size * 100) if original_size > 0 else 0
        
        return {
            'frequency': frequency,
            'codes': codes,
            'compressed': compressed,
            'original_size': original_size,
            'compressed_size': compressed_size,
            'compression_ratio': round(compression_ratio, 2)
        }
    
    def decompress(self, compressed_data, codes):
        """
        Decompress binary string back to original text
        
        Args:
        - compressed_data: binary string
        - codes: dictionary of character -> code mapping
        
        Returns: Original text
        """
        if not compressed_data or not codes:
            return ''
        
        # Create reverse mapping: code -> character
        reverse_map = {code: char for char, code in codes.items()}
        
        # Decode the compressed data
        current_code = ''
        decoded_text = ''
        
        for bit in compressed_data:
            current_code += bit
            if current_code in reverse_map:
                decoded_text += reverse_map[current_code]
                current_code = ''
        
        return decoded_text


# ==================== FLASK ROUTES ====================

@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')


@app.route('/compress', methods=['POST'])
def compress_text():
    """
    API endpoint to compress text
    Receives: JSON with 'text' field
    Returns: JSON with compression results
    """
    try:
        data = request.get_json()
        text = data.get('text', '')
        
        if not text:
            return jsonify({'error': 'No text provided'}), 400
        
        # Create Huffman coding instance and compress
        huffman = HuffmanCoding()
        result = huffman.compress(text)
        
        # Store codes in session-like manner (for decompression)
        # In production, you'd use actual sessions or return codes to client
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/decompress', methods=['POST'])
def decompress_text():
    """
    API endpoint to decompress text
    Receives: JSON with 'compressed' and 'codes' fields
    Returns: JSON with original text
    """
    try:
        data = request.get_json()
        compressed = data.get('compressed', '')
        codes = data.get('codes', {})
        
        if not compressed or not codes:
            return jsonify({'error': 'Missing compressed data or codes'}), 400
        
        # Create Huffman coding instance and decompress
        huffman = HuffmanCoding()
        original_text = huffman.decompress(compressed, codes)
        
        return jsonify({'original_text': original_text})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, port=5000)
