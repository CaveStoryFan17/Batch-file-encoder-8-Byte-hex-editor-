# Batch File Obfuscator (8 Byte File Hex Editor)

A lightweight Python utility that overwrites the first 8 bytes of any target file with custom hexadecimal values.
By default, this script is configured to inject a UTF-16 LE Byte Order Mark (FF FE) followed by &cls and a Windows newline (26 63 6C 73 0D 0A), which is commonly used to obfuscate or format Windows batch scripts.

# Prerequisites

• Python 3.x (uses only built-in standard libraries; no external packages required).

# Usage

1. Run the script in your terminal or double-click the .py file:bash
python your_script_name.py
Use code with caution.
2. When prompted with Ënter file name or path, type or paste the path to your target file (for example, script.bat or C:\path\to\file.bin) and press Enter.
3. The script will immediately overwrite the first 8 bytes and display Updated the first 8 bytes!.
4. Press Enter again to close the window.

# Customizing the Bytes

To write different header bytes, open the script in a code editor and modify the b1 through b8 variables using valid two-character hexadecimal strings:
python
b1 = "FF"
b2 = "FE"
b3 = "26"
b4 = "63"
b5 = "6C"
b6 = "73"
b7 = "0D"
b8 = "0A"
Use code with caution.

# Warning

This tool modifies files in-place without creating a backup. Because it overwrites existing data at the very beginning of the file rather than inserting new bytes, make sure to keep a backup copy of important files before running the script.

- I included "remover.py" which works the same as the main script, it just converts your file back into regular ASCII text.

This README.md file was made mostly using AI
