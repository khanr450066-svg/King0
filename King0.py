import os
import sys
import zipfile

def unpack_obb(obb_file, output_folder):
    with zipfile.ZipFile(obb_file, 'r') as zip_ref:
        zip_ref.extractall(output_folder)
    print(f"Unpacked {obb_file} to {output_folder}")

def repack_obb(input_folder, output_obb_file):
    with zipfile.ZipFile(output_obb_file, 'w', zipfile.ZIP_DEFLATED) as zip_ref:
        for root, dirs, files in os.walk(input_folder):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, input_folder)
                zip_ref.write(file_path, arcname)
    print(f"Repacked {input_folder} to {output_obb_file}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage:\n  To unpack: python obb_tool.py unpack main.obb output_folder\n  To repack: python obb_tool.py repack input_folder output.obb")
        sys.exit(1)
    command = sys.argv[1]
    if command == "unpack" and len(sys.argv) == 4:
        unpack_obb(sys.argv[2], sys.argv[3])
    elif command == "repack" and len(sys.argv) == 4:
        repack_obb(sys.argv[2], sys.argv[3])
    else:
        print("Invalid arguments.")
