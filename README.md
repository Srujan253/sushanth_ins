# 🔒 File Locker

A simple Streamlit web application for encrypting and decrypting text files using XOR cipher.

## Features

- Upload text files (.txt)
- Encrypt or decrypt files using a numeric key (0-255)
- Download processed files
- Simple and intuitive interface

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the Streamlit app:
```bash
streamlit run app.py
```

2. The app will open in your default web browser.

3. Follow the on-screen instructions:
   - Upload a text file
   - Enter a numeric key (0-255)
   - Choose Encrypt or Decrypt
   - Click the button to process
   - Download the result

## How It Works

The app uses XOR (exclusive OR) cipher for encryption/decryption:
- Each character in the file is XORed with the numeric key
- The same key is used for both encryption and decryption
- This is a simple symmetric cipher suitable for basic file protection

## Requirements

- Python 3.7+
- Streamlit 1.28.0+

