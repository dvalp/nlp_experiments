"""Read the Atticus contract dataset and convert it into internal data representations."""

import csv
from itertools import zip_longest
from pathlib import Path
from zipfile import ZipFile
lazy from collections.abc import Generator

import pdfplumber
import requests

from src.data_structures.atticus_project_data import AtticusFullContract, AtticusIndividualClause, label_mappings
from src.dataset_readers.dataset_reader import DatasetReader

ATTICUS_FILES = Path("/Users/dtv/practice/nlp_experiments/data/atticus-contracts/Final Publication")
CLAUSE_FILES = Path(ATTICUS_FILES, "individual_contract_clauses")
FULL_CONTRACTS = Path(ATTICUS_FILES, "full_contracts")
ATTICUS_ZIP = "aok_beta.zip"


class AtticusContractReader(DatasetReader):
    """Reader for the Atticus contract dataset."""

    def __init__(
        self, document_location: Path = FULL_CONTRACTS, document_extension: str = "pdf", atticus_zip: str = ATTICUS_ZIP
    ) -> None:
        """Initialize the AtticusContractReader with the location of the documents to be read."""
        self.atticus_zip = atticus_zip
        super().__init__(document_location, document_extension)

    def convert_document(self, fp: Path) -> AtticusFullContract:
        """Convert the raw data into internal data representations."""
        with pdfplumber.open(fp) as pdf:
            return AtticusFullContract(
                filename=str(fp),
                filename_stem=fp.stem,
                text="\n".join(page.extract_text() for page in pdf.pages),
            )


def read_pdfs() -> Generator[AtticusFullContract]:
    """Read the PDF files in the Atticus contract dataset and yield AtticusFullContract objects."""
    pdf_paths = FULL_CONTRACTS.rglob("*.pdf")
    for fname in pdf_paths:
        with pdfplumber.open(fname) as pdf:
            yield AtticusFullContract(
                filename=str(fname),
                filename_stem=fname.stem,
                text="\n".join(page.extract_text() for page in pdf.pages),
            )


class AtticusIndividualClauseReader(DatasetReader):
    """Reader for the Atticus individual clause dataset."""

    def __init__(
        self,
        document_location: Path = CLAUSE_FILES,
        document_extension: str = "csv",
        atticus_zip: str = ATTICUS_ZIP,
    ) -> None:
        """Initialize the AtticusIndividualClauseReader with the location of the documents to be read."""
        self.atticus_zip = atticus_zip
        super().__init__(document_location, document_extension)

    def convert_document(self, fp: Path) -> Generator[AtticusIndividualClause]:
        """Convert the raw data into internal data representations."""
        csv_reader = csv.reader(fp.open())
        _ = next(csv_reader)
        for row in csv_reader:
            clause_data = {"file_path": str(fp.resolve()), "clause_text": row[0]}

            # Magic that groups list items into pairs
            annotation_pairs = list(zip_longest(*[iter(row[1:])] * 2))

            clause_data.update({label_mappings[label_name]: value for label_name, value in annotation_pairs})
            self.convert_data_types(clause_data)
            yield AtticusIndividualClause(**clause_data)

    def convert_data_types(self, record: dict) -> dict:
        """Convert the data types of the record fields to their appropriate types."""
        actions = (
            (int, {}),
            (
                convert_bool,
                {
                    "better_terms",
                    "non_compete",
                    "exclusivity",
                    "customer_solicitation",
                    "employee_solicitation",
                    "non_disparagement",
                    "convenience_termination",
                    "first_rights",
                    "change_control",
                    "anti_assignment",
                    "profit_sharing",
                    "price_restriction",
                    "minimum_commitment",
                    "volume_restriction",
                    "ip_assignment",
                    "joint_ip",
                    "license_grant",
                    "non_transferable_license",
                    "affiliate_licensor",
                    "affiliate_licensee",
                    "unlimited_usage",
                    "perpetual_license",
                    "code_escrow",
                    "post_termination",
                    "audit_rights",
                    "uncapped_liability",
                    "capped_liability",
                    "liquidated_damages",
                    "warranty_duration",
                    "insurance",
                    "outside_claims",
                    "third_party",
                },
            ),
            (self.partial_strptime, {}),
        )

        for action, fields in actions:
            for key, value in record.items():
                if key in fields:
                    record[key] = action(value)

        return record

    def download_datafile(self) -> None:
        """Download the Atticus dataset zip file from Zenodo."""
        dl_url = "https://zenodo.org/record/4064880/files/aok_beta.zip?download=1"
        file_path = Path(self.document_location, self.atticus_zip)
        Path(self.document_location).mkdir(exist_ok=True, parents=True)

        with requests.get(dl_url, stream=True, timeout=10) as r:
            Path(file_path).write_bytes(r.content)

    def extract_datafile(self) -> None:
        """Extract the Atticus dataset zip file."""
        file_path = Path(self.document_location, self.atticus_zip)
        if not file_path.exists():
            self.download_datafile()
        with ZipFile(file_path, mode="r") as z:
            z.extractall(path=self.document_location)

    def __repr__(self) -> str:
        """Return a string representation of the AtticusIndividualClauseReader."""
        return f"AtticusIndividualClauseReader(document_location={self.document_location=}, document_extension={self.document_extension=})"


def convert_bool(value: str) -> bool:
    """Convert a string value to a boolean."""
    return value.lower() == "yes"


if __name__ == "__main__":
    c = AtticusIndividualClauseReader()
    print(next(c), "\n")
