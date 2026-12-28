"""Data structures for various projects."""

from typing import NamedTuple


class AmazonBookReview(NamedTuple):
    """Data structure for an Amazon book review."""

    reviewer_id: str
    asin: str
    reviewer_name: str
    helpful: tuple[int, int]
    review_text: str
    overall: float
    summary: str
    unix_review_time: int
    review_time: str

    def __eq__(self, other: object, /) -> bool:
        """Check equality of two AmazonBookReview instances, ignoring the 'review_time' field."""
        ignore_fields = {"id"}
        return all((value == other.__dict__[key]) for key, value in self.__dict__.items()
                   if key not in ignore_fields)

    def __ne__(self, other: object, /) -> bool:
        """Check inequality of two AmazonBookReview instances."""
        return not self.__eq__(other)

    def __hash__(self) -> int:
        """Compute a hash value for the AmazonBookReview instance."""
        return hash(tuple((key, value) for key, value in self.__dict__.items() if key != "review_time"))
