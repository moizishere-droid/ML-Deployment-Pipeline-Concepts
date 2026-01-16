"""
#                       TYPE VALIDATION

# IMPORT
from pydantic import BaseModel
from typing import List , Dict , Optional

# SCHEMA 
class Patient(BaseModel):
    name : str 
    age : int
    weight : float
    is_married : bool = False # default value
    allergies : Optional[List[str]] = None # if you set to Optinal you also need to assign some default values to it
    contact : Dict[str,str]

# FUNCTIONS
def insert_patient_data(patient:Patient):
    print(patient.name)
    print(patient.age)
    print("Data Insert Successfully")

def update_patient_data(patient:Patient):
    print(patient.name)
    print(patient.age)
    print("Data Update Successfully")

# RAW DATA
patient_info = {"name":"moiz","age":20,"weight":30.3,"is_married":True,"allergies":["one","two","three"],"contact":{"Phone-no":"03198138264"}}
#patient_info = {"name":"moiz","age":"eleven"} --> error

# OBJECT
patient1 = Patient(**patient_info)

# CALLING
insert_patient_data(patient1)
update_patient_data(patient1)
"""

"""
#                             DATA VALIDATION

# IMPORT
from pydantic import BaseModel , EmailStr , AnyUrl , Field 
from typing import List , Dict , Optional , Annotated

# SCHEMA 
class Patient(BaseModel):

    name : Annotated[str , Field(max_length=30 ,title="name of patient",description="the name must be of 30 len max",examples="Abdul Moiz")]
    
    email : EmailStr
    linkdin_url : AnyUrl
    
    age : int = Field(gt=0 , lt=60)
    weight : Annotated[float , Field(gt=0 , strict=True)]
    is_married : Annotated[bool , Field(default=False)] # default value
    allergies : Annotated[Optional[List[str]] , Field(default=None ,max_length=5)] # if you set to Optinal you also need to assign some default values to it
    
    contact : Dict[str,str]

# FUNCTIONS
def insert_patient_data(patient:Patient):
    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.linkdin_url)
    print("Data Insert Successfully")

def update_patient_data(patient:Patient):
    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.linkdin_url)
    print("Data Update Successfully")

# RAW DATA
patient_info = {"name":"moiz" ,"email":"abd@gmail.com" ,"linkdin_url":"http://linkdin.com/1322","age":20,"weight":30.3,"is_married":True,"allergies":["one","two","three"],"contact":{"Phone-no":"03198138264"}}
#patient_info = {"name":"moiz","age":"eleven"} --> error

# OBJECT
patient1 = Patient(**patient_info)

# CALLING
insert_patient_data(patient1)
update_patient_data(patient1)
"""

"""
#                                FIELD VALIDATOR --> Personal business validation
  
# IMPORT
from pydantic import BaseModel , EmailStr , AnyUrl , Field , field_validator
from typing import List , Dict , Optional , Annotated

# SCHEMA 
class Patient(BaseModel):

    name : str 
    email : EmailStr
    age : int
    weight : float
    is_married : bool
    allergies : List[str]
    contact : Dict[str,str]

    @field_validator("email")
    @classmethod
    def email_validator(cls,value):
        valid_domain = ["hdfc.com","icici.com"]
        domian_name = value.split("@")[-1]
        if domian_name not in valid_domain:
            raise ValueError("not a valid domain")
        return value
    
    @field_validator("name")
    @classmethod
    def Capital_name(cls,value):
        return value.upper()


# FUNCTIONS
def insert_patient_data(patient:Patient):
    print(patient.name)
    print(patient.email)
    print("Data Insert Successfully")

def update_patient_data(patient:Patient):
    print(patient.name)
    print(patient.email)
    print("Data Update Successfully")

# RAW DATA
patient_info = {"name":"moiz" ,"email":"abd@icici.com" ,"age":20,"weight":30.3,"is_married":True,"allergies":["one","two","three"],"contact":{"Phone-no":"03198138264"}}

# OBJECT
patient1 = Patient(**patient_info)

# CALLING
insert_patient_data(patient1)
update_patient_data(patient1)
"""

