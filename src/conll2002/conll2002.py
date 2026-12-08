"""Functions to parse the CoNLL-2002 dataset for named entity recognition (NER).

It reads the dataset from a gzipped file, processes the
tokens, and prepares sentences along with their corresponding named entities.
The output is a generator that yields dictionaries containing sentences and
their associated named entities.
"""

import gzip
from typing import Any, NamedTuple
lazy from collections.abc import Generator


class NamedEntity(NamedTuple):
    """Represents a named entity with its text and entity type."""

    entity: str
    etype: str


class Token(NamedTuple):
    """Represents a token with its text, part-of-speech tag, and named entity tag."""

    text: str | None
    pos: str | None
    ner: str | None


FILENAME = "data/conll2002/ned.testb.gz"


def parse_conll2002(max_items: int = 10) -> Generator[Token]:
    """Parse the CoNLL-2002 dataset from a gzipped file and yield tokens."""
    with gzip.open(FILENAME, "rt", encoding="ISO-8859-1") as zf:
        next(zf)
        for idx, line in enumerate(zf):
            if not line.strip():
                yield Token(None, None, None)
            else:
                yield Token(*line.split())
            if max_items and (idx > max_items):
                break


def prep_sentences(max_items: int = 10) -> Generator[dict[str, str | list[Any]], Any]:
    """Prepare sentences and their named entities from the CoNLL-2002 dataset."""
    sentence = []
    entities = []
    entity = []
    etype = ""

    for token in parse_conll2002(max_items):
        if token.text:
            sentence.append(token.text)
            ner = token.ner
            if ner and ner[0] in "BI":
                if ner[0] == "B":
                    etype = ner.split("-")[-1]
                entity.append(token.text)
            elif entity:
                entities.append(NamedEntity(entity=" ".join(entity), etype=etype))
                entity = []
        else:
            if entity:
                entities.append(NamedEntity(entity=" ".join(entity), etype=etype))
                entity = []
            yield {"sentence": " ".join(sentence), "entities": entities}
            sentence = []
            entities = []
    if sentence:
        yield {"sentence": " ".join(sentence), "entities": entities}


if __name__ == "__main__":
    print(list(prep_sentences(max_items=100)))
