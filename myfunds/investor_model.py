from decimal import Decimal
from pydantic import BaseModel, Field, HttpUrl, ConfigDict, model_validator
from typing import Optional, List

class InvestorMember(BaseModel):
    full_name: Optional[str] = None
    about: Optional[str] = None
    profile_url: Optional[str] = None
    email: Optional[str] = None
    phone_number: Optional[str] = None
    linkedin_url: Optional[str] = None

class ContactDetails(BaseModel):
    linkedin_url: Optional[str] = None
    website_url: Optional[str] = None
    emails: Optional[List[str]] = None
    phone_numbers: Optional[List[str]] = None
    office_addresses: Optional[List[str]] = None
    twitter_url: Optional[str] = None
    crunchbase_url: Optional[str] = None

class DealSizeRange(BaseModel):
    model_config = ConfigDict(extra="ignore")
    min_amount: Optional[Decimal] = Field(default=None,ge=0,description="Minimum investment amount")
    max_amount: Optional[Decimal] = Field(default=None,ge=0,description="Maximum investment amount")
    currency: Optional[str] = Field(default=None,description="ISO 4217 currency code, e.g. USD, NGN, EUR")

class InvestmentAmount(BaseModel):
    amount: Optional[Decimal] = Field(default=None, ge=0)
    currency: Optional[str] = None

class PortfolioCompany(BaseModel):
    name: Optional[str] = None
    sector: Optional[str] = None
    description: Optional[str] = None
    website_url: Optional[str] = None
    investment_stage: Optional[str] = None
    deal_size: Optional[InvestmentAmount] = None
    ownership_stake: Optional[str] = None
    investment_date: Optional[str] = None
    geography: Optional[str] = None

class RelevantPartner(BaseModel):
    full_name: Optional[str] = None
    investor_status: Optional[str] = None
    contact_details: Optional[ContactDetails] = None

class InvestmentOrganization(BaseModel):
    model_config = ConfigDict(extra="ignore")

    full_name: Optional[str] = None
    investors: Optional[List[InvestorMember]] = None

    investor_type: Optional[str] = None
    description: Optional[str] = None
    year_founded: Optional[int] = None
    investor_status: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None

    contact_details: Optional[ContactDetails] = None
    preferred_contact_channel: Optional[str] = None

    preferred_sectors: Optional[List[str]] = None
    preferred_geography: Optional[List[str]] = None
    investment_stage: Optional[List[str]] = None

    number_of_investments: Optional[int] = None
    deal_size_range: Optional[DealSizeRange] = None
    typical_ownership_stake_sought: Optional[str] = None
    investment_instrument: Optional[List[str]] = None
    investment_thesis: Optional[str] = None

    portfolio_companies: Optional[List[PortfolioCompany]] = None
    relevant_partners: Optional[List[RelevantPartner]] = None


class IndividualInvestor(BaseModel):
    model_config = ConfigDict(extra="ignore")

    # Personal identity
    full_name: Optional[str] = None
    about: Optional[str] = None
    profile_url: Optional[str] = None
    linkedin_url: Optional[str] = None
    email: Optional[str] = None
    phone_number: Optional[str] = None

    # Investor information
    investor_type: Optional[str] = None
    investor_status: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None

    contact_details: Optional[ContactDetails] = None
    preferred_contact_channel: Optional[str] = None

    # Investment preferences
    preferred_sectors: Optional[List[str]] = None
    preferred_geography: Optional[List[str]] = None
    investment_stage: Optional[List[str]] = None

    number_of_investments: Optional[int] = None
    deal_size_range: Optional[DealSizeRange] = None
    typical_ownership_stake_sought: Optional[str] = None
    investment_instrument: Optional[List[str]] = None
    investment_thesis: Optional[str] = None

    # Related information
    portfolio_companies: Optional[List[PortfolioCompany]] = None
    relevant_partners: Optional[List[RelevantPartner]] = None
