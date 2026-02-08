#!/usr/bin/env python3

import hashlib
import base64
import re
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding

def build_key_v1():
    APOGEE = "42164"
    PERIGEE = "35786"
    INCLINATION = "0.0"
    FIBONACCI_14 = "377"
    key_material = f"{APOGEE}_{PERIGEE}_{INCLINATION}_{FIBONACCI_14}"
    return hashlib.sha256(key_material.encode()).digest(), key_material

def build_key_v2():
    APOGEE = "42164"
    PERIGEE = "35786"
    INCLINATION = "0.0"
    FIBONACCI_16 = "987"
    key_material = f"{APOGEE}_{PERIGEE}_{INCLINATION}_{FIBONACCI_16}"
    return hashlib.sha256(key_material.encode()).digest(), key_material

def build_key_v3():
    APOGEE = "42164"
    PERIGEE = "35786"
    INCLINATION = "0.0"
    FIBONACCI_18 = "2584"
    key_material = f"{APOGEE}_{PERIGEE}_{INCLINATION}_{FIBONACCI_18}"
    return hashlib.sha256(key_material.encode()).digest(), key_material

def build_key_v4():
    APOGEE = "42164"
    PERIGEE = "35786"
    INCLINATION = "0.0"
    FIBONACCI_15 = "610"
    key_material = f"{APOGEE}_{PERIGEE}_{INCLINATION}_{FIBONACCI_15}"
    return hashlib.sha256(key_material.encode()).digest(), key_material

def build_key_v5():
    APOGEE = "42164"
    PERIGEE = "35786"
    INCLINATION = "0.0"
    FIBONACCI_19 = "4181"
    key_material = f"{APOGEE}_{PERIGEE}_{INCLINATION}_{FIBONACCI_19}"
    return hashlib.sha256(key_material.encode()).digest(), key_material

def build_key_v6():
    APOGEE = "42164"
    PERIGEE = "35786"
    INCLINATION = "0.1"
    FIBONACCI_17 = "1597"
    key_material = f"{APOGEE}_{PERIGEE}_{INCLINATION}_{FIBONACCI_17}"
    return hashlib.sha256(key_material.encode()).digest(), key_material

def build_key_v7():
    APOGEE = "42165"
    PERIGEE = "35786"
    INCLINATION = "0.0"
    FIBONACCI_17 = "1597"
    key_material = f"{APOGEE}_{PERIGEE}_{INCLINATION}_{FIBONACCI_17}"
    return hashlib.sha256(key_material.encode()).digest(), key_material

def build_key_v8():
    APOGEE = "42164"
    PERIGEE = "35787"
    INCLINATION = "0.0"
    FIBONACCI_17 = "1597"
    key_material = f"{APOGEE}_{PERIGEE}_{INCLINATION}_{FIBONACCI_17}"
    return hashlib.sha256(key_material.encode()).digest(), key_material

def build_key_v9():
    APOGEE = "42164"
    PERIGEE = "35786"
    INCLINATION = "0.0"
    FIBONACCI_17 = "1597"
    key_material = f"{PERIGEE}_{APOGEE}_{INCLINATION}_{FIBONACCI_17}"
    return hashlib.sha256(key_material.encode()).digest(), key_material

def build_key_v10():
    APOGEE = "42164"
    PERIGEE = "35786"
    INCLINATION = "0.0"
    FIBONACCI_17 = "1597"
    key_material = f"{APOGEE}_{INCLINATION}_{PERIGEE}_{FIBONACCI_17}"
    return hashlib.sha256(key_material.encode()).digest(), key_material

def build_key_v11():
    APOGEE = "42164"
    PERIGEE = "35786"
    INCLINATION = "0.0"
    FIBONACCI_17 = "1597"
    key_material = f"{APOGEE}_{PERIGEE}_{FIBONACCI_17}_{INCLINATION}"
    return hashlib.sha256(key_material.encode()).digest(), key_material

def build_key_v12():
    APOGEE = "42164"
    PERIGEE = "35786"
    INCLINATION = "0.0"
    FIBONACCI_17 = "1597"
    key_material = f"{APOGEE}_{PERIGEE}_{INCLINATION}_{FIBONACCI_17}"
    return hashlib.md5(key_material.encode()).digest() + hashlib.md5(key_material.encode()).digest(), key_material

def build_key_v13():
    APOGEE = "42164"
    PERIGEE = "35786"
    INCLINATION = "0.0"
    FIBONACCI_17 = "1597"
    key_material = f"{APOGEE}-{PERIGEE}-{INCLINATION}-{FIBONACCI_17}"
    return hashlib.sha256(key_material.encode()).digest(), key_material

