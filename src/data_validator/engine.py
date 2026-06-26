from .config_parser import load_config
from .connectors.csv_connector import CSVConnector
from .registry import EXPECTATION_REGISTRY
from .report import ReportGenerator


class ValidationEngine:

    def __init__(self, config_path, data_path):
        self.config_path = config_path
        self.data_path = data_path

    def run(self, output_path=None):

        config = load_config(self.config_path)

        connector = CSVConnector(self.data_path)

        df = connector.get_dataframe()

        results = []

        for expectation in config["expectations"]:

            expectation_type = expectation["expectation_type"]

            kwargs = expectation["kwargs"]

            try:

                expectation_class = EXPECTATION_REGISTRY[expectation_type]

                validator = expectation_class(**kwargs)

                result = validator.validate(df)

            except Exception as e:

                result = {
                    "success": False,
                    "expectation_type": expectation_type,
                    "kwargs": kwargs,
                    "observed_value": str(e)
                }

            results.append(result)

        report = {
            "dataset_name": config.get(
                "dataset_name",
                "Unknown Dataset"
            ),
            "overall_success": all(
                result["success"] for result in results
            ),
            "results": results
        }

        if output_path:
            ReportGenerator.generate(
                report,
                output_path
            )

        return report
