import json
from datetime import datetime


class ReportGenerator:

    @staticmethod
    def generate(report_data, output_path):
        """
        Generate JSON validation report.
        """

        report = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "dataset_name": report_data["dataset_name"],
            "overall_success": report_data["overall_success"],
            "results": report_data["results"]
        }

        with open(output_path, "w") as file:
            json.dump(report, file, indent=4)

        return report
