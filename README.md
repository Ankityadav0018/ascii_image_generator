# LPU Project 1 — ASCII Art Collection

**Course:** Python and Full Stack  
**Character:** Robert Downey Jr. as Iron Man

---

## Project purpose

This project demonstrates various approaches to generating ASCII art from an image of Robert Downey Jr. as Iron Man, using only fundamental Python concepts: `while` loops and `if-else` conditional statements. No external libraries or image converters are used at runtime in these scripts.

---

## Code Files

### `1photo.py`

This script generates a basic ASCII art representation with a resolution of 85 rows by 100 columns. It uses nested `while` loops and `if-else` statements for character mapping. The background is generally light, making the subject visible, but might contain some blank spaces.

-   **Lines of code:** ~3,600
-   **Rows in ASCII art:** 85
-   **Columns in ASCII art:** 100
-   **Logic:** `while` loops and `if-else` statements for character mapping.
-   **Characters used:** A mix of characters, with a lighter background that may include blank spaces.

### `2photo.py`

This version of the ASCII art is an optimized rendition, also with a resolution of 85 rows by 100 columns. It utilizes an enhanced character mapping logic within `while` loops and `if-else` statements to produce a clearer and slightly more detailed output compared to `1photo.py`. The code is structured to be relatively compact while maintaining recognizability.

-   **Lines of code:** ~5,700
-   **Rows in ASCII art:** 85
-   **Columns in ASCII art:** 100
-   **Logic:** Optimized `while` loops and `if-else` statements for character mapping based on pixel data.
-   **Characters used:** A mix of characters, aiming for better detail and a generally lighter background.

### `3photo.py`

This script generates a **full, high-resolution ASCII art representation** of Iron Man (Robert Downey Jr.) using an extensive set of `while` loops and `if-else` conditional statements. Each pixel's character is determined by explicit `if-else` logic based on its row and column coordinates. This version provides the highest detail among the `.py` files by sacrificing code compactness for maximum resolution using pure Python logic.

-   **Lines of code:** ~14,500
-   **Rows in ASCII art:** 153
-   **Columns in ASCII art:** 180
-   **Logic:** Extensive `while` loops and `if-else` statements, with explicit character mapping for every position to achieve high detail.
-   **Characters used:** A dense range of ASCII characters to represent intricate image details.

---

## How to run

**Requirements:** Python 3.6+ (No external libraries needed for any of the `.py` files)

To run any of the scripts:

1.  **Navigate to the project directory:**

    ```bash
    cd "/Users/ankityadav/Downloads/project 1"
    ```

2.  **Run the desired script (e.g., for `3photo.py`):**

    ```bash
    python3 3photo.py
    ```

    Replace `3photo.py` with `1photo.py` or `2photo.py` to run other versions.

**Note:** For the best visual experience, use a terminal with a **small font size** and a **wide window** (at least 180 characters wide for `3photo.py`, or 100 characters for `1photo.py` and `2photo.py`).

---

## Academic integrity

This project is submitted as part of LPU coursework. It is expected to be your own work. Do not copy from others or from online sources without proper attribution.
