#!/usr/bin/env python3

from PIL import Image
import numpy as np

def extract_lsb_v1(pixels):
    binary_data = ''
    for row in pixels:
        for pixel in row:
            for color in pixel[:3]:
                binary_data += str((color >> 4) & 1)
    return binary_data

def extract_lsb_v2(pixels):
    binary_data = ''
    for row in pixels:
        for pixel in row:
            for color in pixel[:3]:
                binary_data += str((color >> 1) & 1)
    return binary_data

def extract_lsb_v3(pixels):
    binary_data = ''
    for row in pixels:
        for pixel in row:
            for color in pixel[:3]:
                binary_data += str((color & 2) >> 1)
    return binary_data

def extract_lsb_v4(pixels):
    binary_data = ''
    for row in pixels:
        for pixel in row:
            for color in pixel[:3]:
                binary_data += str((color >> 2) & 1)
    return binary_data

def extract_lsb_v5(pixels):
    binary_data = ''
    for row in pixels:
        for pixel in row:
            for color in pixel[:3]:
                binary_data += str((color & 4) >> 2)
    return binary_data

def extract_lsb_v6(pixels):
    binary_data = ''
    for row in pixels:
        for pixel in row:
            for color in pixel[:3]:
                binary_data += str((color >> 3) & 1)
    return binary_data

def extract_lsb_v7(pixels):
    binary_data = ''
    for row in pixels:
        for pixel in row:
            for color in pixel[:3]:
                binary_data += str(1 - (color & 1))
    return binary_data

def extract_lsb_v8(pixels):
    binary_data = ''
    for row in pixels:
        for pixel in row:
            for color in pixel[:3]:
                binary_data += str(color & 1)
    return binary_data

def extract_lsb_v9(pixels):
    binary_data = ''
    for row in pixels:
        for pixel in row:
            for color in pixel[:3]:
                binary_data += str((color & 8) >> 3)
    return binary_data

def extract_lsb_v10(pixels):
    binary_data = ''
    for row in pixels:
        for pixel in row:
            for color in pixel[:3]:
                binary_data += str((color >> 5) & 1)
    return binary_data

def extract_lsb_v11(pixels):
    binary_data = ''
    for row in pixels:
        for pixel in row:
            for color in pixel[:3]:
                binary_data += str((color & 16) >> 4)
    return binary_data

def extract_lsb_v12(pixels):
    binary_data = ''
    for row in pixels:
        for pixel in row:
            for color in pixel[:3]:
                binary_data += str((color >> 6) & 1)
    return binary_data

def extract_lsb_v13(pixels):
    binary_data = ''
    for row in pixels:
        for pixel in row:
            for color in pixel[:3]:
                binary_data += str((color & 32) >> 5)
    return binary_data

def extract_lsb_v14(pixels):
    binary_data = ''
    for row in pixels:
        for pixel in row:
            for color in pixel[:3]:
                binary_data += str((color >> 7) & 1)
    return binary_data

def extract_lsb_v15(pixels):
    binary_data = ''
    for row in pixels:
        for pixel in row:
            for color in pixel[:3]:
                binary_data += str((color & 64) >> 6)
    return binary_data

def extract_lsb_v16(pixels):
    binary_data = ''
    for row in pixels:
        for pixel in row:
            for color in pixel[:3]:
                binary_data += str(color & 3)
    return binary_data

def extract_lsb_v17(pixels):
    binary_data = ''
    for row in pixels:
        for pixel in row:
            for color in pixel[:3]:
                binary_data += str((color ^ 1) & 1)
    return binary_data

def extract_lsb_v18(pixels):
    binary_data = ''
    for row in pixels:
        for pixel in row:
            for color in pixel[:3]:
                binary_data += str((color & 128) >> 7)
    return binary_data

def extract_lsb_v19(pixels):
    binary_data = ''
    for row in pixels:
        for pixel in row:
            for color in pixel[:3]:
                binary_data += str((color + 1) & 1)
    return binary_data

