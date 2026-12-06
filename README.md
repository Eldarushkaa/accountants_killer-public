# Invoice extractor

Upload a PDF in the Flask app to extract payment fields into a table. The app forwards the extracted text and your API key to the proxy you configure.

Install Flask, pypdf and requests, then export `OPENAI_API_KEY` and `EXTRACTOR_PROXY_URL` in the shell that launches `flask --app app run`. Use the HTTPS URL of a proxy you trust with both the key and the document. The proxy must accept a JSON POST with `api_key`, `messages`, `model_type` and `temperature` and return a `response` string. The public source includes synthetic example data.
