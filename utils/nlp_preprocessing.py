
import re
import unicodedata
from nltk.stem import WordNetLemmatizer

def preprocess_user_query(user_query):

    if not isinstance(user_query, str):
        raise TypeError("user_query must be a string.")

    text = unicodedata.normalize("NFKC", user_query)

    text = text.lower()

    text = text.replace("’", "'").replace("‘", "'")

    text = text.strip()

    text = re.sub(r"\s+", " ", text)

    text = re.sub(r"[!?]{2,}", "?", text)

    return text
