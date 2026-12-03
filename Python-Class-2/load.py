from pypdf import PdfReader

def load_pdf(path):
    reader = PdfReader(path)
    text =""
    for page in reader.pages:
        text+=page.extract_text()
    return text    

if __name__ == "__main__" :
    text=load_pdf("/Users/saroj/Documents/python- excel & rag/sample pdf/employee_policy_rulebook_sample.pdf")
    print(text[0:300])   