# factories/builder_factory.py

from app.builders.section1 import Section1Builder
from app.builders.section2 import Section2Builder


class BuilderFactory:

    @staticmethod
    def get_builder(section_number: int):

        builders = {
            1: Section1Builder,
            2: Section2Builder,
            3: Section3Builder,
            9: Section9Builder,
            16: Section16Builder
        }

        return builders[section_number]()