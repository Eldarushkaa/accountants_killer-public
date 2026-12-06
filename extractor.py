import os

import requests

class Extractor:
    def __init__(self, APIkey, model = "gpt-4-0125-preview"):
        self.APIkey = APIkey
        self.model = model
        self.system_prompt = "FILL_THIS"
    
    def generate(self, prompt, t = 1):
        messages = [{"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": prompt}]

        response = requests.post(
            os.environ["EXTRACTOR_PROXY_URL"],
            json={"api_key": self.APIkey, "messages": messages, "model_type": self.model, "temperature": t}
        )
        resp = response.json()["response"]
        return resp
    
    # return {"code": code, "message": message, "response": response, "parsed_response": parsed response}
    def parse_response(self, response):
        amount = float(response.split("Amount:")[-1].split("\n")[0].strip(''' \n'"''').replace(',', '.')) if "Amount:" in response else None
        currency = response.split("Currency:")[-1].split("\n")[0].strip(''' \n'"''') if "Currency:" in response else None
        IBAN = response.split("IBAN:")[-1].split("\n")[0].strip(''' \n'"''') if "IBAN:" in response else None
        payer = response.split("Payer:")[-1].split("\n")[0].strip(''' \n'"''') if "Payer:" in response else None
        recepient = response.split("Recepient:")[-1].split("\n")[0].strip(''' \n'"''') if "Recepient:" in response else None
        b_line = response.split("Budget line:")[-1].split("\n")[0].strip(''' \n'"''') if "Budget line:" in response else None
        desc = response.split("Description:")[-1].split("\n")[0].strip(''' \n'"''') if "Description:" in response else None
        details = response.split("Payment details:")[-1].split("\n")[0].strip(''' \n'"''') if "Payment details:" in response else None
        code, message = 200, "correct"
        if amount is None and currency is None and IBAN is None and payer is None and recepient is None and\
                b_line is None and desc is None and details is None:
            code, message = 404, "Problem with connection"
        elif amount is None:
            code, message = 411, "Amount is absent"
        elif currency is None:
            code, message = 412, "Currency is absent"
        elif IBAN is None:
            code, message = 413, "IBAN is absent"
        
        parsed_response = {"Amount": amount, "Currency": currency, "IBAN": IBAN, "Payer": payer, "Recepient": recepient, 
                           "Budget line": b_line, "Description": desc, "Details": details}
        return {"code": code, "message": message, "response": response, "parsed_response": parsed_response}
        
        
        
    def process_document(self, text):
        prompt = f'''Example of the document:
Example Industries billed Example Customer EUR 25.00 for internet service. Payment reference EXAMPLE-1. No IBAN provided.
Answer to this example:
Amount: 25.00
Currency: EUR
IBAN: Not provided
Payer: Example Customer
Recepient: Example Industries
Budget line: Telecommunications
Description: Internet service
Payment details: Invoice EXAMPLE-1.
####
There is a text of document: {text}
Please, read the example and extract from document above following information: 
 
Amount: an amount of the payment 
Currency: currency of the payment
IBAN: IBAN of the payment
Payer: the payer 
Recepient: the recepient 
Budget line: category of the payment 
Description: brief description of the payment (not more than 7 words) 
Payment details
####
Your answer:
'''
        return self.parse_response(self.generate(prompt))