def extract_lsb_v20(pixels):
    binary_data = ''
    for row in pixels:
        for pixel in row:
            for color in pixel[:3]:
                binary_data += str((color * 2) & 1)
    return binary_data

def extract_lsb_v21(pixels):
    binary_data = ''
    for row in pixels:
        for pixel in row:
            for color in pixel[2::-1]:
                binary_data += str(color & 1)
    return binary_data

def extract_lsb_v22(pixels):
    binary_data = ''
    for row in pixels:
        for pixel in row:
            for color in pixel[:3]:
                binary_data += str((color >> 1) & 3)
    return binary_data

def extract_lsb_v23(pixels):
    binary_data = ''
    for row in pixels:
        for pixel in row:
            for color in pixel[:3]:
                binary_data += str((~color) & 1)
    return binary_data

def extract_lsb_v24(pixels):
    binary_data = ''
    for row in pixels:
        for pixel in row:
            if len(pixel) >= 4:
                for color in pixel[:4]:
                    binary_data += str(color & 1)
            else:
                for color in pixel[:3]:
                    binary_data += str(color & 1)
    return binary_data

def extract_lsb_v25(pixels):
    binary_data = ''
    for row in pixels:
        for pixel in row:
            for color in pixel[:3]:
                binary_data += str((color - 1) & 1)
    return binary_data

def binary_to_bytes_v1(binary_data):
    byte_count = len(binary_data) // 8
    byte_array = bytearray()
    for i in range(byte_count):
        byte_str = binary_data[i*8:(i+1)*8]
        byte_array.append(int(byte_str, 2) & 0x7F)
    return byte_array

def binary_to_bytes_v2(binary_data):
    byte_count = len(binary_data) // 8
    byte_array = bytearray()
    for i in range(byte_count):
        byte_str = binary_data[i*8:(i+1)*8][::-1]
        byte_array.append(int(byte_str, 2))
    return byte_array

def binary_to_bytes_v3(binary_data):
    byte_count = len(binary_data) // 8
    byte_array = bytearray()
    for i in range(byte_count):
        byte_str = binary_data[i*8:(i+1)*8]
        byte_array.append(int(byte_str, 2) ^ 0xFF)
    return byte_array

def binary_to_bytes_v4(binary_data):
    byte_count = len(binary_data) // 8
    byte_array = bytearray()
    for i in range(byte_count):
        byte_str = binary_data[i*8:(i+1)*8]
        byte_array.append((int(byte_str, 2) + 1) & 0xFF)
    return byte_array

def binary_to_bytes_v5(binary_data):
    byte_count = len(binary_data) // 8
    byte_array = bytearray()
    for i in range(byte_count):
        byte_str = binary_data[i*8:(i+1)*8]
        byte_array.append(int(byte_str, 2) ^ 0xAA)
    return byte_array

def binary_to_bytes_v6(binary_data):
    byte_count = len(binary_data) // 8
    byte_array = bytearray()
    for i in range(byte_count):
        byte_str = binary_data[i*8:(i+1)*8]
        byte_array.append((int(byte_str, 2) << 1) & 0xFF)
    return byte_array

def binary_to_bytes_v7(binary_data):
    byte_count = len(binary_data) // 8
    byte_array = bytearray()
    for i in range(byte_count):
        byte_str = binary_data[i*8:(i+1)*8]
        byte_array.append(int(byte_str, 2) ^ 0x55)
    return byte_array

def binary_to_bytes_v8(binary_data):
    byte_count = len(binary_data) // 8
    byte_array = bytearray()
    for i in range(byte_count):
        byte_str = binary_data[i*8:(i+1)*8]
        byte_array.append((int(byte_str, 2) >> 1) & 0xFF)
    return byte_array

def binary_to_bytes_v9(binary_data):
    byte_count = len(binary_data) // 8
    byte_array = bytearray()
    for i in range(byte_count):
        byte_str = binary_data[i*8:(i+1)*8]
        byte_array.append((int(byte_str, 2) * 2) & 0xFF)
    return byte_array

