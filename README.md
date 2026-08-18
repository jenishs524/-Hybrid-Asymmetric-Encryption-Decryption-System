# Hybrid Asymmetric Encryption & Decryption System

A modern, secure, end-to-end Python application providing **Hybrid Cryptography (RSA-2048 + AES/Fernet)** for text and file encryption. Features a GUI with built-in user authentication, RSA key pair generation, key matching validation, cipher preview, and activity auditing, as well as command-line execution support.

---

## 📌 Table of Contents
- [Overview](#overview)
- [Key Features](#key-features)
- [How It Works](#how-it-works)
- [System Architecture](#system-architecture)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage Guide](#usage-guide)
  - [1. Launching the GUI](#1-launching-the-gui)
  - [2. User Authentication](#2-user-authentication)
  - [3. Key Pair Generation & Management](#3-key-pair-generation--management)
  - [4. Encrypting Data](#4-encrypting-data)
  - [5. Decrypting Data](#5-decrypting-data)
  - [6. Command-Line Scripts (CLI)](#6-command-line-scripts-cli)
- [Database & Auditing](#database--auditing)
- [Security Disclaimer](#security-disclaimer)

---

## 🛡️ Overview

This project provides end-to-end cryptographic protection for sensitive message text and arbitrary files. 

Pure asymmetric RSA encryption is mathematically constrained to small data payloads (smaller than the key size minus padding). To overcome payload size limitations while preserving asymmetric security, this system utilizes a **Hybrid Cryptographic Architecture**:
1. High-speed symmetric encryption (**Fernet / AES 128-bit CBC with HMAC-SHA256**) encrypts the message payload.
2. Robust asymmetric encryption (**RSA 2048-bit with OAEP SHA-256 padding**) encrypts the temporary symmetric session key.

---

## ✨ Key Features

- ✅ **Hybrid Cryptography**: Combines speed (AES/Fernet) with key distribution security (RSA 2048-bit).
- ✅ **Dark-Theme GUI**: Built with Python Tkinter featuring custom modern components, visual process flow diagrams, and real-time activity consoles.
- ✅ **User Authentication & RBAC**: Integrated SQLite database supporting account creation, password hashing with salt, and user/admin role access.
- ✅ **Text & File Encryption**: Supports both raw text input and arbitrary binary file formats, saving encrypted output as `.enc` files.
- ✅ **RSA Key Generation**: Built-in 2048-bit RSA Public/Private key generator with instant file export (`.key` / `.pem`).
- ✅ **Strict Key Pair Validation**: Validates mathematical correspondence between Public and Private keys using digital signature verification before performing cryptographic operations.
- ✅ **Ciphertext & Base64 Preview**: Visual inspection of encrypted outputs and encoded data payloads.
- ✅ **CLI & Scriptable Modules**: Programmatic access via `crypto_engine.py` or legacy CLI helper scripts (`createKeys.py`, `encryptData.py`, `decryptData.py`).

---

## ⚙️ How It Works

### Encryption Workflow
1. **Session Key Generation**: A random 256-bit symmetric key (`Fernet`) is generated for the current payload.
2. **Payload Encryption**: The plaintext message or file binary is encrypted using Fernet (AES-CBC + HMAC-SHA256).
3. **Key Encapsulation**: The symmetric session key is encrypted with the recipient's **RSA Public Key** (using RSA-OAEP).
4. **Package Assembly**: The 4-byte key length header, encrypted symmetric key, and encrypted payload are combined into a `.enc` binary package.

### Decryption Workflow
1. **Package Disassembly**: The app parses the `.enc` payload, extracting the header, encrypted session key, and ciphertext payload.
2. **Session Key Decryption**: The recipient's **RSA Private Key** decrypts the encrypted session key.
3. **Payload Decryption**: The recovered symmetric key decrypts the ciphertext payload back into the original plaintext text or file binary.

```
[ Plaintext / File ] ───▶ ( Fernet AES Encrypt ) ───▶ [ Ciphertext ] ───┐
                                  ▲                                     │
                                  │ (Symmetric Key)                     ▼
                      [ RSA Public Key Encrypt ] ───▶ [ Encrypted Key ] ──┴─▶ [.enc File]
```

---

## 📋 Prerequisites

- **Python**: Version 3.8 or higher
- **Required Libraries**:
  - `cryptography`
  - `rsa`
  - `tkinter` (Included in standard Python distributions on Linux/Windows/macOS)

---

## 🚀 Installation

1. **Clone the Repository**
   ```bash
   git clone https://github.com/your-username/your-repo-name.git
   cd your-repo-name
   ```

2. **Set Up Virtual Environment (Recommended)**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

---

## 🕹️ Usage Guide

### 1. Launching the GUI
Start the main application GUI by running:
```bash
python main.py
```

### 2. User Authentication
- On startup, the application opens a secure Login screen.
- Log in with existing credentials or register a new user account.
- User accounts and password hashes are saved in `database/app.db`.

### 3. Key Pair Generation & Management
- Navigate to the **Keys** section inside the application interface.
- Click **Generate Keypair** to create a new 2048-bit RSA key pair.
- Save your **Public Key** (`publicKey.key`) and **Private Key** (`privateKey.key`).
- Use the **Validate Key Pair** option to confirm key compatibility.

### 4. Encrypting Data
1. Load or paste the recipient's **Public Key**.
2. Select **Text Input** mode or browse for a **File**.
3. Click **Start Encryption**.
4. Preview the generated Base64 ciphertext and save the resulting file with a `.enc` extension.

### 5. Decrypting Data
1. Load your **Private Key**.
2. Select an encrypted `.enc` file or paste ciphertext.
3. Click **Start Decryption**.
4. The system validates the key, decrypts the content, and allows saving the restored text or original file format.

### 6. Command-Line Scripts (CLI)
Alternatively, run the standalone command-line utilities:
- **Generate Keys**: `python createKeys.py`
- **Encrypt Data**: `python encryptData.py`
- **Decrypt Data**: `python decryptData.py`

---

## 🗄️ Database & Auditing

The system maintains an SQLite database at `database/app.db`:
- **Users Table**: Stores usernames, salt-hashed passwords, and user roles (`admin` / `user`).
- **Audit Logs Table**: Logs user activity, encryption/decryption events, timestamped system logs, and key generation actions.

---

## ⚠️ Security Disclaimer

- **Private Key Confidentiality**: Never share your Private Key (`privateKey.key`). Anyone with access to your private key can decrypt messages intended for you.
- **Key Loss Warning**: If you lose your Private Key, encrypted data cannot be recovered.
- **Educational & Production Use**: Built adhering to cryptography best practices using standard cryptographic libraries (`cryptography.hazmat`). Always ensure secure key storage in production environments.
