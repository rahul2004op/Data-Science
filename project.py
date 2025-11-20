import exifread
import hashlib
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os
from datetime import datetime

def extract_metadata(image_path):
    metadata = {}
    with open(image_path, "rb") as f:
        tags = exifread.process_file(f)
        for tag in tags.keys():
            metadata[tag] = str(tags[tag])
    return metadata

def get_file_hashes(file_path):
    with open(file_path, "rb") as f:
        data = f.read()
        md5_hash = hashlib.md5(data).hexdigest()
        sha1_hash = hashlib.sha1(data).hexdigest()
    return md5_hash, sha1_hash

def generate_report(image_path, metadata, md5, sha1):
    image_name = os.path.basename(image_path)
    report_name = f"ForensicReport_{image_name.split('.')[0]}.pdf"
    c = canvas.Canvas(report_name, pagesize=letter)
    width, height = letter

    c.setTitle(f"Forensic Report - {image_name}")
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, height - 50, "Digital Forensic Report for Image")

    c.setFont("Helvetica", 10)
    c.drawString(50, height - 70, f"Analyzed File: {image_name}")
    c.drawString(50, height - 85, f"Generated On: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, height - 110, "File Hashes")
    c.setFont("Helvetica", 10)
    c.drawString(70, height - 125, f"MD5 Hash: {md5}")
    c.drawString(70, height - 140, f"SHA1 Hash: {sha1}")

    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, height - 170, "Metadata Extracted")

    c.setFont("Helvetica", 9)
    y = height - 185
    for tag, value in metadata.items():
        text = f"{tag}: {value}"
        # Truncate long lines to fit the page width approx
        if len(text) > 120:
            text = text[:117] + "..."
        c.drawString(70, y, text)
        y -= 12
        if y < 50:
            c.showPage()
            y = height - 50
            c.setFont("Helvetica", 9)

    c.save()
    return report_name

def forensic_image_tool(image_path):
    print("DIGITAL FORENSIC TOOL FOR IMAGES")
    print(f"Analyzing {image_path}")

    if not os.path.exists(image_path):
        print("Error: File not found!")
        return

    metadata = extract_metadata(image_path)
    print("--- METADATA ---")
    for tag, value in metadata.items():
        print(f"{tag}: {value}")

    md5, sha1 = get_file_hashes(image_path)
    print("--- FILE HASHES ---")
    print(f"MD5: {md5}")
    print(f"SHA1: {sha1}")

    report_name = generate_report(image_path, metadata, md5, sha1)
    print(f"Report generated successfully: {report_name}")

if __name__ == "__main__":
    image_path = input("Enter image file path (e.g., 2521559.jpg): ").strip('"').lstrip('\ufeff')
    forensic_image_tool(image_path)

