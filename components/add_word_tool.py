from langflow.custom import Component
from langflow.io import MessageTextInput, Output
from langflow.schema import Message
import psycopg2

def connect_to_database():
    """Connect to the Postgres database provided by the Docker setup"""
    conn = psycopg2.connect(
        dbname="langflow",
        user="langflow",
        password="langflow",
        host="postgres",
        port="5432"
    )
    conn.autocommit = True    
    return conn.cursor()

def add_word(cursor, word):
    """Add a word to the database"""
    cursor.execute(
        "INSERT INTO words (word) VALUES (%s) ON CONFLICT (word) DO NOTHING;",
        (word,)
    )

class AddWordTool(Component):
    display_name = "Add Word Tool"
    description = "Use this tool to add a new word to the user's vocabulary"
    icon = "code"
    name = "AddWordTool"

    inputs = [
        MessageTextInput(
            name="word",
            display_name="Word",
            info="The word to add to the vocabulary database",
            tool_mode=True,
        ),
    ]

    outputs = [
        Output(display_name="Output", name="output", method="add_new_word"),
    ]

    def add_new_word(self) -> Message:
        try:
            cursor = connect_to_database()
            add_word(cursor, self.word)
            return Message(text=f"Successfully added word: {self.word}")
        except Exception as e:
            return Message(text=f"Error adding word: {str(e)}")