def build_key_v14():
    APOGEE = "42164"
    PERIGEE = "35786"
    INCLINATION = "0.0"
    FIBONACCI_17 = "1597"
    key_material = f"{APOGEE}{PERIGEE}{INCLINATION}{FIBONACCI_17}"
    return hashlib.sha256(key_material.encode()).digest(), key_material

def build_key_v15():
    APOGEE = "42164"
    PERIGEE = "35786"
    INCLINATION = "0"
    FIBONACCI_17 = "1597"
    key_material = f"{APOGEE}_{PERIGEE}_{INCLINATION}_{FIBONACCI_17}"
    return hashlib.sha256(key_material.encode()).digest(), key_material

def build_key_v16():
    APOGEE = "42164"
    PERIGEE = "35786"
    INCLINATION = "0.0"
    FIBONACCI_17 = "1597"
    key_material = f"{FIBONACCI_17}_{APOGEE}_{PERIGEE}_{INCLINATION}"
    return hashlib.sha256(key_material.encode()).digest(), key_material

def build_key_v17():
    APOGEE = "42164"
    PERIGEE = "35786"
    INCLINATION = "0.0"
    FIBONACCI_20 = "6765"
    key_material = f"{APOGEE}_{PERIGEE}_{INCLINATION}_{FIBONACCI_20}"
    return hashlib.sha256(key_material.encode()).digest(), key_material

def build_key_v18():
    APOGEE = "42164"
    PERIGEE = "35786"
    INCLINATION = "0.0"
    FIBONACCI_17 = "1597"
    key_material = f"{APOGEE}_{PERIGEE}_{INCLINATION}_{FIBONACCI_17}"
    return hashlib.sha256(key_material.encode()).digest(), key_material

def build_key_v19():
    APOGEE = "42164"
    PERIGEE = "35786"
    INCLINATION = "0.0"
    FIBONACCI_17 = "1597"
    key_material = f"{APOGEE}_{PERIGEE}_{INCLINATION}_{FIBONACCI_17}"
    return hashlib.sha512(key_material.encode()).digest()[:32], key_material

def build_key_v20():
    APOGEE = "42164"
    PERIGEE = "35786"
    INCLINATION = "0.00"
    FIBONACCI_17 = "1597"
    key_material = f"{APOGEE}_{PERIGEE}_{INCLINATION}_{FIBONACCI_17}"
    return hashlib.sha256(key_material.encode()).digest(), key_material

def build_key_v21():
    APOGEE = "42164"
    PERIGEE = "35786"
    INCLINATION = "0.0"
    FIBONACCI_13 = "233"
    key_material = f"{APOGEE}_{PERIGEE}_{INCLINATION}_{FIBONACCI_13}"
    return hashlib.sha256(key_material.encode()).digest(), key_material

def build_key_v22():
    APOGEE = "42164"
    PERIGEE = "35786"
    INCLINATION = "0.0"
    FIBONACCI_17 = "1597"
    key_material = f"{APOGEE}_{PERIGEE}_{INCLINATION}_{FIBONACCI_17}"
    return hashlib.sha256((key_material + "salt").encode()).digest(), key_material

def build_key_v23():
    APOGEE = "42163"
    PERIGEE = "35786"
    INCLINATION = "0.0"
    FIBONACCI_17 = "1597"
    key_material = f"{APOGEE}_{PERIGEE}_{INCLINATION}_{FIBONACCI_17}"
    return hashlib.sha256(key_material.encode()).digest(), key_material

def build_key_v24():
    APOGEE = "42164"
    PERIGEE = "35785"
    INCLINATION = "0.0"
    FIBONACCI_17 = "1597"
    key_material = f"{APOGEE}_{PERIGEE}_{INCLINATION}_{FIBONACCI_17}"
    return hashlib.sha256(key_material.encode()).digest(), key_material

def build_key_v25():
    APOGEE = "42164"
    PERIGEE = "35786"
    INCLINATION = "0.0"
    FIBONACCI_21 = "10946"
    key_material = f"{APOGEE}_{PERIGEE}_{INCLINATION}_{FIBONACCI_21}"
    return hashlib.sha256(key_material.encode()).digest(), key_material

