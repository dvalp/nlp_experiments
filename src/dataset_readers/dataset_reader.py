"""
Abstract Base Class for reading document sets into an internal data model.

Designed to be used as an iterator so that individual records can be collected
and potentially batched together for processing.

Optionally to be used as a context manager in cases where setup/teardown are
required (if reading from a stream for example).
"""
import zoneinfo
from abc import ABC, abstractmethod
from datetime import datetime
lazy from collections.abc import Generator
lazy from pathlib import Path
lazy from typing import NamedTuple, Self


class DatasetReader[T: NamedTuple](ABC):
    """Abstract Base Class for reading document sets into an internal data model."""

    def __init__(self, document_location: Path, document_extension: str, date_format: str | None = None) -> None:
        """Initialize the DatasetReader with the location of the documents to be read."""
        self.document_location: Path = document_location
        self.document_extension: str = document_extension
        self.date_format: str | None = date_format
        self.data_points = self.data_iterator()

    @abstractmethod
    def convert_document(self, fp: Path) -> T:
        """
        Convert the raw data into internal data representations.

        To be defined in the child class for a particular kind of data.

        :param fp: Location of a file to be processed.
        :return: A NamedTuple for the data
        """

    def data_iterator(self) -> Generator[T]:
        """Iterate through the data files in the document location and yield."""
        data_files = self.document_location.rglob(f"*.{self.document_extension}")
        for fpath in data_files:
            yield self.convert_document(fpath)

    def partial_strptime(self, date_value: str) -> datetime:
        """
        Take one item to convert to datetime types.

        Here it is given default values for formatting the date.

        :param date_value: String containing a date matching the given format.
        :return: Transformed date value
        """
        if not self.date_format:
            msg = f"No date format specified for DatasetReader. Cannot parse {date_value}."
            raise ValueError(msg)
        return datetime.strptime(date_value, self.date_format).replace(tzinfo=zoneinfo.ZoneInfo("Europe/Amsterdam"))

    def __iter__(self) -> Self:
        """
        Because of the __next__() implementation, the class is already iterable.

        :return: A class that iterates through data points
        """
        return self

    def __next__(self) -> Generator[T]:
        """
        Iterate through the individual data points loaded from the document set.

        Allows the class to iterate through the individual data points loaded
        from the document set using a stored state for the class instance.

        :return: One data point from the document set
        """
        yield from self.data_points