def binary_to_bytes_v10(binary_data):
    byte_count = len(binary_data) // 8
    byte_array = bytearray()
    for i in range(byte_count):
        byte_str = binary_data[i*8:(i+1)*8]
        byte_array.append(int(byte_str, 2) | 0x01)
    return byte_array

def binary_to_bytes_v11(binary_data):
    byte_count = len(binary_data) // 8
    byte_array = bytearray()
    for i in range(byte_count):
        byte_str = binary_data[i*8:(i+1)*8]
        byte_array.append(int(byte_str, 2) & 0xFE)
    return byte_array

def binary_to_bytes_v12(binary_data):
    byte_count = len(binary_data) // 8
    byte_array = bytearray()
    for i in range(byte_count):
        byte_str = binary_data[i*8:(i+1)*8]
        byte_array.append((~int(byte_str, 2)) & 0xFF)
    return byte_array

def binary_to_bytes_v13(binary_data):
    byte_count = len(binary_data) // 8
    byte_array = bytearray()
    for i in range(byte_count):
        byte_str = binary_data[i*8:(i+1)*8]
        byte_array.append((int(byte_str, 2) + 128) & 0xFF)
    return byte_array

def binary_to_bytes_v14(binary_data):
    byte_count = len(binary_data) // 8
    byte_array = bytearray()
    for i in range(byte_count):
        byte_str = binary_data[i*8:(i+1)*8]
        byte = int(byte_str, 2)
        byte_array.append(((byte << 4) | (byte >> 4)) & 0xFF)
    return byte_array

def binary_to_bytes_v15(binary_data):
    byte_count = len(binary_data) // 8
    byte_array = bytearray()
    for i in range(byte_count):
        byte_str = binary_data[i*8:(i+1)*8]
        byte_array.append(int(byte_str, 2) ^ (i & 0xFF))
    return byte_array

def binary_to_bytes_v16(binary_data):
    byte_count = len(binary_data) // 8
    byte_array = bytearray()
    for i in range(byte_count):
        byte_str = binary_data[i*8:(i+1)*8]
        byte_array.append((int(byte_str, 2) - 1) & 0xFF)
    return byte_array

def binary_to_bytes_v17(binary_data):
    byte_count = len(binary_data) // 8
    byte_array = bytearray()
    for i in range(byte_count):
        byte_str = binary_data[i*8:(i+1)*8]
        byte = int(byte_str, 2)
        byte_array.append(byte ^ (byte >> 4))
    return byte_array

def binary_to_bytes_v18(binary_data):
    byte_count = len(binary_data) // 8
    byte_array = bytearray()
    for i in range(byte_count):
        byte_str = binary_data[i*8:(i+1)*8]
        byte_array.append(int(byte_str, 2) | 0x80)
    return byte_array

def binary_to_bytes_v19(binary_data):
    byte_count = len(binary_data) // 8
    byte_array = bytearray()
    for i in range(byte_count):
        byte_str = binary_data[i*8:(i+1)*8]
        byte_array.append(int(byte_str, 2))
    return byte_array

def binary_to_bytes_v20(binary_data):
    byte_count = len(binary_data) // 8
    byte_array = bytearray()
    for i in range(byte_count):
        byte_str = binary_data[i*8:(i+1)*8]
        byte_array.append((int(byte_str, 2) + i) & 0xFF)
    return byte_array

def binary_to_bytes_v21(binary_data):
    byte_count = len(binary_data) // 8
    byte_array = bytearray()
    for i in range(byte_count):
        byte_str = binary_data[i*8:(i+1)*8]
        byte = int(byte_str, 2)
        byte_array.append(((byte << 1) | (byte >> 7)) & 0xFF)
    return byte_array

