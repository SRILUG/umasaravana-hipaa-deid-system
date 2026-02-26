from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine
from presidio_anonymizer.entities import OperatorConfig
from faker import Faker

fake = Faker()

analyzer = AnalyzerEngine()
anonymizer = AnonymizerEngine()


def deidentify_text(text):

    results = analyzer.analyze(
        text=text,
        language="en"
    )

    operators = {} x

    for r in results:

        if r.entity_type == "PERSON":
            new_value = fake.name()

        elif r.entity_type == "PHONE_NUMBER":
            new_value = fake.phone_number()

        elif r.entity_type == "DATE_TIME":
            new_value = fake.date()

        else:
            new_value = f"[{r.entity_type}]"

        operators[r.entity_type] = OperatorConfig(
            "replace",
            {"new_value": new_value}
        )

    anonymized = anonymizer.anonymize(
        text=text,
        analyzer_results=results,
        operators=operators
    )

    return anonymized.text, results