def decrypt_aes_cbc_v1(encryption_key, iv, encrypted_blob):
    hashed_key = hashlib.sha256(encryption_key).digest()
    cipher = Cipher(
        algorithms.AES(hashed_key),
        modes.CBC(iv),
        backend=default_backend()
    )
    decryptor = cipher.decryptor()
    decrypted_padded = decryptor.update(encrypted_blob) + decryptor.finalize()
    unpadder = padding.PKCS7(128).unpadder()
    decrypted = unpadder.update(decrypted_padded) + unpadder.finalize()
    return decrypted.decode('utf-8')

def decrypt_aes_cbc_v2(encryption_key, iv, encrypted_blob):
    cipher = Cipher(
        algorithms.AES(encryption_key),
        modes.CBC(iv),
        backend=default_backend()
    )
    decryptor = cipher.decryptor()
    decrypted_padded = decryptor.update(encrypted_blob) + decryptor.finalize()
    unpadder = padding.PKCS7(128).unpadder()
    decrypted = unpadder.update(decrypted_padded) + unpadder.finalize()
    return decrypted.decode('utf-8', errors='ignore')

def decrypt_aes_cbc_v3(encryption_key, iv, encrypted_blob):
    cipher = Cipher(
        algorithms.AES(encryption_key),
        modes.ECB(),
        backend=default_backend()
    )
    decryptor = cipher.decryptor()
    decrypted_padded = decryptor.update(encrypted_blob) + decryptor.finalize()
    unpadder = padding.PKCS7(128).unpadder()
    decrypted = unpadder.update(decrypted_padded) + unpadder.finalize()
    return decrypted.decode('utf-8')

def decrypt_aes_cbc_v4(encryption_key, iv, encrypted_blob):
    cipher = Cipher(
        algorithms.AES(encryption_key),
        modes.CBC(iv),
        backend=default_backend()
    )
    decryptor = cipher.decryptor()
    decrypted = decryptor.update(encrypted_blob) + decryptor.finalize()
    return decrypted.decode('utf-8')

def decrypt_aes_cbc_v5(encryption_key, iv, encrypted_blob):
    cipher = Cipher(
        algorithms.AES(encryption_key),
        modes.CBC(iv),
        backend=default_backend()
    )
    decryptor = cipher.decryptor()
    decrypted_padded = decryptor.update(encrypted_blob) + decryptor.finalize()
    unpadder = padding.PKCS7(256).unpadder()
    decrypted = unpadder.update(decrypted_padded) + unpadder.finalize()
    return decrypted.decode('utf-8')

def decrypt_aes_cbc_v6(encryption_key, iv, encrypted_blob):
    cipher = Cipher(
        algorithms.AES(encryption_key),
        modes.CFB(iv),
        backend=default_backend()
    )
    decryptor = cipher.decryptor()
    decrypted = decryptor.update(encrypted_blob) + decryptor.finalize()
    return decrypted.decode('utf-8')

def decrypt_aes_cbc_v7(encryption_key, iv, encrypted_blob):
    cipher = Cipher(
        algorithms.AES(encryption_key),
        modes.OFB(iv),
        backend=default_backend()
    )
    decryptor = cipher.decryptor()
    decrypted = decryptor.update(encrypted_blob) + decryptor.finalize()
    return decrypted.decode('utf-8')

def decrypt_aes_cbc_v8(encryption_key, iv, encrypted_blob):
    cipher = Cipher(
        algorithms.AES(encryption_key),
        modes.CTR(iv[:16]),
        backend=default_backend()
    )
    decryptor = cipher.decryptor()
    decrypted = decryptor.update(encrypted_blob) + decryptor.finalize()
    return decrypted.decode('utf-8')

def decrypt_aes_cbc_v9(encryption_key, iv, encrypted_blob):
    cipher = Cipher(
        algorithms.AES(encryption_key[:16]),
        modes.CBC(iv),
        backend=default_backend()
    )
    decryptor = cipher.decryptor()
    decrypted_padded = decryptor.update(encrypted_blob) + decryptor.finalize()
    unpadder = padding.PKCS7(128).unpadder()
    decrypted = unpadder.update(decrypted_padded) + unpadder.finalize()
    return decrypted.decode('utf-8')

def decrypt_aes_cbc_v10(encryption_key, iv, encrypted_blob):
    cipher = Cipher(
        algorithms.AES(encryption_key),
        modes.CBC(iv),
        backend=default_backend()
    )
    decryptor = cipher.decryptor()
    decrypted_padded = decryptor.update(encrypted_blob) + decryptor.finalize()
    unpadder = padding.PKCS7(64).unpadder()
    decrypted = unpadder.update(decrypted_padded) + unpadder.finalize()
    return decrypted.decode('utf-8')

