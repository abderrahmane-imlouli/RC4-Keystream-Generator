# RC4 Keystream Generator

This project implements the **RC4 stream cipher** in pure Python and generates a pseudorandom keystream from a user-defined secret key.

The generated output is exported as a **1,000,000-bit binary sequence**, making it useful for educational demonstrations and statistical analysis of RC4 output.

## Features

* Pure Python implementation of the RC4 algorithm
* Includes both the Key Scheduling Algorithm (KSA) and Pseudo-Random Generation Algorithm (PRGA)
* Generates a keystream from a custom secret key
* Produces exactly 1,000,000 bits of output
* Saves the generated bit sequence to a text file
* Lightweight and requires no external dependencies

## How It Works

1. Initialize the 256-byte state array.
2. Execute the Key Scheduling Algorithm (KSA) using the provided secret key.
3. Generate pseudorandom bytes with the Pseudo-Random Generation Algorithm (PRGA).
4. Convert each byte into its 8-bit binary representation.
5. Concatenate the bits and save them to `rc4_1M_bits.txt`.

## Requirements

* Python 3.x
* No third-party libraries required

## Usage

Run the script:

```bash
python rc4_generator.py
```

After execution, the program creates:

```
rc4_1M_bits.txt
```

containing one million generated bits.

## Output

Example:

```
011010010111100100010101...
```

The output file can be used for randomness testing, visualization, or educational experiments involving stream ciphers.

## Educational Purpose

This project is intended for learning how the RC4 algorithm operates internally, including its initialization and keystream generation phases. It is also suitable for studying the statistical properties of RC4-generated data.

## Disclaimer

This implementation is provided for educational and research purposes only. RC4 is considered cryptographically obsolete and is no longer recommended for securing modern communications due to well-known weaknesses and biases in its output.
