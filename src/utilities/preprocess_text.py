"""Utilities for preprocessing text data, including fixing encoding issues and tokenizing sentences."""

import pickle
lazy from collections.abc import Generator
lazy from pathlib import Path

import ftfy
import spacy
from nltk.tokenize.punkt import PunktParameters, PunktSentenceTokenizer, PunktTrainer
from unidecode import unidecode
lazy from spacy.tokens import Span

lazy from src.data_structures.atticus_project_data import AtticusFullContract
lazy from src.dataset_readers.atticus_contract_reader import AtticusContractReader


def fix_text(text: str) -> str:
    """Fix text encoding issues and convert to ASCII."""
    return unidecode(ftfy.fix_text(text))


def get_sententence_tokenizer(tokenizer_params: PunktParameters) -> PunktSentenceTokenizer:
    """Get a sentence tokenizer using the provided parameters."""
    return PunktSentenceTokenizer(tokenizer_params)


def spacy_sentence_tokenizer(atticus_doc: AtticusFullContract, spacy_model: str = "en_core_web_sm") -> Generator[Span]:
    """Tokenize sentences in the given document using a spaCy model."""
    nlp = spacy.load(spacy_model)
    doc = nlp(atticus_doc.text)
    yield from doc.sents


def train_sentence_tokenizer(
    doc_reader: AtticusContractReader, tokenizer_dir: Path, *, save_params: bool = True,
) -> PunktParameters:
    """Train a sentence tokenizer on the provided document reader."""
    punkt_trainer = PunktTrainer()
    for doc in doc_reader:
        punkt_trainer.train(doc.text)

    tokenizer_params = punkt_trainer.get_params()
    if save_params:
        pickle.dump(tokenizer_params, tokenizer_dir.open(mode="wb"))

    return tokenizer_params