def decrypt_aes_cbc_v11(encryption_key, iv, encrypted_blob):
    reversed_key = encryption_key[::-1]
    cipher = Cipher(
        algorithms.AES(reversed_key),
        modes.CBC(iv),
        backend=default_backend()
    )
    decryptor = cipher.decryptor()
    decrypted_padded = decryptor.update(encrypted_blob) + decryptor.finalize()
    unpadder = padding.PKCS7(128).unpadder()
    decrypted = unpadder.update(decrypted_padded) + unpadder.finalize()
    return decrypted.decode('utf-8')

def decrypt_aes_cbc_v12(encryption_key, iv, encrypted_blob):
    reversed_iv = iv[::-1]
    cipher = Cipher(
        algorithms.AES(encryption_key),
        modes.CBC(reversed_iv),
        backend=default_backend()
    )
    decryptor = cipher.decryptor()
    decrypted_padded = decryptor.update(encrypted_blob) + decryptor.finalize()
    unpadder = padding.PKCS7(128).unpadder()
    decrypted = unpadder.update(decrypted_padded) + unpadder.finalize()
    return decrypted.decode('utf-8')

def decrypt_aes_cbc_v13(encryption_key, iv, encrypted_blob):
    xored_key = bytes([b ^ 0xFF for b in encryption_key])
    cipher = Cipher(
        algorithms.AES(xored_key),
        modes.CBC(iv),
        backend=default_backend()
    )
    decryptor = cipher.decryptor()
    decrypted_padded = decryptor.update(encrypted_blob) + decryptor.finalize()
    unpadder = padding.PKCS7(128).unpadder()
    decrypted = unpadder.update(decrypted_padded) + unpadder.finalize()
    return decrypted.decode('utf-8')

def decrypt_aes_cbc_v14(encryption_key, iv, encrypted_blob):
    cipher = Cipher(
        algorithms.AES(encryption_key),
        modes.CBC(iv),
        backend=default_backend()
    )
    decryptor = cipher.decryptor()
    decrypted_padded = decryptor.update(encrypted_blob) + decryptor.finalize()
    unpadder = padding.ANSIX923(128).unpadder()
    decrypted = unpadder.update(decrypted_padded) + unpadder.finalize()
    return decrypted.decode('utf-8')

def decrypt_aes_cbc_v15(encryption_key, iv, encrypted_blob):
    cipher = Cipher(
        algorithms.AES(encryption_key),
        modes.CBC(bytes(16)),
        backend=default_backend()
    )
    decryptor = cipher.decryptor()
    decrypted_padded = decryptor.update(encrypted_blob) + decryptor.finalize()
    unpadder = padding.PKCS7(128).unpadder()
    decrypted = unpadder.update(decrypted_padded) + unpadder.finalize()
    return decrypted.decode('utf-8')

def decrypt_aes_cbc_v16(encryption_key, iv, encrypted_blob):
    shifted_key = encryption_key[1:] + encryption_key[:1]
    cipher = Cipher(
        algorithms.AES(shifted_key),
        modes.CBC(iv),
        backend=default_backend()
    )
    decryptor = cipher.decryptor()
    decrypted_padded = decryptor.update(encrypted_blob) + decryptor.finalize()
    unpadder = padding.PKCS7(128).unpadder()
    decrypted = unpadder.update(decrypted_padded) + unpadder.finalize()
    return decrypted.decode('utf-8')

def decrypt_aes_cbc_v17(encryption_key, iv, encrypted_blob):
    modified_key = bytes([b + 1 for b in encryption_key])
    cipher = Cipher(
        algorithms.AES(modified_key),
        modes.CBC(iv),
        backend=default_backend()
    )
    decryptor = cipher.decryptor()
    decrypted_padded = decryptor.update(encrypted_blob) + decryptor.finalize()
    unpadder = padding.PKCS7(128).unpadder()
    decrypted = unpadder.update(decrypted_padded) + unpadder.finalize()
    return decrypted.decode('utf-8')

def decrypt_aes_cbc_v18(encryption_key, iv, encrypted_blob):
    modified_iv = bytes([b + 1 for b in iv])
    cipher = Cipher(
        algorithms.AES(encryption_key),
        modes.CBC(modified_iv),
        backend=default_backend()
    )
    decryptor = cipher.decryptor()
    decrypted_padded = decryptor.update(encrypted_blob) + decryptor.finalize()
    unpadder = padding.PKCS7(128).unpadder()
    decrypted = unpadder.update(decrypted_padded) + unpadder.finalize()
    return decrypted.decode('utf-8')

