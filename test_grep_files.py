from functions.grep_files import grep_files

# 1. Test pattern yang ada
result = grep_files("calculator", "def ")
print("grep 'def ' in calculator:")
print(result)
print()

# 2. Test pattern yang tidak ada
print("grep 'XYZ_NONEXISTENT' in calculator:")
print(grep_files("calculator", "XYZ_NONEXISTENT"))
print()

# 3. Test file spesifik
print("grep 'import' in main.py:")
print(grep_files("calculator", "import", "main.py"))
print()

# 4. Test path traversal
print("grep outside working dir:")
print(grep_files("calculator", "root", "/etc/passwd"))
