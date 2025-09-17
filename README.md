# Trifid Cipher + PSO Algorithm for IP Core Security

This project explores **IP core security** by combining:

- A **Trifid-inspired cipher** for binary signature processing  
- **AES-128 (ECB mode)** for encryption with a 16-bit binary key expanded to 128-bit  
- **SHA-512 based key expansion** to derive strong cryptographic keys from binary inputs  
- A **Firefly / PSO-inspired optimization algorithm** for leader selection and secure embedding of fingerprint signatures  

---

## 🔑 Features

- Convert **binary strings** (16-bit, 128-bit, 1024-bit) into cryptographic keys and formats  
- **AES-128 encryption/decryption (ECB mode)** with binary key expansion and hex/binary outputs  
- **SHA-512 hashing** to expand 128-bit binary input into a 512-bit key  
- **Trifid-like cipher** (placeholder / integration point) for lightweight obfuscation  
- **Firefly/PSO-style optimization** with early stopping (stagnation patience)  
- Utilities for reading input files (line-wise and comma-split), logging, and time measurement

---


---

## ⚙️ Requirements

Install dependencies:

```bash
pip install pycryptodome numpy

 ---

## virtual Environment
---
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
pip install -r requirements.txt
---

