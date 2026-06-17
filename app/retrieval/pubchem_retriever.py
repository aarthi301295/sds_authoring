import requests

from models.response import ChemicalResponse
from utils.logger import get_logger

logger = get_logger(__name__)


class PubChemRetriever:

    BASE_URL = "https://pubchem.ncbi.nlm.nih.gov/rest"

    def fetch(self, chemical_name: str) -> ChemicalResponse:

        chemical = ChemicalResponse(
            chemical_name=chemical_name
        )

        cid = self._get_cid(chemical_name)

        if not cid:
            return chemical

        self._load_properties(cid, chemical)

        self._load_synonyms(cid, chemical)

        self._load_pug_view(cid, chemical)

        return chemical

    def _get_cid(self, chemical_name: str):

        try:

            url = (
                f"{self.BASE_URL}/pug/compound/name/"
                f"{chemical_name}/cids/JSON"
            )

            response = requests.get(url, timeout=30)

            response.raise_for_status()

            return (
                response.json()
                .get("IdentifierList", {})
                .get("CID", [None])[0]
            )

        except Exception as ex:

            logger.exception(
                "Failed fetching CID for %s",
                chemical_name
            )

            return None

    def _load_properties(
        self,
        cid: int,
        chemical: ChemicalResponse
    ):

        try:

            url = (
                f"{self.BASE_URL}/pug/compound/cid/{cid}"
                "/property/MolecularFormula,"
                "MolecularWeight/JSON"
            )

            response = requests.get(url, timeout=30)

            response.raise_for_status()

            properties = (
                response.json()
                .get("PropertyTable", {})
                .get("Properties", [{}])[0]
            )

            chemical.formula = properties.get(
                "MolecularFormula"
            )

            chemical.weight = properties.get(
                "MolecularWeight"
            )

        except Exception:

            logger.exception(
                "Property retrieval failed for CID %s",
                cid
            )

    def _load_synonyms(
        self,
        cid: int,
        chemical: ChemicalResponse
    ):

        try:

            url = (
                f"{self.BASE_URL}/pug/compound/"
                f"cid/{cid}/synonyms/JSON"
            )

            response = requests.get(url, timeout=30)

            response.raise_for_status()

            synonyms = (
                response.json()
                .get("InformationList", {})
                .get("Information", [{}])[0]
                .get("Synonym", [])
            )

            chemical.synonyms = synonyms[:5]

            chemical.cas_number = (
                self._extract_cas_number(synonyms)
            )

        except Exception:

            logger.exception(
                "Synonym retrieval failed for CID %s",
                cid
            )

    def _load_pug_view(
        self,
        cid: int,
        chemical: ChemicalResponse
    ):

        try:

            url = (
                f"{self.BASE_URL}/pug_view/data/"
                f"compound/{cid}/JSON"
            )

            response = requests.get(url, timeout=30)

            response.raise_for_status()

            chemical.raw = response.json()

        except Exception:

            logger.exception(
                "PUG VIEW retrieval failed for CID %s",
                cid
            )

    @staticmethod
    def _extract_cas_number(synonyms):

        for synonym in synonyms:

            if "-" not in synonym:
                continue

            parts = synonym.split("-")

            if (
                len(parts) == 3
                and all(part.isdigit() for part in parts)
            ):
                return synonym

        return None