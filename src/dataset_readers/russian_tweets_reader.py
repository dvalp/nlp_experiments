"""
Document reader class for the Russian tweet collection from fivethirtyeight.

https://fivethirtyeight.com/features/why-were-sharing-3-million-russian-troll-tweets/

Inherits from the ABC DatasetReader.
"""
import csv
from pathlib import Path
lazy from collections.abc import Generator

from src.data_structures.russian_tweet_data import RussianTweetData
from src.dataset_readers.dataset_reader import DatasetReader


class RussianTweetReader(DatasetReader):
    """Reader for the Russian troll tweet dataset."""

    def __init__(
            self,
            document_location: Path = Path("../data/russian-troll-tweets"),
            document_extension: str = "csv",
            date_format: str = "%m/%d/%Y %H:%M",
    ) -> None:
        """Initialize the RussianTweetReader with the location of the documents to be read."""
        super().__init__(document_location, document_extension, date_format)

    def convert_document(self, fp: Path) -> Generator[RussianTweetData]:
        """
        Convert all rows from a given CSV file into internal data objects.

        This method reads a CSV file containing Russian troll tweets and
        converts each row into a RussianTweetData object, yielding them one by one.

        :param fp: Path to the CSV file to process
        :return: Generator of RussianTweetData objects
        """
        csv_reader = csv.reader(fp.open())
        headers = next(csv_reader)
        for row in csv_reader:
            fields = list(zip(headers, row, strict=True))
            fields.append(("file_path", str(fp)))

            tweet_data = self.convert_data_types(dict(fields))

            yield RussianTweetData(**tweet_data)

    def convert_data_types(self, tweet_data: dict) -> dict:
        """
        Convert the string values that have been imported from the CSV.

        :param tweet_data: One row (tweet) from the CSV
        :return: Dict with converted fields
        """
        actions = (
            (int, {"following", "followers", "updates"}),
            (bool, {"retweet", "new_june_2018"}),
            (self.partial_strptime, {"publish_date", "harvested_date"})
        )

        for (action, fields) in actions:
            for field in fields:
                tweet_data[field] = action(tweet_data[field])

        return tweet_data
