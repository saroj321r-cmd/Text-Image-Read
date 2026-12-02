from pypdf import PdfReader
from PIL import Image 

reader = PdfReader("/Users/saroj/Documents/Python/sample pdf/employee_policy_rulebook_sample.pdf")

print(len(reader.pages))


for page in reader.pages:
    text = page.extract_text()
    print(text)