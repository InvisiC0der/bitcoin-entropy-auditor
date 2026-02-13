import hashlib
import ecdsa
import binascii
import math
import base58

# ---------------------------------------------------------
# CONFIGURATION: Bitcoin Elliptic Curve
# ---------------------------------------------------------
curve = ecdsa.SECP256k1

def calculate_shannon_entropy(data):
    if not data: return 0
    entropy = 0
    for x in range(256):
        p_x = float(data.count(chr(x))) / len(data)
        if p_x > 0:
            entropy += - p_x * math.log(p_x, 2)
    return entropy

def ripemd160(x):
    # Python's hashlib fallback for Windows
    try:
        d = hashlib.new('ripemd160')
    except:
        # If system doesn't support ripemd160 directly, use a library or fallback
        # For this demo, we assume standard environment. 
        # If this errors, we can swap to hashlib.new('ripemd160', x)
        d = hashlib.new('ripemd160') 
    d.update(x)
    return d.digest()

def generate_bitcoin_address(public_key_bytes):
    # 1. SHA256
    sha256_bpk = hashlib.sha256(public_key_bytes).digest()
    # 2. RIPEMD160
    ripemd160_bpk = ripemd160(sha256_bpk)
    # 3. Add Network Byte (0x00 = Mainnet)
    network_byte = b'\x00' + ripemd160_bpk
    # 4. Checksum
    sha256_nb = hashlib.sha256(network_byte).digest()
    sha256_2_nb = hashlib.sha256(sha256_nb).digest()
    checksum = sha256_2_nb[:4]
    # 5. Base58
    binary_address = network_byte + checksum
    address = base58.b58encode(binary_address)
    return address.decode('utf-8')

def audit_passphrase(passphrase):
    print("\n" + "="*60)
    print(f"🛡️  SECURITY AUDIT REPORT")
    print("="*60)
    
    # Generate Keys
    private_key_bytes = hashlib.sha256(passphrase.encode('utf-8')).digest()
    private_key_hex = binascii.hexlify(private_key_bytes).decode('utf-8')
    
    sk = ecdsa.SigningKey.from_string(private_key_bytes, curve=curve)
    vk = sk.verifying_key
    public_key_bytes = b'\x04' + vk.to_string() 
    btc_address = generate_bitcoin_address(public_key_bytes)
    
    # Calculate Entropy
    entropy_score = calculate_shannon_entropy(passphrase)
    
    # Print Results
    print(f"📝 Input:              {passphrase}")
    print(f"🔑 Private Key (HEX):  {private_key_hex}")
    print(f"🌍 Bitcoin Address:    {btc_address}")
    print("-" * 60)
    print(f"📊 Entropy Score:      {entropy_score:.2f} bits per char")
    
    if len(passphrase) < 12 or entropy_score < 3.0:
        print("❌ VULNERABILITY DETECTED: [WEAK]")
        print("   -> Passphrase is too short or predictable.")
    else:
        print("✅ SECURITY STATUS: [STRONG]")
        print("   -> Good randomness detected.")
    print("="*60 + "\n")

# --- MAIN INTERACTIVE LOOP ---
if __name__ == "__main__":
    print("##################################################")
    print("#   BITCOIN KEY ENTROPY AUDITOR - v2.0           #")
    print("##################################################")
    
    while True:
        try:
            user_input = input("Enter a passphrase to audit (or 'q' to quit): ")
            if user_input.lower() == 'q':
                print("Exiting tool...")
                break
            
            audit_passphrase(user_input)
            
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"Error: {e}")