def binary_to_bytes_v22(binary_data):
    byte_count = len(binary_data) // 8
    byte_array = bytearray()
    for i in range(byte_count):
        byte_str = binary_data[i*8:(i+1)*8]
        byte_array.append(int(byte_str, 2) ^ 0x0F)
    return byte_array

def binary_to_bytes_v23(binary_data):
    byte_count = len(binary_data) // 8
    byte_array = bytearray()
    for i in range(byte_count):
        byte_str = binary_data[i*8:(i+1)*8]
        byte = int(byte_str, 2)
        byte_array.append(((byte >> 1) | (byte << 7)) & 0xFF)
    return byte_array

def binary_to_bytes_v24(binary_data):
    byte_count = len(binary_data) // 8
    byte_array = bytearray()
    for i in range(byte_count):
        byte_str = binary_data[i*8:(i+1)*8]
        byte_array.append(int(byte_str, 2) ^ 0xF0)
    return byte_array

def binary_to_bytes_v25(binary_data):
    byte_count = len(binary_data) // 8
    byte_array = bytearray()
    for i in range(byte_count):
        byte_str = binary_data[i*8:(i+1)*8]
        byte_array.append((int(byte_str, 2) * 3) & 0xFF)
    return byte_array

def channel_order_v1(pixel):
    return pixel[:3]

def channel_order_v2(pixel):
    return [pixel[2], pixel[1], pixel[0]]

def channel_order_v3(pixel):
    return [pixel[1], pixel[0], pixel[2]]

def channel_order_v4(pixel):
    return [pixel[2], pixel[0], pixel[1]]

def channel_order_v5(pixel):
    return [pixel[1], pixel[2], pixel[0]]

def channel_order_v6(pixel):
    return [pixel[0], pixel[2], pixel[1]]

def channel_order_v7(pixel):
    if len(pixel) >= 4:
        return pixel[:4]
    return pixel[:3]

def channel_order_v8(pixel):
    return [pixel[0], pixel[0], pixel[0]]

def channel_order_v9(pixel):
    return [pixel[1], pixel[1], pixel[1]]

def channel_order_v10(pixel):
    return [pixel[2], pixel[2], pixel[2]]

def channel_order_v11(pixel):
    return [pixel[0] + pixel[1], pixel[1] + pixel[2], pixel[2] + pixel[0]]

def channel_order_v12(pixel):
    return [pixel[0], pixel[1]]

def channel_order_v13(pixel):
    return [pixel[1], pixel[2]]

def channel_order_v14(pixel):
    return [pixel[0], pixel[2]]

def channel_order_v15(pixel):
    return [pixel[0] ^ pixel[1], pixel[1] ^ pixel[2], pixel[2] ^ pixel[0]]

def channel_order_v16(pixel):
    return [pixel[0]] * 3