def decrypt_aes_cbc_v19(encryption_key, iv, encrypted_blob):
    cipher = Cipher(
        algorithms.AES(encryption_key),
        modes.CBC(iv),
        backend=default_backend()
    )
    decryptor = cipher.decryptor()
    decrypted_padded = decryptor.update(encrypted_blob) + decryptor.finalize()
    decrypted = decrypted_padded[:-decrypted_padded[-1]]
    return decrypted.decode('utf-8')

def decrypt_aes_cbc_v20(encryption_key, iv, encrypted_blob):
    double_key = (encryption_key + encryption_key)[:32]
    cipher = Cipher(
        algorithms.AES(double_key),
        modes.CBC(iv),
        backend=default_backend()
    )
    decryptor = cipher.decryptor()
    decrypted_padded = decryptor.update(encrypted_blob) + decryptor.finalize()
    unpadder = padding.PKCS7(128).unpadder()
    decrypted = unpadder.update(decrypted_padded) + unpadder.finalize()
    return decrypted.decode('utf-8')

def decrypt_aes_cbc_v21(encryption_key, iv, encrypted_blob):
    mixed_key = bytes([encryption_key[i] ^ iv[i % 16] for i in range(32)])
    cipher = Cipher(
        algorithms.AES(mixed_key),
        modes.CBC(iv),
        backend=default_backend()
    )
    decryptor = cipher.decryptor()
    decrypted_padded = decryptor.update(encrypted_blob) + decryptor.finalize()
    unpadder = padding.PKCS7(128).unpadder()
    decrypted = unpadder.update(decrypted_padded) + unpadder.finalize()
    return decrypted.decode('utf-8')

def decrypt_aes_cbc_v22(encryption_key, iv, encrypted_blob):
    cipher = Cipher(
        algorithms.AES(encryption_key),
        modes.CBC(iv),
        backend=default_backend()
    )
    decryptor = cipher.decryptor()
    decrypted_padded = decryptor.update(encrypted_blob[::-1]) + decryptor.finalize()
    unpadder = padding.PKCS7(128).unpadder()
    decrypted = unpadder.update(decrypted_padded) + unpadder.finalize()
    return decrypted.decode('utf-8')

def decrypt_aes_cbc_v23(encryption_key, iv, encrypted_blob):
    cipher = Cipher(
        algorithms.AES(encryption_key),
        modes.CBC(iv),
        backend=default_backend()
    )
    decryptor = cipher.decryptor()
    decrypted_padded = decryptor.update(encrypted_blob) + decryptor.finalize()
    unpadder = padding.PKCS7(128).unpadder()
    decrypted = unpadder.update(decrypted_padded) + unpadder.finalize()
    return decrypted.decode('utf-8')

def decrypt_aes_cbc_v24(encryption_key, iv, encrypted_blob):
    cipher = Cipher(
        algorithms.AES(encryption_key),
        modes.CBC(iv),
        backend=default_backend()
    )
    decryptor = cipher.decryptor()
    decrypted_padded = decryptor.update(encrypted_blob) + decryptor.finalize()
    decrypted = decrypted_padded[:-(decrypted_padded[-1] + 1)]
    return decrypted.decode('utf-8')

def decrypt_aes_cbc_v25(encryption_key, iv, encrypted_blob):
    swapped_key = encryption_key[16:] + encryption_key[:16]
    cipher = Cipher(
        algorithms.AES(swapped_key),
        modes.CBC(iv),
        backend=default_backend()
    )
    decryptor = cipher.decryptor()
    decrypted_padded = decryptor.update(encrypted_blob) + decryptor.finalize()
    unpadder = padding.PKCS7(128).unpadder()
    decrypted = unpadder.update(decrypted_padded) + unpadder.finalize()
    return decrypted.decode('utf-8')

def parse_payload_v1(data):
    payload_text = data.decode('utf-8', errors='ignore')
    iv_match = re.search(r'INIT_VECTOR: ([A-Za-z0-9+/=]+)', payload_text)
    blob_match = re.search(r'ENCRYPTED_BLOB: ([A-Za-z0-9+/=]+)', payload_text)
    if not iv_match or not blob_match:
        return None, None
    iv = base64.b64decode(iv_match.group(1))
    encrypted_blob = base64.b64decode(blob_match.group(1))
    return iv, encrypted_blob

