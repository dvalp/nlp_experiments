"""Reader for the Amazon review dataset."""
from typing import NamedTuple
lazy from collections.abc import Generator
lazy from pathlib import Path

import json_lines

from src.dataset_readers.dataset_reader import DatasetReader


class AmazonReviewReader(DatasetReader):
    """Reader for the Amazon review dataset."""

    def __init__(self, document_location: Path, document_extension: str = "jsonl") -> None:
        """Initialize the AmazonReviewReader with the location of the documents to be read."""
        super().__init__(document_location, document_extension)
    def convert_document(self, fp: Path) -> Generator[NamedTuple]:
        """Convert the raw data into dictionary representations."""
        with json_lines.open(fp) as f:
            yield from f
