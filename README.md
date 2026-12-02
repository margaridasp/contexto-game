# Contexto Game

## Requirements and installation

Python 3.11 or newer is required. The dependencies are Sentence Transformers, PyTorch, and NumPy.

Create and activate a virtual environment and install them with:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

PyTorch package availability can vary by platform; refer to the [official PyTorch installation selector](https://pytorch.org/get-started/locally/) if pip needs a platform-specific install command.

## Run

Start the experiment from the project directory:

```bash
python main.py
```

The command-line experiment loads the model once, encodes the initial examples, prints vector dimensions and a short sample of values, then randomly selects and displays a target from the example words. Enter comma-separated candidate words, or press Enter to use the other example words. Enter `q` at the continue prompt to quit. Each round picks a new random target without reloading the model.

## Streamlit game

Launch the word comparison game from the project directory:

```bash
streamlit run streamlit_app.py
```

Choose a target word, then enter words one at a time to see their rounded semantic distance scores. The target stays visible while you play. Scores below 500 have a green background, scores from 500 through 700 are yellow, and scores above 700 are red. Use Reset to clear the round and choose another target.

## Experimentation

Try related and unrelated words, for example:

- `beach, ocean, sand, swimming`
- `dog, cat, animal, pet`
- `computer, programming, software, hardware`
- `car, vehicle, road, transport`

Compare how rankings change when you change the target or mix related and unrelated candidates.

## Limitations

- The model's semantic representations are learned from training data and reflect its patterns and limitations.
- A word can have multiple meanings, while a single-word input provides little context to distinguish them.
- Different embedding models can produce different vectors and similarity scores.
- These scores and rankings are not necessarily comparable to Contexto's proprietary rankings.

## Project structure

```text
contexto-game/
├── main.py
├── streamlit_app.py
├── requirements.txt
├── README.md
├── .gitignore
└── src/
    ├── __init__.py
    └── embeddings.py
```
