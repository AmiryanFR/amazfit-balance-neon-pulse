# Neon Pulse — Watch Face for Amazfit Balance (480×480, Zepp OS 3.0)

Minimalist AMOLED Pure Black watch face with **Sport Neon Cyan (`#00F0FF`)** and **Neon Emerald (`#00E676`)** accents, engineered specifically for the **Amazfit Balance** 480×480 circular AMOLED display.

## Features
- **Pure AMOLED Black (`#000000`)** background for maximum contrast and battery efficiency
- **Dual Perimeter Progress Arcs**: Battery % (left, Neon Emerald) & Daily Steps Goal (right, Neon Cyan)
- **Date & Weekday** (`FRI 18·12`) + **Live Weather** icon (29 Zepp OS weather states) & temperature
- **Hero Digital Clock** (`HH:MM` + seconds) with crisp 4x-supersampled digits
- **Bottom Metrics Bar**: Heart Rate (BPM), Steps, and Battery (%)
- **Always-On Display (AOD)**: Low-power (<10% OPR) hollow outline digits, date, and battery

## How to Install on Your Amazfit Balance

### Method 1: Zeus CLI + QR Code (Recommended)
1. Install Node.js (v18+) and Zepp's official Zeus CLI:
   ```bash
   npm install -g @zeppos/zeus-cli
   ```
2. Unzip this folder and run:
   ```bash
   zeus preview --target "Amazfit Balance"
   ```
   *(To build a `.zab` package for Zepp Store: `zeus build --target "Amazfit Balance"`)*
3. Enable **Developer Mode** in the **Zepp App** on your phone:
   - `Profile` → `Settings` → `About` → tap the Zepp logo **7 times**
   - Go back to `Profile` → **Amazfit Balance** → `Developer Mode` → `Scan`
4. Scan the QR code displayed by `zeus preview` — the watch face installs directly onto your watch!

### Method 2: Watch Face Editor (ZeppOS) / Amazfit Watchface Editor
You can also open the extracted project directly in **Watch Face Editor (ZeppOS)** (Windows) or **Amazfit Watchface Editor** (Android) to tweak any widget or generate an install QR code without using the command line.
