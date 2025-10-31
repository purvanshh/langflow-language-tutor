from langflow.custom import Component
from langflow.io import Output
from langflow.schema import Message
import psycopg2

def load_words():
    """Load all words from the database"""
    conn = psycopg2.connect(
        dbname="langflow",
        user="langflow",
        password="langflow",
        host="postgres",
        port="5432"
    )    
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM words;
    """)
    rows = cursor.fetchall()
    return map(lambda row: row[0], rows)

class WordLoader(Component):
    display_name = "Word Loader"
    description = "Load words from the vocabulary database"
    icon = "code"
    name = "WordLoader"

    outputs = [
        Output(display_name="Output", name="output", method="build_output"),
    ]

    def build_output(self) -> Message:
        try:
            words = ", ".join(load_words())
            return Message(text=words)
        except Exception as e:
            return Message(text=f"Error loading words: {str(e)}")
