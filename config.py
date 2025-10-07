from pathlib import Path

ROOT = Path(r"C:\Users\Drew\Desktop\classes\Stats 551\Project\ContextoBot")
DATA_DIR = ROOT / "data"
WORDS_CSV = DATA_DIR / "words.csv"
ANSWERS_CSV = DATA_DIR / "answers.csv"

def load_words():
    import pandas as pd
    return pd.read_csv(WORDS_CSV)

def load_answers():
    import pandas as pd
    return pd.read_csv(ANSWERS_CSV)