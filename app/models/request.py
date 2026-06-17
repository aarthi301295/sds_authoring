from pydantic import BaseModel


class ChemicalRequest(BaseModel):
    chemical_name: str