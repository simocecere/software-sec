# Controlled Ransomware Simulation

Academic cybersecurity project developed for a Software Security exam.  
The project simulates the behavior of ransomware in a controlled lab environment in order to study hybrid encryption, file exfiltration workflows, and recovery through a command-and-control style server.

> This repository is for educational and research purposes only. It must be executed only in isolated test environments and never on real user data or third-party systems.

## Overview

The project is composed of two main components:

- A Python client that simulates ransomware behavior by encrypting files in the current directory.
- A Flask server that receives victim metadata, encrypted key material, and encrypted files, then decrypts and stores the recovered files.

The simulation demonstrates how ransomware can combine symmetric and asymmetric cryptography to encrypt local files while protecting the AES key with the attacker's RSA public key.

## Features

- AES-256-CBC file encryption with PKCS#7 padding.
- RSA-OAEP encryption for AES key and IV exchange.
- Flask-based C2/recovery server.
- Host metadata collection.
- File upload and server-side decryption.
- Intermittent encryption mode for files larger than 4 MB.
- Custom binary file header for encryption mode detection.
- Secure deletion simulation through file zeroization.
- Ransom note generation.
- Test file generation for controlled experiments.

## Project Structure

```text
.
+-- savings/
|   +-- gen_files.py      # Generates a controlled test environment
|   +-- ransom.py         # Ransomware simulation client
|   +-- photo.jpg         # Sample file
|   +-- video.mp4         # Sample file
+-- server/
|   +-- server.py         # Flask recovery/C2 server
|   +-- rsa_priv.pem      # Demo RSA private key
|   +-- rsa_pub.pem       # Demo RSA public key
+-- test/
    +-- file1.txt         # Generated test file
    +-- file2.txt         # Generated test file
    +-- photo.jpg         # Generated sample file
    +-- video.mp4         # Generated sample file
    +-- ransom.py         # Copied simulation client
```

## Technologies

- Python
- Flask
- Requests
- Cryptography
- AES-256-CBC
- RSA-OAEP
- SHA-256

## How It Works

1. The client collects basic host information and sends it to the server.
2. A random AES key and IV are generated locally.
3. The AES key and IV are encrypted using the server RSA public key.
4. Files in the test directory are encrypted and saved with a custom extension.
5. Encrypted files are uploaded to the server.
6. The server decrypts the AES key and IV using its private RSA key.
7. Uploaded files are decrypted and stored in a directory associated with the client IP.

## Lab Usage

Install the required dependencies:

```bash
pip install flask requests cryptography
```

Start the recovery server:

```bash
cd server
python server.py
```

Generate a safe test environment:

```bash
python savings/gen_files.py
```

Run the simulation only inside the generated `test` directory:

```bash
cd test
python ransom.py
```

Before running the client, make sure the `BASE_URL` value in `ransom.py` points to the Flask server address used in your lab environment.

## Security Notes

- The included RSA keys are for demonstration only and must not be reused in real systems.
- The project intentionally models destructive behavior for educational analysis.
- Run the simulation only on disposable files inside an isolated directory or virtual machine.
- Do not execute the client in directories containing personal, important, or third-party data.

## Academic Context

This project was developed as part of a university Software Security course to explore ransomware mechanics, cryptographic workflows, and defensive recovery concepts in a controlled setting.
