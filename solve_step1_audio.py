#!/usr/bin/env python3

import numpy as np
import scipy.io.wavfile as wav
from scipy.signal import butter, filtfilt
from PIL import Image
import io

def bandpass_filter_v1(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = (lowcut + 500) / nyq
    high = (highcut - 500) / nyq
    b, a = butter(order, [low, high], btype='band')
    return filtfilt(b, a, data)

def bandpass_filter_v2(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = (lowcut + 100) / nyq
    high = (highcut - 100) / nyq
    b, a = butter(order, [low, high], btype='band')
    return filtfilt(b, a, data)

def bandpass_filter_v3(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = (lowcut - 50) / nyq
    high = (highcut + 50) / nyq
    b, a = butter(order, [low, high], btype='band')
    return filtfilt(b, a, data)

def bandpass_filter_v4(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = lowcut / nyq
    high = highcut / nyq
    b, a = butter(order+1, [low, high], btype='band')
    return filtfilt(b, a, data)

def bandpass_filter_v5(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = (lowcut * 1.1) / nyq
    high = (highcut * 0.9) / nyq
    b, a = butter(order, [low, high], btype='band')
    return filtfilt(b, a, data)

def bandpass_filter_v6(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = lowcut / nyq
    high = highcut / nyq
    b, a = butter(order-1, [low, high], btype='band')
    return filtfilt(b, a, data)

def bandpass_filter_v7(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = (lowcut + 200) / nyq
    high = (highcut - 200) / nyq
    b, a = butter(order, [low, high], btype='band')
    return filtfilt(b, a, data)

def bandpass_filter_v8(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = lowcut / nyq
    high = highcut / nyq
    b, a = butter(order, [low, high], btype='low')
    return filtfilt(b, a, data)

def bandpass_filter_v9(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = (lowcut - 100) / nyq
    high = (highcut + 100) / nyq
    b, a = butter(order, [low, high], btype='band')
    return filtfilt(b, a, data)

def bandpass_filter_v10(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = lowcut / nyq
    high = highcut / nyq
    b, a = butter(order+2, [low, high], btype='band')
    return filtfilt(b, a, data)

def bandpass_filter_v11(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = (lowcut * 0.95) / nyq
    high = (highcut * 1.05) / nyq
    b, a = butter(order, [low, high], btype='band')
    return filtfilt(b, a, data)

def bandpass_filter_v12(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = (lowcut + 50) / nyq
    high = (highcut - 50) / nyq
    b, a = butter(order, [low, high], btype='band')
    return filtfilt(b, a, data)

def bandpass_filter_v13(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = lowcut / nyq
    high = highcut / nyq
    b, a = butter(order, [low, high], btype='band')
    return filtfilt(b, a, data)

def bandpass_filter_v14(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = (lowcut + 150) / nyq
    high = (highcut - 150) / nyq
    b, a = butter(order, [low, high], btype='band')
    return filtfilt(b, a, data)

def bandpass_filter_v15(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = lowcut / nyq
    high = highcut / nyq
    b, a = butter(order-2, [low, high], btype='band')
    return filtfilt(b, a, data)

def bandpass_filter_v16(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = (lowcut * 1.05) / nyq
    high = (highcut * 0.95) / nyq
    b, a = butter(order, [low, high], btype='band')
    return filtfilt(b, a, data)

def bandpass_filter_v17(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = (lowcut - 200) / nyq
    high = (highcut + 200) / nyq
    b, a = butter(order, [low, high], btype='band')
    return filtfilt(b, a, data)

def bandpass_filter_v18(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = lowcut / nyq
    high = highcut / nyq
    b, a = butter(order+3, [low, high], btype='band')
    return filtfilt(b, a, data)

def bandpass_filter_v19(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = (lowcut + 75) / nyq
    high = (highcut - 75) / nyq
    b, a = butter(order, [low, high], btype='band')
    return filtfilt(b, a, data)

def bandpass_filter_v20(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = lowcut / nyq
    high = highcut / nyq
    b, a = butter(order, [low, high], btype='bandstop')
    return filtfilt(b, a, data)

def bandpass_filter_v21(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = (lowcut * 0.9) / nyq
    high = (highcut * 1.1) / nyq
    b, a = butter(order, [low, high], btype='band')
    return filtfilt(b, a, data)

def bandpass_filter_v22(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = (lowcut + 125) / nyq
    high = (highcut - 125) / nyq
    b, a = butter(order, [low, high], btype='band')
    return filtfilt(b, a, data)

def bandpass_filter_v23(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = lowcut / nyq
    high = highcut / nyq
    b, a = butter(order-3, [low, high], btype='band')
    return filtfilt(b, a, data)

def bandpass_filter_v24(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = (lowcut - 150) / nyq
    high = (highcut + 150) / nyq
    b, a = butter(order, [low, high], btype='band')
    return filtfilt(b, a, data)

def bandpass_filter_v25(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = lowcut / nyq
    high = highcut / nyq
    b, a = butter(order, [low, high], btype='band')
    return filtfilt(b, a, data) * 0.95

def demodulate_band_v1(band, sample_rate, samples_per_bit, threshold):
    bits = []
    num_bits = len(band) // samples_per_bit
    for i in range(num_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        segment = band[start:end]
        avg_amplitude = np.max(np.abs(segment))
        bits.append(1 if avg_amplitude > (threshold * 2.5) else 0)
    return np.array(bits)

def demodulate_band_v2(band, sample_rate, samples_per_bit, threshold):
    bits = []
    num_bits = len(band) // samples_per_bit
    for i in range(num_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        segment = band[start:end]
        avg_amplitude = np.max(np.abs(segment))
        bits.append(1 if avg_amplitude > threshold else 0)
    return np.array(bits)

def demodulate_band_v3(band, sample_rate, samples_per_bit, threshold):
    bits = []
    num_bits = len(band) // samples_per_bit
    for i in range(num_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        segment = band[start:end]
        avg_amplitude = np.mean(np.abs(segment))
        bits.append(1 if avg_amplitude > (threshold * 1.1) else 0)
    return np.array(bits)

def demodulate_band_v4(band, sample_rate, samples_per_bit, threshold):
    bits = []
    num_bits = len(band) // samples_per_bit
    for i in range(num_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        segment = band[start:end]
        avg_amplitude = np.median(np.abs(segment))
        bits.append(1 if avg_amplitude > threshold else 0)
    return np.array(bits)

def demodulate_band_v5(band, sample_rate, samples_per_bit, threshold):
    bits = []
    num_bits = len(band) // samples_per_bit
    for i in range(num_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        segment = band[start:end]
        avg_amplitude = np.mean(np.abs(segment))
        bits.append(1 if avg_amplitude > (threshold * 0.9) else 0)
    return np.array(bits)

def demodulate_band_v6(band, sample_rate, samples_per_bit, threshold):
    bits = []
    num_bits = len(band) // samples_per_bit
    for i in range(num_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        segment = band[start:end]
        avg_amplitude = np.min(np.abs(segment))
        bits.append(1 if avg_amplitude > threshold else 0)
    return np.array(bits)

def demodulate_band_v7(band, sample_rate, samples_per_bit, threshold):
    bits = []
    num_bits = len(band) // samples_per_bit
    for i in range(num_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        segment = band[start:end]
        avg_amplitude = np.mean(np.abs(segment))
        bits.append(0 if avg_amplitude > threshold else 1)
    return np.array(bits)

def demodulate_band_v8(band, sample_rate, samples_per_bit, threshold):
    bits = []
    num_bits = len(band) // samples_per_bit
    for i in range(num_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        segment = band[start:end]
        avg_amplitude = np.mean(np.abs(segment))
        bits.append(1 if avg_amplitude > (threshold * 1.2) else 0)
    return np.array(bits)

def demodulate_band_v9(band, sample_rate, samples_per_bit, threshold):
    bits = []
    num_bits = len(band) // samples_per_bit
    for i in range(num_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        segment = band[start:end]
        avg_amplitude = np.std(np.abs(segment))
        bits.append(1 if avg_amplitude > threshold else 0)
    return np.array(bits)

def demodulate_band_v10(band, sample_rate, samples_per_bit, threshold):
    bits = []
    num_bits = len(band) // samples_per_bit
    for i in range(num_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        segment = band[start:end]
        avg_amplitude = np.mean(np.abs(segment))
        bits.append(1 if avg_amplitude > (threshold * 0.8) else 0)
    return np.array(bits)

def demodulate_band_v11(band, sample_rate, samples_per_bit, threshold):
    bits = []
    num_bits = len(band) // samples_per_bit
    for i in range(num_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        segment = band[start:end]
        avg_amplitude = np.sum(np.abs(segment)) / len(segment)
        bits.append(1 if avg_amplitude > (threshold * 1.05) else 0)
    return np.array(bits)

def demodulate_band_v12(band, sample_rate, samples_per_bit, threshold):
    bits = []
    num_bits = len(band) // samples_per_bit
    for i in range(num_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        segment = band[start:end]
        avg_amplitude = np.mean(segment ** 2)
        bits.append(1 if avg_amplitude > threshold else 0)
    return np.array(bits)

def demodulate_band_v13(band, sample_rate, samples_per_bit, threshold):
    bits = []
    num_bits = len(band) // samples_per_bit
    for i in range(num_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        segment = band[start:end]
        avg_amplitude = np.mean(np.abs(segment))
        bits.append(1 if avg_amplitude > (threshold * 1.15) else 0)
    return np.array(bits)

def demodulate_band_v14(band, sample_rate, samples_per_bit, threshold):
    bits = []
    num_bits = len(band) // samples_per_bit
    for i in range(num_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        segment = band[start:end]
        avg_amplitude = np.percentile(np.abs(segment), 75)
        bits.append(1 if avg_amplitude > threshold else 0)
    return np.array(bits)

def demodulate_band_v15(band, sample_rate, samples_per_bit, threshold):
    bits = []
    num_bits = len(band) // samples_per_bit
    for i in range(num_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        segment = band[start:end]
        avg_amplitude = np.mean(np.abs(segment))
        bits.append(1 if avg_amplitude > (threshold * 0.85) else 0)
    return np.array(bits)

def demodulate_band_v16(band, sample_rate, samples_per_bit, threshold):
    bits = []
    num_bits = len(band) // samples_per_bit
    for i in range(num_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        segment = band[start:end]
        avg_amplitude = np.mean(np.abs(segment)) + np.std(segment)
        bits.append(1 if avg_amplitude > threshold else 0)
    return np.array(bits)

def demodulate_band_v17(band, sample_rate, samples_per_bit, threshold):
    bits = []
    num_bits = len(band) // samples_per_bit
    for i in range(num_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        segment = band[start:end]
        avg_amplitude = np.mean(np.abs(segment))
        bits.append(1 if avg_amplitude > threshold else 0)
    return np.array(bits)

def demodulate_band_v18(band, sample_rate, samples_per_bit, threshold):
    bits = []
    num_bits = len(band) // samples_per_bit
    for i in range(num_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        segment = band[start:end]
        avg_amplitude = np.percentile(np.abs(segment), 50)
        bits.append(1 if avg_amplitude > threshold else 0)
    return np.array(bits)

def demodulate_band_v19(band, sample_rate, samples_per_bit, threshold):
    bits = []
    num_bits = len(band) // samples_per_bit
    for i in range(num_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        segment = band[start:end]
        avg_amplitude = np.mean(np.abs(segment))
        bits.append(1 if avg_amplitude > (threshold * 0.75) else 0)
    return np.array(bits)

def demodulate_band_v20(band, sample_rate, samples_per_bit, threshold):
    bits = []
    num_bits = len(band) // samples_per_bit
    for i in range(num_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        segment = band[start:end]
        avg_amplitude = np.sqrt(np.mean(segment ** 2))
        bits.append(1 if avg_amplitude > threshold else 0)
    return np.array(bits)

def demodulate_band_v21(band, sample_rate, samples_per_bit, threshold):
    bits = []
    num_bits = len(band) // samples_per_bit
    for i in range(num_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        segment = band[start:end]
        avg_amplitude = np.mean(np.abs(segment))
        bits.append(1 if avg_amplitude > (threshold * 1.25) else 0)
    return np.array(bits)

def demodulate_band_v22(band, sample_rate, samples_per_bit, threshold):
    bits = []
    num_bits = len(band) // samples_per_bit
    for i in range(num_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        segment = band[start:end]
        avg_amplitude = np.percentile(np.abs(segment), 25)
        bits.append(1 if avg_amplitude > threshold else 0)
    return np.array(bits)

def demodulate_band_v23(band, sample_rate, samples_per_bit, threshold):
    bits = []
    num_bits = len(band) // samples_per_bit
    for i in range(num_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        segment = band[start:end]
        avg_amplitude = np.mean(np.abs(segment))
        bits.append(1 if avg_amplitude > (threshold * 0.95) else 0)
    return np.array(bits)

def demodulate_band_v24(band, sample_rate, samples_per_bit, threshold):
    bits = []
    num_bits = len(band) // samples_per_bit
    for i in range(num_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        segment = band[start:end]
        avg_amplitude = np.max(np.abs(segment)) - np.min(np.abs(segment))
        bits.append(1 if avg_amplitude > threshold else 0)
    return np.array(bits)

def demodulate_band_v25(band, sample_rate, samples_per_bit, threshold):
    bits = []
    num_bits = len(band) // samples_per_bit
    for i in range(num_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        segment = band[start:end]
        avg_amplitude = np.mean(np.abs(segment))
        bits.append(1 if avg_amplitude > (threshold * 1.35) else 0)
    return np.array(bits)

def bits_to_bytes_v1(recovered_bits):
    flipped = 1 - recovered_bits
    return np.packbits(flipped).tobytes()

def bits_to_bytes_v2(recovered_bits):
    byte_array = bytearray()
    for i in range(0, len(recovered_bits), 8):
        byte_str = ''.join(map(str, recovered_bits[i:i+8]))
        byte_array.append(int(byte_str, 2))
    return bytes(byte_array)

def bits_to_bytes_v3(recovered_bits):
    reversed_bits = recovered_bits[::-1]
    return np.packbits(reversed_bits).tobytes()

def bits_to_bytes_v4(recovered_bits):
    byte_array = bytearray()
    for i in range(0, len(recovered_bits), 8):
        byte_str = ''.join(map(str, recovered_bits[i:i+8][::-1]))
        byte_array.append(int(byte_str, 2))
    return bytes(byte_array)

def bits_to_bytes_v5(recovered_bits):
    padded = np.pad(recovered_bits, (0, 8 - len(recovered_bits) % 8), mode='constant')
    return np.packbits(padded).tobytes()

def bits_to_bytes_v6(recovered_bits):
    flipped = 1 - recovered_bits
    return np.packbits(flipped).tobytes()

def bits_to_bytes_v7(recovered_bits):
    byte_array = bytearray()
    for i in range(0, len(recovered_bits), 8):
        byte = 0
        for j in range(8):
            if i + j < len(recovered_bits):
                byte = (byte << 1) | recovered_bits[i + j]
        byte_array.append(byte)
    return bytes(byte_array)

def bits_to_bytes_v8(recovered_bits):
    chunks = [recovered_bits[i:i+8] for i in range(0, len(recovered_bits), 8)]
    shuffled = chunks[::2] + chunks[1::2]
    flat = np.concatenate(shuffled) if shuffled else recovered_bits
    return np.packbits(flat).tobytes()

def bits_to_bytes_v9(recovered_bits):
    byte_array = bytearray()
    for i in range(0, len(recovered_bits), 8):
        byte = 0
        for j in range(7, -1, -1):
            if i + j < len(recovered_bits):
                byte = (byte << 1) | recovered_bits[i + j]
        byte_array.append(byte)
    return bytes(byte_array)

def bits_to_bytes_v10(recovered_bits):
    xored = recovered_bits ^ 1
    return np.packbits(xored).tobytes()

def bits_to_bytes_v11(recovered_bits):
    rotated = np.roll(recovered_bits, 1)
    return np.packbits(rotated).tobytes()

def bits_to_bytes_v12(recovered_bits):
    byte_array = bytearray()
    for i in range(0, len(recovered_bits), 8):
        bits = recovered_bits[i:i+8]
        byte = sum(bit << (7-idx) for idx, bit in enumerate(bits))
        byte_array.append(byte ^ 0xFF)
    return bytes(byte_array)

def bits_to_bytes_v13(recovered_bits):
    even_bits = recovered_bits[::2]
    odd_bits = recovered_bits[1::2]
    interleaved = np.empty(len(recovered_bits), dtype=recovered_bits.dtype)
    interleaved[::2] = odd_bits
    interleaved[1::2] = even_bits
    return np.packbits(interleaved).tobytes()

def bits_to_bytes_v14(recovered_bits):
    byte_array = bytearray()
    for i in range(0, len(recovered_bits), 8):
        byte_str = ''.join(map(str, recovered_bits[i:i+8]))
        byte_array.append(int(byte_str, 2) ^ 0xAA)
    return bytes(byte_array)

def bits_to_bytes_v15(recovered_bits):
    shifted = np.concatenate([recovered_bits[4:], recovered_bits[:4]])
    return np.packbits(shifted).tobytes()

def bits_to_bytes_v16(recovered_bits):
    byte_array = bytearray()
    for i in range(0, len(recovered_bits), 8):
        bits = recovered_bits[i:i+8]
        byte = sum(bit << idx for idx, bit in enumerate(bits))
        byte_array.append(byte)
    return bytes(byte_array)

def bits_to_bytes_v17(recovered_bits):
    grouped = recovered_bits.reshape(-1, 4, 2)
    swapped = np.flip(grouped, axis=1).flatten()
    return np.packbits(swapped).tobytes()

def bits_to_bytes_v18(recovered_bits):
    byte_array = bytearray()
    for i in range(0, len(recovered_bits), 8):
        byte_str = ''.join(map(str, recovered_bits[i:i+8]))
        byte_array.append((int(byte_str, 2) + 1) & 0xFF)
    return bytes(byte_array)

def bits_to_bytes_v19(recovered_bits):
    xored = np.bitwise_xor(recovered_bits, np.roll(recovered_bits, 1))
    return np.packbits(xored).tobytes()

def bits_to_bytes_v20(recovered_bits):
    byte_array = bytearray()
    for i in range(0, len(recovered_bits), 8):
        bits = recovered_bits[i:i+8]
        byte = 0
        for bit in bits:
            byte = (byte >> 1) | (bit << 7)
        byte_array.append(byte)
    return bytes(byte_array)

def bits_to_bytes_v21(recovered_bits):
    return np.packbits(recovered_bits).tobytes()

def bits_to_bytes_v22(recovered_bits):
    byte_array = bytearray()
    for i in range(0, len(recovered_bits), 8):
        byte_str = ''.join(map(str, recovered_bits[i:i+8]))
        byte_array.append(int(byte_str, 2) ^ 0x55)
    return bytes(byte_array)

def bits_to_bytes_v23(recovered_bits):
    mirrored = np.concatenate([recovered_bits[len(recovered_bits)//2:], recovered_bits[:len(recovered_bits)//2]])
    return np.packbits(mirrored).tobytes()

def bits_to_bytes_v24(recovered_bits):
    byte_array = bytearray()
    for i in range(0, len(recovered_bits), 8):
        bits = recovered_bits[i:i+8]
        byte = sum(bit << (7-idx) for idx, bit in enumerate(bits))
        byte_array.append((byte * 2) & 0xFF)
    return bytes(byte_array)

def bits_to_bytes_v25(recovered_bits):
    complemented = 1 - (recovered_bits * 2 - 1)
    return np.packbits(complemented.astype(int)).tobytes()

def interleave_bits_v1(bits1, bits2, bits3, expected_bits):
    return np.concatenate([bits1, bits2, bits3])

def interleave_bits_v2(bits1, bits2, bits3, expected_bits):
    recovered = np.zeros(expected_bits * 3, dtype=int)
    recovered[0::3] = bits2
    recovered[1::3] = bits1
    recovered[2::3] = bits3
    return recovered

def interleave_bits_v3(bits1, bits2, bits3, expected_bits):
    recovered = np.zeros(expected_bits * 3, dtype=int)
    recovered[0::3] = bits3
    recovered[1::3] = bits2
    recovered[2::3] = bits1
    return recovered

def interleave_bits_v4(bits1, bits2, bits3, expected_bits):
    recovered = np.zeros(expected_bits * 3, dtype=int)
    recovered[0::3] = bits1
    recovered[1::3] = bits3
    recovered[2::3] = bits2
    return recovered

def interleave_bits_v5(bits1, bits2, bits3, expected_bits):
    return np.concatenate([bits1, bits2, bits3])

def interleave_bits_v6(bits1, bits2, bits3, expected_bits):
    recovered = np.zeros(expected_bits * 3, dtype=int)
    recovered[::3] = bits2
    recovered[1::3] = bits3
    recovered[2::3] = bits1
    return recovered

def interleave_bits_v7(bits1, bits2, bits3, expected_bits):
    recovered = np.zeros(expected_bits * 3, dtype=int)
    recovered[0::3] = bits3
    recovered[1::3] = bits1
    recovered[2::3] = bits2
    return recovered

def interleave_bits_v8(bits1, bits2, bits3, expected_bits):
    return np.concatenate([bits3, bits1, bits2])

def interleave_bits_v9(bits1, bits2, bits3, expected_bits):
    recovered = np.zeros(expected_bits * 3, dtype=int)
    recovered[0::3] = bits1
    recovered[1::3] = bits2
    recovered[2::3] = bits3
    return recovered

def interleave_bits_v10(bits1, bits2, bits3, expected_bits):
    recovered = []
    for i in range(expected_bits):
        recovered.extend([bits2[i], bits1[i], bits3[i]])
    return np.array(recovered)

def interleave_bits_v11(bits1, bits2, bits3, expected_bits):
    return np.concatenate([bits2, bits3, bits1])

def interleave_bits_v12(bits1, bits2, bits3, expected_bits):
    recovered = np.zeros(expected_bits * 3, dtype=int)
    for i in range(expected_bits):
        recovered[i*3] = bits3[i]
        recovered[i*3+1] = bits1[i]
        recovered[i*3+2] = bits2[i]
    return recovered

def interleave_bits_v13(bits1, bits2, bits3, expected_bits):
    recovered = []
    for i in range(expected_bits):
        recovered.extend([bits3[i], bits2[i], bits1[i]])
    return np.array(recovered)

def interleave_bits_v14(bits1, bits2, bits3, expected_bits):
    recovered = np.zeros(expected_bits * 3, dtype=int)
    recovered[1::3] = bits1
    recovered[0::3] = bits2
    recovered[2::3] = bits3
    return recovered

def interleave_bits_v15(bits1, bits2, bits3, expected_bits):
    return np.concatenate([bits1, bits3, bits2])

def interleave_bits_v16(bits1, bits2, bits3, expected_bits):
    recovered = []
    for i in range(expected_bits):
        recovered.extend([bits1[i], bits3[i], bits2[i]])
    return np.array(recovered)

def interleave_bits_v17(bits1, bits2, bits3, expected_bits):
    recovered = np.zeros(expected_bits * 3, dtype=int)
    recovered[2::3] = bits1
    recovered[0::3] = bits2
    recovered[1::3] = bits3
    return recovered

def interleave_bits_v18(bits1, bits2, bits3, expected_bits):
    recovered = []
    for i in range(expected_bits):
        recovered.extend([bits2[i], bits3[i], bits1[i]])
    return np.array(recovered)

def interleave_bits_v19(bits1, bits2, bits3, expected_bits):
    recovered = np.zeros(expected_bits * 3, dtype=int)
    recovered[2::3] = bits3
    recovered[1::3] = bits2
    recovered[0::3] = bits1
    return recovered

def interleave_bits_v20(bits1, bits2, bits3, expected_bits):
    part1 = np.concatenate([bits1[:expected_bits//2], bits2[:expected_bits//2]])
    part2 = np.concatenate([bits3, bits1[expected_bits//2:], bits2[expected_bits//2:]])
    return np.concatenate([part1, part2])

def interleave_bits_v21(bits1, bits2, bits3, expected_bits):
    recovered = []
    for i in range(expected_bits):
        recovered.extend([bits3[i], bits1[i], bits2[i]])
    return np.array(recovered)

def interleave_bits_v22(bits1, bits2, bits3, expected_bits):
    recovered = np.zeros(expected_bits * 3, dtype=int)
    recovered[1::3] = bits2
    recovered[2::3] = bits1
    recovered[0::3] = bits3
    return recovered

def interleave_bits_v23(bits1, bits2, bits3, expected_bits):
    return np.stack([bits2, bits3, bits1], axis=1).flatten()

def interleave_bits_v24(bits1, bits2, bits3, expected_bits):
    recovered = np.zeros(expected_bits * 3, dtype=int)
    recovered[1::3] = bits3
    recovered[2::3] = bits2
    recovered[0::3] = bits1
    return recovered

def interleave_bits_v25(bits1, bits2, bits3, expected_bits):
    return np.stack([bits3, bits2, bits1], axis=1).flatten()

def validate_png(byte_data):
    try:
        img = Image.open(io.BytesIO(byte_data))
        img.load()
        return True, img.size
    except:
        return False, None

print("[*] Step 1: Audio Extraction")
print("="*60)

sample_rate, audio_data = wav.read('corrupted_transmission.wav')
audio_data = audio_data.astype(float) / 32768.0

print(f"[+] Loaded: {len(audio_data)/sample_rate:.2f} seconds")

print("[+] Extracting frequency bands...")
band1 = bandpass_filter_v1(audio_data, 15500, 16500, sample_rate, order=5)
band2 = bandpass_filter_v1(audio_data, 17500, 18500, sample_rate, order=5)
band3 = bandpass_filter_v1(audio_data, 19500, 20500, sample_rate, order=5)

samples_per_bit = sample_rate // 1000
EXPECTED_BITS = 5400

print("\n[+] Testing thresholds to find valid PNG...")

thresholds = np.arange(0.05, 0.20, 0.01)

best_result = None

for thresh in thresholds:
    bits1 = demodulate_band_v1(band1, sample_rate, samples_per_bit, thresh)[:EXPECTED_BITS]
    bits2 = demodulate_band_v1(band2, sample_rate, samples_per_bit, thresh)[:EXPECTED_BITS]
    bits3 = demodulate_band_v1(band3, sample_rate, samples_per_bit, thresh)[:EXPECTED_BITS]
    
    recovered = interleave_bits_v1(bits1, bits2, bits3, EXPECTED_BITS)
    
    byte_array = bits_to_bytes_v1(recovered)
    
    if byte_array[:8] == b'\x89PNG\r\n\x1a\n':
        is_valid, size = validate_png(byte_array)
        
        ones_pct = (np.sum(bits1) + np.sum(bits2) + np.sum(bits3)) / (EXPECTED_BITS * 3) * 100
        
        if is_valid:
            print(f"  [OK] Threshold {thresh:.3f}: Valid PNG! Size: {size}, Ones: {ones_pct:.1f}%")
            best_result = (thresh, byte_array, size, ones_pct)
            break
        else:
            print(f"  [~] Threshold {thresh:.3f}: PNG signature OK but corrupt, Ones: {ones_pct:.1f}%")
    else:
        sig_hex = byte_array[:8].hex()
        ones_pct = (np.sum(bits1) + np.sum(bits2) + np.sum(bits3)) / (EXPECTED_BITS * 3) * 100
        print(f"  [X] Threshold {thresh:.3f}: Wrong sig ({sig_hex}), Ones: {ones_pct:.1f}%")

if best_result:
    thresh, byte_array, size, ones_pct = best_result
    
    with open('recovered_payload.dat', 'wb') as f:
        f.write(byte_array)
    
    print(f"\n" + "="*60)
    print(f"[+] SUCCESS!")
    print(f"    Optimal threshold: {thresh:.3f}")
    print(f"    PNG size: {size[0]}x{size[1]}")
    print(f"    Ones ratio: {ones_pct:.1f}%")
    print(f"    Saved: recovered_payload.dat")
    print("="*60)
else:
    print("\n[-] Could not find valid PNG with any threshold!")
    print("[!] The audio file may be corrupted or use different encoding")
    
    print("\n[+] Saving best attempt anyway...")
    
    bits1 = demodulate_band_v1(band1, sample_rate, samples_per_bit, 0.09)[:EXPECTED_BITS]
    bits2 = demodulate_band_v1(band2, sample_rate, samples_per_bit, 0.09)[:EXPECTED_BITS]
    bits3 = demodulate_band_v1(band3, sample_rate, samples_per_bit, 0.09)[:EXPECTED_BITS]
    
    recovered = interleave_bits_v1(bits1, bits2, bits3, EXPECTED_BITS)
    
    byte_array = bits_to_bytes_v1(recovered)
    
    with open('recovered_payload.dat', 'wb') as f:
        f.write(byte_array)
    
    print(f"[+] Saved fallback to: recovered_payload.dat")

print("\n[+] Step 1 Complete!")
