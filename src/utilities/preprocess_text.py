import pickle
from pathlib import Path

import ftfy
import spacy
from unidecode import unidecode
from nltk.tokenize.punkt import PunktParameters, PunktSentenceTokenizer, PunktTrainer

from src.dataset_readers.dataset_reader import DatasetReader


def fix_text(text: str) -> str:
    return unidecode(ftfy.fix_text(text))


def get_sententence_tokenizer(tokenizer_params: PunktParameters) -> PunktSentenceTokenizer:
    return PunktSentenceTokenizer(tokenizer_params)


def spacy_sentence_tokenizer(atticus_doc, spacy_model: str = "en_core_web_sm"):
    nlp = spacy.load(spacy_model)
    doc = nlp(atticus_doc.text)
    yield from doc.sents


def train_sentence_tokenizer(doc_reader: DatasetReader, tokenizer_dir: Path, save_params: bool = True) -> PunktParameters:
    punkt_trainer = PunktTrainer()
    for doc in doc_reader:
        punkt_trainer.train(doc.text)

    tokenizer_params = punkt_trainer.get_params()
    if save_params:
        pickle.dump(tokenizer_params, tokenizer_dir.open(mode="wb"))

    return tokenizer_params