def parse_payload_v2(data):
    payload_text = data.decode('utf-8', errors='ignore')
    iv_match = re.search(r'IV:([A-Za-z0-9+/=]+)', payload_text)
    blob_match = re.search(r'ENCRYPTED_BLOB:([A-Za-z0-9+/=]+)', payload_text)
    if not iv_match or not blob_match:
        return None, None
    iv = base64.b64decode(iv_match.group(1))
    encrypted_blob = base64.b64decode(blob_match.group(1))
    return iv, encrypted_blob

def parse_payload_v3(data):
    payload_text = data.decode('utf-8', errors='ignore')
    iv_match = re.search(r'iv: ([A-Za-z0-9+/=]+)', payload_text, re.IGNORECASE)
    blob_match = re.search(r'encrypted_blob: ([A-Za-z0-9+/=]+)', payload_text, re.IGNORECASE)
    if not iv_match or not blob_match:
        return None, None
    iv = base64.b64decode(iv_match.group(1))
    encrypted_blob = base64.b64decode(blob_match.group(1))
    return iv, encrypted_blob

def parse_payload_v4(data):
    payload_text = data.decode('utf-8', errors='ignore')
    iv_match = re.search(r'IV: ([A-Za-z0-9+/=]+)', payload_text)
    blob_match = re.search(r'BLOB: ([A-Za-z0-9+/=]+)', payload_text)
    if not iv_match or not blob_match:
        return None, None
    iv = base64.b64decode(iv_match.group(1))
    encrypted_blob = base64.b64decode(blob_match.group(1))
    return iv, encrypted_blob

def parse_payload_v5(data):
    payload_text = data.decode('utf-8', errors='ignore')
    iv_match = re.search(r'INIT_VECTOR: ([A-Za-z0-9+/=]+)', payload_text)
    blob_match = re.search(r'ENCRYPTED_BLOB: ([A-Za-z0-9+/=]+)', payload_text)
    if not iv_match or not blob_match:
        return None, None
    iv = base64.b64decode(iv_match.group(1))
    encrypted_blob = base64.b64decode(blob_match.group(1))
    return iv, encrypted_blob

def parse_payload_v6(data):
    payload_text = data.decode('latin-1', errors='ignore')
    iv_match = re.search(r'IV: ([A-Za-z0-9+/=]+)', payload_text)
    blob_match = re.search(r'ENCRYPTED_BLOB: ([A-Za-z0-9+/=]+)', payload_text)
    if not iv_match or not blob_match:
        return None, None
    iv = base64.b64decode(iv_match.group(1))
    encrypted_blob = base64.b64decode(blob_match.group(1))
    return iv, encrypted_blob

def parse_payload_v7(data):
    payload_text = data.decode('utf-8', errors='ignore')
    parts = payload_text.split('\n')
    iv = None
    encrypted_blob = None
    for part in parts:
        if 'IV:' in part:
            iv = base64.b64decode(part.split('IV:')[1].strip())
        if 'ENCRYPTED_BLOB:' in part:
            encrypted_blob = base64.b64decode(part.split('ENCRYPTED_BLOB:')[1].strip())
    return iv, encrypted_blob

def parse_payload_v8(data):
    payload_text = data.decode('utf-8', errors='ignore')
    iv_match = re.search(r'IV: ([A-Za-z0-9+/=]+)', payload_text)
    blob_match = re.search(r'ENCRYPTED_BLOB: ([A-Za-z0-9+/=]+)', payload_text)
    if not iv_match or not blob_match:
        return None, None
    iv = base64.standard_b64decode(iv_match.group(1))
    encrypted_blob = base64.standard_b64decode(blob_match.group(1))
    return iv, encrypted_blob

def parse_payload_v9(data):
    payload_text = data.decode('utf-8', errors='ignore')
    iv_match = re.search(r'IV: ([A-Za-z0-9+/=]+)', payload_text)
    blob_match = re.search(r'ENCRYPTED_BLOB: ([A-Za-z0-9+/=]+)', payload_text)
    if not iv_match or not blob_match:
        return None, None
    iv = base64.urlsafe_b64decode(iv_match.group(1) + '==')
    encrypted_blob = base64.urlsafe_b64decode(blob_match.group(1) + '==')
    return iv, encrypted_blob

def parse_payload_v10(data):
    payload_text = data.decode('utf-8', errors='ignore')
    iv_match = re.search(r'IV:\s*([A-Za-z0-9+/=]+)', payload_text)
    blob_match = re.search(r'ENCRYPTED_BLOB:\s*([A-Za-z0-9+/=]+)', payload_text)
    if not iv_match or not blob_match:
        return None, None
    iv = base64.b64decode(iv_match.group(1))
    encrypted_blob = base64.b64decode(blob_match.group(1))
    return iv, encrypted_blob

