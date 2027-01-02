import os
import subprocess

schema_grep_files = {
    "type": "function",
    "function": {
        "name": "grep_files",
        "description": "Search for a text pattern in files relative to the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "pattern": {
                    "type": "string",
                    "description": "The text or regex pattern to search for",
                },
                "file_path": {
                    "type": "string",
                    "description": "File or directory to search in, relative to the working directory (default is the working directory itself)",
                },
            },
            "required": ["pattern"],
        },
    },
}

def grep_files(working_directory: str, pattern: str, file_path: str = ".") -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # 1. Validasi path traversal
        valid_target = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs
        if not valid_target:
            return f'Error: Cannot search in "{file_path}" as it is outside the permitted working directory'

        # 2. Pastikan target ada
        if not os.path.exists(target_path):
            return f'Error: "{file_path}" does not exist'

        # 3. Jalankan grep -rn (rekursif, tunjukkan nomor baris)
        command = ["grep", "-rn", pattern, target_path]
        result = subprocess.run(
            command,
            cwd=working_dir_abs,
            capture_output=True,
            text=True,
            timeout=30,
        )

        # grep exit code 1 = tidak ada hasil, bukan error
        if result.returncode == 1:
            return "No matches found"

        if result.returncode != 0:
            return f"Error: grep exited with code {result.returncode}\n{result.stderr.strip()}"

        return result.stdout.strip() or "No matches found"

    except Exception as e:
        return f"Error: {e}"
