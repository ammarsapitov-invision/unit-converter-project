# Unit Converter (Console & Textual TUI)

A Python 3 unit conversion project featuring a modular **console unit converter** and an interactive **Textual terminal UI (TUI)** companion. Both support **seven measurement categories** (**Length**, **Weight**, **Temperature**, **Storage**, **Speed**, **Area**, and **Volume**), category-aware input handling, and session conversion history.

## Features
- **Seven Measurement Categories:**
  - **Length:** `meter`, `km`, `cm`, `miles`, `feet`, `inches`, `yards`
  - **Weight:** `kg`, `gram`, `pound`, `oz`
  - **Temperature:** `celsius`, `fahrenheit`, `kelvin`
  - **Storage:** `kb`, `mb`, `gb`, `tb`
  - **Speed:** `m/s`, `km/h`, `mph`, `knots`
  - **Area:** `sq_m`, `sq_km`, `sq_ft`, `acres`, `hectares`
  - **Volume:** `ml`, `liter`, `gallon`, `cup`, `fl_oz`
- **Validation & Negative-Value Rules:**
  - Re-prompts on invalid categories, invalid units, and non-numeric amounts.
  - Allows negative values for **temperature**, while rejecting negative values for non-temperature categories (`length`, `weight`, `storage`, `speed`, `area`, and `volume`).
- **Session History:** Keeps track of completed conversions during the active session (`history` in the console script, or the live history panel in the Textual TUI).
- **Console + Textual TUI:** Run the classic CLI script or launch the interactive Textual interface.

## How to Run

### 1. Console Script (Primary)
1. Ensure **Python 3** is installed.
2. Place the console script in your project folder (e.g., `conversion.py`).
3. Run it in your terminal:
   ```bash
   python3 conversion.py