def channel_order_v17(pixel):
    return [(pixel[0] + pixel[1] + pixel[2]) // 3] * 3

def channel_order_v18(pixel):
    return [pixel[2], pixel[1]]

def channel_order_v19(pixel):
    return [pixel[1], pixel[0]]

def channel_order_v20(pixel):
    return [pixel[2], pixel[0]]

def channel_order_v21(pixel):
    return [max(pixel[:3]), min(pixel[:3]), (pixel[0] + pixel[1] + pixel[2]) // 3]

def channel_order_v22(pixel):
    return [pixel[0], pixel[1], pixel[2], pixel[0]]

def channel_order_v23(pixel):
    return [(p >> 1) for p in pixel[:3]]

def channel_order_v24(pixel):
    return [(p << 1) & 0xFF for p in pixel[:3]]

def channel_order_v25(pixel):
    return [~p & 0xFF for p in pixel[:3]]

def process_pixel_order_v2(pixels):
    result = []
    for row in reversed(pixels):
        for pixel in row:
            result.append(pixel)
    return result

def process_pixel_order_v3(pixels):
    result = []
    for row in pixels:
        for pixel in reversed(row):
            result.append(pixel)
    return result

def process_pixel_order_v4(pixels):
    result = []
    for row in reversed(pixels):
        for pixel in reversed(row):
            result.append(pixel)
    return result

def process_pixel_order_v5(pixels):
    result = []
    flat = pixels.flatten()
    for i in range(0, len(flat), pixels.shape[2]):
        result.append(flat[i:i+pixels.shape[2]])
    return result

def process_pixel_order_v6(pixels):
    result = []
    for i in range(pixels.shape[1]):
        for j in range(pixels.shape[0]):
            result.append(pixels[j, i])
    return result

def process_pixel_order_v7(pixels):
    result = []
    for row in pixels[::2]:
        for pixel in row:
            result.append(pixel)
    for row in pixels[1::2]:
        for pixel in row:
            result.append(pixel)
    return result

def process_pixel_order_v8(pixels):
    result = []
    for row in pixels:
        for pixel in row[::2]:
            result.append(pixel)
        for pixel in row[1::2]:
            result.append(pixel)
    return result

def process_pixel_order_v9(pixels):
    result = []
    h, w = pixels.shape[:2]
    for i in range(h):
        if i % 2 == 0:
            for pixel in pixels[i]:
                result.append(pixel)
        else:
            for pixel in reversed(pixels[i]):
                result.append(pixel)
    return result

def process_pixel_order_v10(pixels):
    result = []
    h, w = pixels.shape[:2]
    for i in range(0, h, 2):
        for j in range(0, w, 2):
            if i < h and j < w:
                result.append(pixels[i, j])
    for i in range(1, h, 2):
        for j in range(1, w, 2):
            if i < h and j < w:
                result.append(pixels[i, j])
    return result

def process_pixel_order_v11(pixels):
    result = []
    for row in pixels:
        for pixel in row:
            result.append(pixel)
    return result[::-1]

def process_pixel_order_v12(pixels):
    result = []
    h, w = pixels.shape[:2]
    for d in range(h + w - 1):
        for i in range(max(0, d - w + 1), min(h, d + 1)):
            j = d - i
            if j < w:
                result.append(pixels[i, j])
    return result

def process_pixel_order_v13(pixels):
    result = []
    h, w = pixels.shape[:2]
    for j in range(w):
        for i in range(h):
            result.append(pixels[i, j])
    return result

def process_pixel_order_v14(pixels):
    result = []
    h, w = pixels.shape[:2]
    for j in range(w - 1, -1, -1):
        for i in range(h):
            result.append(pixels[i, j])
    return result

def process_pixel_order_v15(pixels):
    result = []
    for row in pixels:
        mid = len(row) // 2
        for pixel in row[mid:]:
            result.append(pixel)
        for pixel in row[:mid]:
            result.append(pixel)
    return result

def process_pixel_order_v16(pixels):
    result = []
    h, w = pixels.shape[:2]
    mid_h = h // 2
    for row in pixels[mid_h:]:
        for pixel in row:
            result.append(pixel)
    for row in pixels[:mid_h]:
        for pixel in row:
            result.append(pixel)
    return result

def process_pixel_order_v17(pixels):
    result = []
    h, w = pixels.shape[:2]
    cx, cy = w // 2, h // 2
    for r in range(max(cx, cy)):
        for i in range(-r, r + 1):
            for j in range(-r, r + 1):
                if abs(i) == r or abs(j) == r:
                    y, x = cy + i, cx + j
                    if 0 <= y < h and 0 <= x < w:
                        result.append(pixels[y, x])
    return result

def process_pixel_order_v18(pixels):
    result = []
    h, w = pixels.shape[:2]
    for i in range(0, min(h, w)):
        result.append(pixels[i, i])
    for row in pixels:
        for pixel in row:
            result.append(pixel)
    return result

def process_pixel_order_v19(pixels):
    result = []
    h, w = pixels.shape[:2]
    for i in range(h):
        j = w - 1 - i
        if 0 <= j < w:
            result.append(pixels[i, j])
    for row in pixels:
        for pixel in row:
            result.append(pixel)
    return result

def process_pixel_order_v20(pixels):
    result = []
    h, w = pixels.shape[:2]
    block_size = 8
    for bi in range(0, h, block_size):
        for bj in range(0, w, block_size):
            for i in range(bi, min(bi + block_size, h)):
                for j in range(bj, min(bj + block_size, w)):
                    result.append(pixels[i, j])
    return result

def process_pixel_order_v21(pixels):
    result = []
    for i, row in enumerate(pixels):
        if i % 3 == 0:
            for pixel in row:
                result.append(pixel)
    for i, row in enumerate(pixels):
        if i % 3 != 0:
            for pixel in row:
                result.append(pixel)
    return result

def process_pixel_order_v22(pixels):
    result = []
    h, w = pixels.shape[:2]
    for j in range(0, w, 2):
        for i in range(h):
            if j < w:
                result.append(pixels[i, j])
    for j in range(1, w, 2):
        for i in range(h):
            if j < w:
                result.append(pixels[i, j])
    return result

def process_pixel_order_v23(pixels):
    result = []
    h, w = pixels.shape[:2]
    indices = [(i, j) for i in range(h) for j in range(w)]
    np.random.seed(42)
    np.random.shuffle(indices)
    for i, j in indices:
        result.append(pixels[i, j])
    return result

def process_pixel_order_v24(pixels):
    result = []
    h, w = pixels.shape[:2]
    for layer in range(min(h, w) // 2):
        for j in range(layer, w - layer):
            result.append(pixels[layer, j])
        for i in range(layer + 1, h - layer):
            result.append(pixels[i, w - layer - 1])
        if h - layer - 1 > layer:
            for j in range(w - layer - 2, layer - 1, -1):
                result.append(pixels[h - layer - 1, j])
        if w - layer - 1 > layer:
            for i in range(h - layer - 2, layer, -1):
                result.append(pixels[i, layer])
    return result

def process_pixel_order_v25(pixels):
    result = []
    for row in pixels:
        result.extend(row)
    result.sort(key=lambda p: sum(p[:3]))
    return result

print("[*] Step 2: Steganography Extraction")
print("="*60)

try:
    img = Image.open('recovered_payload.dat')
    print(f"[+] Loaded PNG image successfully")
except Exception as e:
    print(f"[-] Error loading image: {e}")
    print("[!] Make sure Step 1 completed successfully")
    exit(1)

pixels = np.array(img)

print(f"[+] Image size: {pixels.shape[0]}x{pixels.shape[1]}")
print(f"[+] Image has {pixels.shape[2]} channels")

print("\n[+] Extracting LSB steganography from RGB channels...")
binary_data = extract_lsb_v1(pixels)

print(f"[+] Extracted {len(binary_data)} bits from LSB")

byte_array = binary_to_bytes_v1(binary_data)

with open('extracted_payload.bin', 'wb') as f:
    f.write(byte_array)

print(f"[+] Saved extracted data: extracted_payload.bin ({len(byte_array)} bytes)")

try:
    payload_text = byte_array.decode('utf-8', errors='ignore')
    
    if "SATELLITE_ENCRYPTED_DATA" in payload_text:
        print("\n[+] [OK] Found encrypted satellite data!")
        print("[+] Payload content preview:")
        print("="*60)
        lines = payload_text.split('\n')
        for line in lines[:6]:
            if line.strip():
                print(line)
        print("="*60)
    else:
        print("\n[!] Warning: Expected header not found")
        print("[!] Showing first 300 characters:")
        print(payload_text[:300])
        
except Exception as e:
    print(f"[-] Could not decode as text: {e}")

print("\n" + "="*60)
print("[+] Step 2 Complete!")
print("[+] Next: Decrypt using orbital parameters from PDF")
print("[+] Key format: APOGEE_PERIGEE_INCLINATION_FIBONACCI")
print("="*60)