def parse_payload_v11(data):
    payload_text = data.decode('utf-8', errors='replace')
    iv_match = re.search(r'IV: ([A-Za-z0-9+/=]+)', payload_text)
    blob_match = re.search(r'ENCRYPTED_BLOB: ([A-Za-z0-9+/=]+)', payload_text)
    if not iv_match or not blob_match:
        return None, None
    iv = base64.b64decode(iv_match.group(1))
    encrypted_blob = base64.b64decode(blob_match.group(1))
    return iv, encrypted_blob

def parse_payload_v12(data):
    payload_text = data.decode('ascii', errors='ignore')
    iv_match = re.search(r'IV: ([A-Za-z0-9+/=]+)', payload_text)
    blob_match = re.search(r'ENCRYPTED_BLOB: ([A-Za-z0-9+/=]+)', payload_text)
    if not iv_match or not blob_match:
        return None, None
    iv = base64.b64decode(iv_match.group(1))
    encrypted_blob = base64.b64decode(blob_match.group(1))
    return iv, encrypted_blob

def parse_payload_v13(data):
    payload_text = data.decode('utf-8', errors='ignore')
    lines = payload_text.split('\n')
    iv_str = None
    blob_str = None
    for line in lines:
        if line.startswith('IV:'):
            iv_str = line.split(':', 1)[1].strip()
        if line.startswith('ENCRYPTED_BLOB:'):
            blob_str = line.split(':', 1)[1].strip()
    if not iv_str or not blob_str:
        return None, None
    iv = base64.b64decode(iv_str)
    encrypted_blob = base64.b64decode(blob_str)
    return iv, encrypted_blob

def parse_payload_v14(data):
    payload_text = data.decode('utf-8', errors='ignore')
    iv_match = re.findall(r'IV: ([A-Za-z0-9+/=]+)', payload_text)
    blob_match = re.findall(r'ENCRYPTED_BLOB: ([A-Za-z0-9+/=]+)', payload_text)
    if not iv_match or not blob_match:
        return None, None
    iv = base64.b64decode(iv_match[0])
    encrypted_blob = base64.b64decode(blob_match[0])
    return iv, encrypted_blob

def parse_payload_v15(data):
    payload_text = data.decode('utf-8', errors='ignore')
    iv_match = re.search(r'IV:\s+([A-Za-z0-9+/=]+)', payload_text)
    blob_match = re.search(r'ENCRYPTED_BLOB:\s+([A-Za-z0-9+/=]+)', payload_text)
    if not iv_match or not blob_match:
        return None, None
    iv = base64.b64decode(iv_match.group(1))
    encrypted_blob = base64.b64decode(blob_match.group(1))
    return iv, encrypted_blob

def parse_payload_v16(data):
    payload_text = data.hex()
    return None, None

def parse_payload_v17(data):
    payload_text = data.decode('utf-8', errors='ignore')
    iv_match = re.search(r'Vector: ([A-Za-z0-9+/=]+)', payload_text)
    blob_match = re.search(r'Data: ([A-Za-z0-9+/=]+)', payload_text)
    if not iv_match or not blob_match:
        return None, None
    iv = base64.b64decode(iv_match.group(1))
    encrypted_blob = base64.b64decode(blob_match.group(1))
    return iv, encrypted_blob

def parse_payload_v18(data):
    payload_text = data.decode('utf-8', errors='ignore')
    parts = re.split(r'\n\n', payload_text)
    iv = None
    encrypted_blob = None
    for part in parts:
        if 'IV:' in part:
            iv_match = re.search(r'([A-Za-z0-9+/=]+)', part)
            if iv_match:
                iv = base64.b64decode(iv_match.group(1))
        if 'ENCRYPTED_BLOB:' in part:
            blob_match = re.search(r'([A-Za-z0-9+/=]+)', part)
            if blob_match:
                encrypted_blob = base64.b64decode(blob_match.group(1))
    return iv, encrypted_blob

def parse_payload_v19(data):
    payload_text = data.decode('utf-8', errors='ignore').replace('\r\n', '\n')
    iv_match = re.search(r'IV: ([A-Za-z0-9+/=]+)', payload_text)
    blob_match = re.search(r'ENCRYPTED_BLOB: ([A-Za-z0-9+/=]+)', payload_text)
    if not iv_match or not blob_match:
        return None, None
    iv = base64.b64decode(iv_match.group(1))
    encrypted_blob = base64.b64decode(blob_match.group(1))
    return iv, encrypted_blob

