# 🛡️ SecNotes – Encrypted Note App

## A simple **secure note-taking app** that encrypts your notes end-to-end using AES encryption.  
Built with **React (frontend)** and **Flask (backend)** for clean separation of logic.

## ⚠️ Current Status – Boilerplate Only

This repository is **not yet functional** — it’s currently a **boilerplate setup**.  

---

## 🚀 Overview

SecNotes lets users:
- ✍️ Write and save personal notes securely.
- 🔒 Encrypt/decrypt notes with AES before sending to the backend.
- 🔐 Authenticate with simple JWT-based login.
- 📤 Share encrypted notes via local connection (WiFi, Bluetooth, etc.).
- 🧠 Decrypt notes only if you have the right key.

---

## 🧩 Tech Stack

| Layer | Technology | Description |
|-------|-------------|-------------|
| Frontend | React + Vite | Handles UI, encryption (AES), and API calls |
| Backend | Flask | Auth, note management, JWT, and AES verification |
| Database | SQLite | Simple local DB to store encrypted notes |
| Auth | JWT | Secure token-based authentication |
| Encryption | AES (via `pycryptodome` + `crypto-js`) | End-to-end data encryption |


Server starts at http://localhost:5000
rontend runs on http://localhost:5173

Encryption Logic

When a user writes a note:

Frontend encrypts it with AES using a secret key.

Sends the encrypted text to Flask.

Flask stores only the ciphertext in the DB.

When retrieving:

Flask sends ciphertext back.

Frontend decrypts it using the same key.

👉 Backend never sees plain text.

📨 Note Sharing (Concept)

When sending a note to another user:

The app encrypts it with a shared secret key.

The encrypted note is sent over Bluetooth/WiFi or copied manually.

The receiver uses the same key to decrypt locally.

Potential Add-ons:

QR code generation for encrypted note sharing.

Local P2P connection (WebRTC or socket-based).