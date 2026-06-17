from typing import Optional, List, Dict, Any

from pydantic import BaseModel


class ChemicalResponse(BaseModel):
    chemical_name: str
    formula: Optional[str] = None
    weight: Optional[float] = None
    cas_number: Optional[str] = None
    synonyms: Optional[List[str]] = None
    raw: Optional[Dict[str, Any]] = None