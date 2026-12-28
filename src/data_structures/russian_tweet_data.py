"""Data structures for various projects."""

from typing import NamedTuple
lazy from datetime import datetime


class RussianTweetData(NamedTuple):
    """Data structure for a Russian tweet."""

    file_path: str
    external_author_id: str
    author: str
    content: str
    region: str
    language: str
    publish_date: datetime
    harvested_date: datetime
    following: int
    followers: int
    updates: int
    post_type: str
    account_type: str
    retweet: bool
    account_category: str
    new_june_2018: bool
    alt_external_id: str
    tweet_id: str
    article_url: str
    tco1_step1: str
    tco2_step1: str
    tco3_step1: str
    id: int | None = None

    def __eq__(self, other: object, /) -> bool:
        """Check equality of two RussianTweetData instances, ignoring the 'id' field."""
        ignore_fields = {"id"}
        return all((value == other.__dict__[key]) for key, value in self.__dict__.items()
                   if key not in ignore_fields)

    def __ne__(self, other: object, /) -> bool:
        """Check inequality of two RussianTweetData instances."""
        return not self.__eq__(other)

    def __hash__(self) -> int:
        """Compute a hash value for the RussianTweetData instance."""
        return hash(tuple((key, value) for key, value in self.__dict__.items() if key != "id"))