"""
#                             MODEL VALIDATOR --> validation on more than one field ata a time

# IMPORT
from pydantic import BaseModel , EmailStr , AnyUrl , Field , model_validator
from typing import List , Dict , Optional , Annotated

# SCHEMA 
class Patient(BaseModel):

    name : str 
    email : EmailStr
    age : int
    weight : float
    is_married : bool
    allergies : List[str]
    contact : Dict[str,str]

    @model_validator(mode="after")
    def validate_emg_contact(cls,model):
        if model.age > 60 and "emergency" not in model.contact:
            raise ValueError("No emg contact no")
        return model


# FUNCTIONS
def insert_patient_data(patient:Patient):
    print(patient.name)
    print(patient.email)
    print("Data Insert Successfully")

def update_patient_data(patient:Patient):
    print(patient.name)
    print(patient.email)
    print("Data Update Successfully")

# RAW DATA
patient_info = {"name":"moiz" ,"email":"abd@icici.com" ,"age":90,"weight":30.3,"is_married":True,"allergies":["one","two","three"],"contact":{"Phone-no":"03198138264","emergency":"03232381841"}}

# OBJECT
patient1 = Patient(**patient_info)

# CALLING
insert_patient_data(patient1)
update_patient_data(patient1)
"""

"""
#                          COMPUTED FIELDS --> Derived field values from other fields

# IMPORT
from pydantic import BaseModel , EmailStr , AnyUrl , Field , computed_field
from typing import List , Dict , Optional , Annotated

# SCHEMA 
class Patient(BaseModel):

    name : str 
    email : EmailStr
    age : int
    weight : float
    height : float
    is_married : bool
    allergies : List[str]
    contact : Dict[str,str]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight /(self.height**2),2)
        return bmi


# FUNCTIONS
def insert_patient_data(patient:Patient):
    print(patient.name)
    print(patient.email)
    print(patient.calculate_bmi)
    print("Data Insert Successfully")

def update_patient_data(patient:Patient):
    print(patient.name)
    print(patient.email)
    print(patient.bmi)
    print("Data Update Successfully")

# RAW DATA
patient_info = {"name":"moiz" ,"email":"abd@icici.com" ,"age":90,"weight":75.2 , "height":1.72,"is_married":True,"allergies":["one","two","three"],"contact":{"Phone-no":"03198138264"}}

# OBJECT
patient1 = Patient(**patient_info)

# CALLING
insert_patient_data(patient1)
update_patient_data(patient1)
"""


"""
#                               NESTED MODELS
from pydantic import BaseModel

class Address(BaseModel):
    city : str
    state : str
    pin : str

class Patient(BaseModel):
    name : str
    gender : str
    age : int
    address : Address

address_dict = {"city":"karachi","state":"PIB","pin":"23456"}
address1 = Address(**address_dict)

patient_dict = {"name":"moiz","gender":"male","age":20,"address":address1}
patient1 = Patient(**patient_dict)

print(patient1)
print(patient1.address.city)
"""


#                               SERIALIZATION  --> you can export pydantic objct
from pydantic import BaseModel

class Address(BaseModel):
    city : str
    state : str
    pin : str

class Patient(BaseModel):
    name : str
    gender : str
    age : int
    address : Address

address_dict = {"city":"karachi","state":"PIB","pin":"23456"}
address1 = Address(**address_dict)

patient_dict = {"name":"moiz","gender":"male","age":20,"address":address1}
patient1 = Patient(**patient_dict)

temp1 = patient1.model_dump()
temp2 = patient1.model_dump_json()
print(temp2)
print(type(temp2))


temp3 = patient1.model_dump(exclude=["name","gender"])
temp4 = patient1.model_dump(include=["age"])
print(temp3)
print(temp4)

temp5 = patient1.model_dump(exclude=["name" ,{"address":["state"]}])
print(temp5)

# 1) include 2) exclude 3) exclude_unset