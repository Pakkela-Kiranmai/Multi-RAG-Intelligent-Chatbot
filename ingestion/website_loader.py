
import requests
from bs4 import BeautifulSoup
from langchain_core.documents import Document


def load_website(url):

    response = requests.get(
        url,
        timeout=20,
        headers={"User-Agent": "Mozilla/5.0"}
    )

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Remove unnecessary HTML elements
    for element in soup(["script", "style", "nav", "footer", "header"]):
        element.decompose()

    # Extract webpage text
    text = soup.get_text(separator=" ", strip=True)

    if not text:
        raise ValueError("No readable content found on the website.")

    document = Document(
        page_content=text,
        metadata={"source": url}
    )

    print("Website loaded successfully!")
    print("Extracted characters:", len(text))

    return [document]
