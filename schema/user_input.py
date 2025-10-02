from pydantic import BaseModel, Field, computed_field,field_validator
from typing import Literal, Annotated
from config.city_tier import tier_1_cities,tier_2_cities





# Define the Pydantic model for input validation and computed fields
class UserInput(BaseModel):
    age: Annotated[int, Field(..., gt=0, lt=120, description='Age of user')]
    weight: Annotated[float, Field(..., gt=0, description='Weight of user in kg')]
    height: Annotated[float, Field(..., gt=0, lt=2.5, description='Height of user in meters')]
    income_lpa: Annotated[float, Field(..., gt=0, description='Annual salary of user in Lakhs per Annum')]
    smoker: Annotated[bool, Field(..., description='Is user a smoker')]
    city: Annotated[str, Field(..., description='City that the user belongs to')]
    occupation: Annotated[
        Literal['retired', 'freelancer', 'student', 'government_job',
                'business_owner', 'unemployed', 'private_job'],
        Field(..., description='Occupation of user')
    ]


    #If by chance the user has sent the city name all in lowercase
    #then using this it would automatically understand
    @field_validator('city')
    @classmethod
    def normalize_city(cls,v:str)->str:
        #strip :removing whitespace
        #title: return str with a title case formatting
        v=v.strip().title() 
        return v
    




    # Compute BMI from weight and height
    @computed_field
    @property
    def bmi(self) -> float:
        return self.weight / (self.height ** 2)

    # Determine lifestyle risk category based on smoking and BMI
    @computed_field
    @property
    def lifestyle_risk(self) -> str:
        if self.smoker and self.bmi > 30:
            return 'high'
        elif self.smoker or self.bmi > 27:
            return 'medium'
        else:
            return 'low'

    # Categorize age into age groups
    @computed_field
    @property
    def age_group(self) -> str:
        if self.age < 25:
            return 'young'
        elif self.age < 45:
            return 'adult'
        elif self.age < 65:
            return 'middle_aged'
        else:
            return 'senior'

    # Determine city tier based on city name
    @computed_field
    @property
    def city_tier(self) -> str:
        if self.city in tier_1_cities:
            return 'tier_1'
        elif self.city in tier_2_cities:
            return 'tier_2'
        else:
            return 'tier_3'