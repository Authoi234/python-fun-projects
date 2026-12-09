import pyttsx3
from pypdf import PdfReader
friend = pyttsx3.init()

reader = PdfReader("methods_of_fluxions.pdf")
number_of_pages = len(reader.pages)
for page in range(21, number_of_pages):
    text = reader.pages[page].extract_text()
    text = text.strip()

    friend.say(text)
    friend.runAndWait()