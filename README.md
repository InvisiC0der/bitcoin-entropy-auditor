# Bitcoin Entropy Auditor 

### A Cyber Security Tool for Bitcoin Wallets

**Author:** Durga Prasath  
**Domain:** Cyber Security & Blockchain Development  

---

##  Project Overview
In the world of Bitcoin, "randomness" (entropy) is the only thing protecting your funds. If a private key is generated from a weak source (like a simple password), it can be cracked in milliseconds.

I built this **Entropy Auditor** to analyze the cryptographic strength of potential wallet passphrases. It combines **Shannon Entropy** mathematics with standard Bitcoin protocols (**SHA-256**, **RIPEMD-160**, **SECP256k1**) to determine if a wallet is safe to use.

##  Features
* **Entropy Scoring:** Calculates the bit-level randomness of any input.
* **Vulnerability Detection:** Instantly flags "Weak" vs "Strong" passphrases based on entropy bits.
* **Full Key Derivation:** Generates valid **Private Keys** (Hex) and **Bitcoin Addresses** (Base58Check) to demonstrate protocol understanding.
* **Interactive CLI:** A command-line interface that allows users to audit multiple passwords in real-time.

##  Technical Stack
* **Language:** Python 3.x
* **Cryptography:** `ecdsa` (Elliptic Curve), `hashlib` (SHA-256)
* **Encoding:** `base58` (Address formatting)

##  How to Run locally
1.  **Clone the repository**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/bitcoin-entropy-auditor.git](https://github.com/YOUR_USERNAME/bitcoin-entropy-auditor.git)
    cd bitcoin-entropy-auditor
    ```

2.  **Install dependencies**
    ```bash
    pip install ecdsa base58
    ```

3.  **Run the Tool**
    ```bash
    python entropy_auditor.py
    ```

## Usage Example
* **Input:** `password123`
* **Result:**  **CRITICAL VULNERABILITY** (Low Entropy)
* **Input:** `Tr0ub4dor&3Satoshis_Correct-Horse-Battery`
* **Result:**  **SECURE** (High Entropy)

---
*Disclaimer: This tool is for educational and auditing purposes only.*
