"""Data structures for the Atticus project."""

from typing import NamedTuple


class AtticusFullContract(NamedTuple):
    """Data structure for a full contract in the Atticus dataset."""

    filename: str
    filename_stem: str
    text: str


class AtticusIndividualClause(NamedTuple):
    """Data structure for an individual clause in the Atticus dataset."""

    file_path: str | None = None
    clause_text: str | None = None
    document_name: str | None = None
    parties: str | None = None
    agreement_date: str | None = None
    effective_date: str | None = None
    expiration_date: str | None = None
    renewal_term: str | None = None
    termination_term: str | None = None
    governing_law: str | None = None
    better_terms: bool = False
    non_compete: bool = False
    exclusivity: bool = False
    customer_solicitation: bool = False
    employee_solicitation: bool = False
    non_disparagement: bool = False
    convenience_termination: bool = False
    first_rights: bool = False
    change_control: bool = False
    anti_assignment: bool = False
    profit_sharing: bool = False
    price_restriction: bool = False
    minimum_commitment: bool = False
    volume_restriction: bool = False
    ip_assignment: bool = False
    joint_ip: bool = False
    license_grant: bool = False
    non_transferable_license: bool = False
    affiliate_licensor: bool = False
    affiliate_licensee: bool = False
    unlimited_usage: bool = False
    perpetual_license: bool = False
    code_escrow: bool = False
    post_termination: bool = False
    audit_rights: bool = False
    uncapped_liability: bool = False
    capped_liability: bool = False
    liquidated_damages: bool = False
    warranty_duration: str = ""
    insurance: bool = False
    outside_claims: bool = False
    third_party: bool = False
    id: int | None = None

    def __eq__(self, other: object, /) -> bool:
        """Check equality between two AtticusIndividualClause instances, ignoring the 'id' field."""
        ignore_fields = {"id"}
        return isinstance(other, AtticusIndividualClause) and all(
            (value == other.__dict__[key]) for key, value in self.__dict__.items() if key not in ignore_fields
        )

    def __ne__(self, other: object, /) -> bool:
        """Check inequality between two AtticusIndividualClause instances."""
        return not self.__eq__(other)

    def __hash__(self) -> int:
        """Generate a hash for the AtticusIndividualClause instance, ignoring the 'id' field."""
        ignore_fields = {"id"}
        return hash(tuple((key, value) for key, value in self.__dict__.items() if key not in ignore_fields))


label_mappings = {
    "Document Name": "document_name",
    "Parties": "parties",
    "Agreement Date": "agreement_date",
    "Effective Date": "effective_date",
    "Expiration Date": "expiration_date",
    "Renewal Term": "renewal_term",
    "Notice Period To Terminate Renewal": "termination_term",
    "Governing Law": "governing_law",
    "Most Favored Nation": "better_terms",
    "Non-Compete": "non_compete",
    "Exclusivity": "exclusivity",
    "No-Solicit of Customers": "customer_solicitation",
    "No-Solicit of Employees": "employee_solicitation",
    "Non-Disparagement": "non_disparagement",
    "Termination For Convenience": "convenience_termination",
    "ROFR/ROFO/ROFN": "first_rights",
    "Change of Control": "change_control",
    "Anti-assignment": "anti_assignment",
    "Revenue/Profit Sharing": "profit_sharing",
    "Price Restrictions": "price_restriction",
    "Minimum Commitment": "minimum_commitment",
    "Volume Restriction": "volume_restriction",
    "IP Ownership Assignment": "ip_assignment",
    "Joint IP Ownership": "joint_ip",
    "License Grant": "license_grant",
    "Non-Transferable License": "non_transferable_license",
    "Affiliate License-Licensor": "affiliate_licensor",
    "Affiliate License-Licensee": "affiliate_licensee",
    "Unlimited/All-You-Can-Eat-License": "unlimited_usage",
    "Irrevocable or Perpetual License": "perpetual_license",
    "Source Code Escrow": "code_escrow",
    "Post-termination Services": "post_termination",
    "Audit Rights": "audit_rights",
    "Uncapped Liability": "uncapped_liability",
    "Cap on Liability": "capped_liability",
    "Liquidated Damages": "liquidated_damages",
    "Warranty Duration": "warranty_duration",
    "Insurance": "insurance",
    "Covenant Not To Sue": "outside_claims",
    "Third Party Beneficiary": "third_party",
}


class AtticusMasterClause(NamedTuple):
    """Data structure for a master clause in the Atticus dataset."""