def parse_payload_v20(data):
    payload_text = data.decode('utf-8', errors='ignore').strip()
    iv_match = re.search(r'IV: ([A-Za-z0-9+/=]+)', payload_text)
    blob_match = re.search(r'ENCRYPTED_BLOB: ([A-Za-z0-9+/=]+)', payload_text)
    if not iv_match or not blob_match:
        return None, None
    iv = base64.b64decode(iv_match.group(1).strip())
    encrypted_blob = base64.b64decode(blob_match.group(1).strip())
    return iv, encrypted_blob

def parse_payload_v21(data):
    try:
        payload_obj = eval(data.decode('utf-8'))
        iv = base64.b64decode(payload_obj['IV'])
        encrypted_blob = base64.b64decode(payload_obj['ENCRYPTED_BLOB'])
        return iv, encrypted_blob
    except:
        return None, None

def parse_payload_v22(data):
    import json
    try:
        payload_obj = json.loads(data.decode('utf-8'))
        iv = base64.b64decode(payload_obj['IV'])
        encrypted_blob = base64.b64decode(payload_obj['ENCRYPTED_BLOB'])
        return iv, encrypted_blob
    except:
        return None, None

def parse_payload_v23(data):
    payload_text = data.decode('utf-8', errors='ignore')
    iv_match = re.search(r'"IV":\s*"([A-Za-z0-9+/=]+)"', payload_text)
    blob_match = re.search(r'"ENCRYPTED_BLOB":\s*"([A-Za-z0-9+/=]+)"', payload_text)
    if not iv_match or not blob_match:
        return None, None
    iv = base64.b64decode(iv_match.group(1))
    encrypted_blob = base64.b64decode(blob_match.group(1))
    return iv, encrypted_blob

def parse_payload_v24(data):
    payload_text = data.decode('utf-8', errors='ignore')
    iv_match = re.search(r'<IV>([A-Za-z0-9+/=]+)</IV>', payload_text)
    blob_match = re.search(r'<ENCRYPTED_BLOB>([A-Za-z0-9+/=]+)</ENCRYPTED_BLOB>', payload_text)
    if not iv_match or not blob_match:
        return None, None
    iv = base64.b64decode(iv_match.group(1))
    encrypted_blob = base64.b64decode(blob_match.group(1))
    return iv, encrypted_blob

def parse_payload_v25(data):
    payload_text = data.decode('utf-8', errors='ignore')
    iv_match = re.search(r'IV=([A-Za-z0-9+/=]+)', payload_text)
    blob_match = re.search(r'ENCRYPTED_BLOB=([A-Za-z0-9+/=]+)', payload_text)
    if not iv_match or not blob_match:
        return None, None
    iv = base64.b64decode(iv_match.group(1))
    encrypted_blob = base64.b64decode(blob_match.group(1))
    return iv, encrypted_blob

print("[*] Step 3: Decryption")
print("="*60)

with open('extracted_payload.bin', 'rb') as f:
    data = f.read()

print("[+] Parsing encrypted payload structure...")

iv, encrypted_blob = parse_payload_v1(data)

if not iv or not encrypted_blob:
    print("[-] Could not parse IV or encrypted blob")
    print("[-] Payload preview:")
    print(data.decode('utf-8', errors='ignore')[:200])
    exit(1)

print(f"[+] IV found: {base64.b64encode(iv).decode()[:20]}...")
print(f"[+] Encrypted blob size: {len(encrypted_blob)} bytes")

print("\n[+] Building decryption key from orbital parameters...")
print("    (From emergency_protocol.pdf)")

encryption_key, key_material = build_key_v1()
print(f"[+] Key material: {key_material}")
print(f"[+] Encryption key (SHA-256): {encryption_key.hex()[:40]}...")

print("\n[+] Decrypting with AES-256-CBC...")

try:
    flag = decrypt_aes_cbc_v1(encryption_key, iv, encrypted_blob)
    
    print("\n" + "="*70)
    print(" " * 20 + "*** FLAG RECOVERED! ***")
    print("="*70)
    print()
    print(f"    {flag}")
    print()
    print("="*70)
    print("\n[+] Mission accomplished!")
    print("[+] The satellite's final message has been successfully recovered.")
    
except Exception as e:
    print(f"[-] Decryption failed: {e}")
    print("[-] Possible issues:")
    print("    - Wrong orbital parameters")
    print("    - Wrong Fibonacci number")
    print("    - Incorrect key format")
    print("\n[!] Double-check emergency_protocol.pdf for correct values")
