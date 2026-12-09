"""Tokenizer for Atticus contracts."""

import pickle
from pathlib import Path

from nltk.tokenize.punkt import PunktParameters, PunktSentenceTokenizer, PunktTrainer

from src.data_structures.atticus_project_data import AtticusFullContract
from src.dataset_readers.atticus_contract_reader import read_pdfs

TOKENIZER_FILE = Path("models/tokenizers")


def train_sentence_tokenizer(*, reload_params: bool = True, save_params: bool = True) -> PunktParameters:
    """Train a sentence tokenizer on the Atticus contract dataset."""
    doc_reader = read_pdfs()

    if reload_params and TOKENIZER_FILE.exists():
        return pickle.load(TOKENIZER_FILE.open(mode="rb"))

    punkt_trainer = PunktTrainer()
    for doc in doc_reader:
        punkt_trainer.train(doc.text)

    tokenizer_params = punkt_trainer.get_params()
    if save_params:
        pickle.dump(tokenizer_params, TOKENIZER_FILE.open(mode="wb"))

    return tokenizer_params
