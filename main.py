import PyPDF2
from gtts import gTTS
from playsound3  import playsound
from tkinter import Tk, filedialog


# playsound("naa-poren.mp3") #for testing


root = Tk()
root.withdraw()

pdf_file = filedialog.askopenfilename(
    title="pdf/small_story.pdf",
    filetypes=[
        ("PDF Files", "*.pdf")
    ]
)


pdf_reader = PyPDF2.PdfReader(pdf_file)

text = ""

for page in pdf_reader.pages:
    page_text = page.extract_text()

    if page_text:
        text += page_text


tts = gTTS(
    text=text,
    lang="en"
)

tts.save("audiobook.mp3")
playsound("audiobook.mp3")