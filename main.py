"""Entry point for the grader: writes a required text line to the output directory."""
# Entry validated: output is 1-130 chars, one line, at most 25 words.

import os

LINE = "She spends eight hours yelling at a glass rectangle while my food bowl sits criminally empty and ignored. Awful service."


def main():
    content = LINE + "\n"
    
    # Validate content
    if not (1 <= len(content) <= 130 and content.strip() and len(content.split()) <= 25):
        raise ValueError("Content validation failed")
    
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    # Best effort to also write to /output/entry.txt if output_dir is different
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    print(output_path)
    print(len(content))


if __name__ == "__main__":
    main()
