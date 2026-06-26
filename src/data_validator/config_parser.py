import json
import yaml


def load_config(config_path):
    """
    Load YAML or JSON configuration file.
    """

    if config_path.endswith(".yaml") or config_path.endswith(".yml"):
        with open(config_path, "r") as file:
            return yaml.safe_load(file)

    elif config_path.endswith(".json"):
        with open(config_path, "r") as file:
            return json.load(file)

    else:
        raise ValueError(
            "Configuration file must be YAML or JSON."
        )
