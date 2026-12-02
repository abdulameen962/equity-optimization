import os
import io
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from pypdf import PdfWriter, PdfReader

from src.generate_chapters import generate_chapters_pdf

def add_page_number_overlay(pdf_path):
    """
    Stamps centered page numbers at the bottom middle of every single page.
    """
    reader = PdfReader(pdf_path)
    writer = PdfWriter()
    total_pages = len(reader.pages)
    
    for i, page in enumerate(reader.pages):
        page_num = i + 1
        
        # Create transparent canvas with centered page number
        packet = io.BytesIO()
        can = canvas.Canvas(packet, pagesize=letter)
        can.setFont('Times-Roman', 10)
        can.drawCentredString(306, 36, str(page_num))
        can.save()
        packet.seek(0)
        
        # Merge canvas overlay with page
        overlay_reader = PdfReader(packet)
        page.merge_page(overlay_reader.pages[0])
        writer.add_page(page)
        
    with open(pdf_path, 'wb') as f_out:
        writer.write(f_out)
    print(f"[OK] Successfully stamped centered page numbers on all {total_pages} pages.")

def compile_complete_thesis_pdf():
    """
    Fallback PDF compilation helper when Word COM is not used for full DOCX export.
    Merges an exported Chapters 1-3 PDF ('output/pdf/Chapters_1_to_3.pdf' or
    'Abdulameen Chapter 1 -3.pdf') with ReportLab-generated Chapters 4-5
    ('output/pdf/Chapters_4_and_5.pdf') into 'Abdulameen_Complete_Thesis_Chapters_1_5.pdf'.
    """
    ch1_3_candidates = ["output/pdf/Chapters_1_to_3.pdf", "Abdulameen Chapter 1 -3.pdf"]
    ch1_3_path = next((p for p in ch1_3_candidates if os.path.exists(p)), None)
    ch4_5_path = "output/pdf/Chapters_4_and_5.pdf"
    output_pdf_path = "Abdulameen_Complete_Thesis_Chapters_1_5.pdf"
    
    if ch1_3_path is None:
        raise FileNotFoundError(
            "Pre-exported Chapters 1-3 PDF not found. Run 'python export_and_compile_thesis.py' "
            "to compile directly from 'Abdulameen Chapter 1 -3.docx'."
        )

    # 1. Generate Chapters 4 & 5 PDF
    generate_chapters_pdf(ch4_5_path)
    
    writer = PdfWriter()
    
    # Read Chapters 1-3 (Word export baseline)
    reader1 = PdfReader(ch1_3_path)
    print(f"Loading Chapters 1-3 vector PDF ({len(reader1.pages)} pages)...")
    for page in reader1.pages:
        writer.add_page(page)
        
    # Append Chapters 4 & 5
    reader2 = PdfReader(ch4_5_path)
    print(f"Loading Chapters 4-5 ({len(reader2.pages)} pages)...")
    for page in reader2.pages:
        writer.add_page(page)
        
    with open(output_pdf_path, "wb") as f_out:
        writer.write(f_out)
        
    # 2. Stamp centered page numbers across all pages
    add_page_number_overlay(output_pdf_path)
        
    print(f"\n========================================================")
    print(f"SUCCESS: Complete Thesis PDF compiled successfully!")
    print(f"Final Document: {output_pdf_path}")
    print(f"Total Pages: {len(writer.pages)}")
    print(f"========================================================")

if __name__ == '__main__':
    compile_complete_thesis_pdf()
