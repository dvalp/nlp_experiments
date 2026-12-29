"""
Define the TweetDoc class, which represents a tweet document in the database.

It also provides a function to insert tweet documents into the database.
"""
import json
from pathlib import Path

from sqlalchemy import Boolean, Column, DateTime, Integer, Sequence, String, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

from src.russian_tweets.russian_tweets_json import flatten_tweets

with Path("../../db_config.json").open("r") as f:
    config = json.load(f)

engine = create_engine(config["sqlite"]["connection_string"], echo=True)
Session = sessionmaker(bind=engine)
Base = declarative_base()


class TweetDoc(Base):
    """Represents a tweet document in the database."""

    __tablename__ = 'russian_tweets'

    id = Column(Integer, Sequence('tweet_id_seq'), primary_key=True)
    external_author_id = Column(String(20))
    author = Column(String(20))
    content = Column(String(1000))
    region = Column(String(20))
    language = Column(String(20))
    publish_date = Column(DateTime)
    harvested_date = Column(DateTime)
    following = Column(Integer)
    followers = Column(Integer)
    updates = Column(Integer)
    post_type = Column(String(20))
    account_type = Column(String(20))
    retweet = Column(Boolean)
    account_category = Column(String(20))
    new_june_2018 = Column(Boolean)
    alt_external_id = Column(String(20))
    tweet_id = Column(String(20))
    article_url = Column(String(100))
    tco1_step1 = Column(String(300))
    tco2_step1 = Column(String(300))
    tco3_step1 = Column(String(300))

    def __eq__(self, other: object) -> bool:
        """Compare two TweetDoc instances for equality based on their attributes."""
        ignore_fields = {"_sa_instance_state", "id"}
        return all((value == other.__dict__[key]) for key, value in self.__dict__.items()
                   if key not in ignore_fields)

    def __ne__(self, other: object) -> bool:
        """Compare two TweetDoc instances for inequality based on their attributes."""
        return not self.__eq__(other)

    def __hash__(self) -> int:
        """Compute a hash value for the TweetDoc instance based on its attributes."""
        ignore_fields = {"_sa_instance_state", "id"}
        return hash(tuple((key, value) for key, value in self.__dict__.items() if key not in ignore_fields))

    def __repr__(self) -> str:
        """Return a string representation of the TweetDoc instance."""
        return (f"<TweetDoc(external_author_id='{self.external_author_id}', author='{self.author}', " 
               f"content='{self.content}', region='{self.region}', language='{self.language}', " 
               f"publish_date='{self.publish_date}', harvested_date='{self.harvested_date}', " 
               f"following='{self.following}', followers='{self.followers}', updates='{self.updates}', " 
               f"post_type='{self.post_type}', account_type='{self.account_type}', retweet='{self.retweet}', " 
               f"account_category='{self.account_category}', new_june_2018='{self.new_june_2018}', " 
               f"alt_external_id='{self.alt_external_id}', tweet_id='{self.tweet_id}', " 
               f"article_url='{self.article_url}', tco1_step1='{self.tco1_step1}', tco2_step1='{self.tco2_step1}', " 
               f"tco3_step1='{self.tco3_step1}')>")


def tweets_to_db() -> None:
    """
    Insert tweet documents into the database.

    If a tweet document with the same tweet_id already exists, it will not be added again.
    """
    Base.metadata.create_all(engine)
    session = Session()
    try:
        for tweet in flatten_tweets():
            tweet_doc = TweetDoc(**tweet)
            results = session.query(TweetDoc).filter_by(tweet_id=tweet_doc.tweet_id)
            if not any(tweet_doc == result for result in results):
                session.add(tweet_doc)
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()
