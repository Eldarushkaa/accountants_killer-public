import os

from pypdf import PdfReader
from extractor import Extractor


def read_pdf(filename):
    reader = PdfReader(filename)
    text = ''
    for page in reader.pages:
        text += page.extract_text() + '\n'
    return text


def make_table(text):
    gpt = Extractor(os.environ["OPENAI_API_KEY"])
    data = gpt.process_document(text)['parsed_response']
    data_list = [[], []]
    for key, value in data.items():
        data_list[0].append(key)
        data_list[1].append(value)
    return data_list
