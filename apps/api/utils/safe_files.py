import re
import os

def sanitize_filename(filename: str) -> str:
    """
    Sanitize a filename, making it safe for the local filesystem.
    Removes potentially dangerous characters and path traversal attempts.
    """
    if not filename:
        return "unnamed_file"
    
    # Strip path information if someone passed a full path
    filename = os.path.basename(filename)
    
    # Remove characters that aren't letters, numbers, spaces, dots, dashes, or underscores
    # Supports both English and Arabic characters
    sanitized = re.sub(r'[^\w\s.\-]', '_', filename)
    
    # Replace multiple spaces with a single space
    sanitized = re.sub(r'\s+', ' ', sanitized)
    
    return sanitized.strip()
