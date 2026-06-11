from pydantic import BaseModel, Field, EmailStr, constr, ConfigDict, field_validator
from typing import List
from enum import Enum
from datetime import date

class Gender(str,Enum):
    male = "Male"
    female = "Female"

class Address(BaseModel):
    street : str = Field(min_length=3, examples=["Stree 2 , gole"])
    city : str = Field(min_length=3, examples=["Skardu"])
    province: str = Field(min_length=3, examples=["Gilgit Baltistan"])

class Insurance(BaseModel):
    company : str = Field(min_length=3, examples=["Health Care"])
    policy_number : str = Field(min_length=3, examples=["1234"])

class BloodGroup(str,Enum):
    a_pos = "A+"
    a_neg = "A-"
    b_pos = "B+"
    b_neg = "B-"
    ab_pos = "AB+"
    ab_neg = "AB-"
    o_pos = "O+"
    o_neg = "O-"

class Patient(BaseModel):
    name : str = Field (min_length=3,max_length=30,examples=["Ghalib"])
    email : EmailStr
    phone : str = Field(min_length=10, max_length=15, examples=["+92 3494647433"])
    age : int = Field(gt=0,ls=110)
    gender : Gender
    disease : List[constr(min_length=1)] = Field (
        min_length=1
    )
    is_admitted : bool
    date : str
    address: Address
    insurance : Insurance
    blood_group: BloodGroup

    model_config= ConfigDict(extra="ignore")

    
    @field_validator('email')
    @classmethod
    def validate_email(cls, value):
        if not value.endswith("@gamil.com"):
            raise ValueError ("Email only must be in @gmail.com formate")
        return value