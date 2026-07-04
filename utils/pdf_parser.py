import fitz

def extract_text_from_pdf(uploaded_file):

    file_bytes = uploaded_file.getvalue()  # ✅ safest for Streamlit

    pdf = fitz.open(stream=file_bytes, filetype="pdf")

    text = ""

    for page in pdf:
        text += page.get_text()

    pdf.close()

    return text