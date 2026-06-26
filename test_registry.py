from src.data_validator.registry import EXPECTATION_REGISTRY
from src.data_validator.config_parser import load_config

config = load_config("examples/config.yaml")

for exp in config["expectations"]:

    exp_type = exp["expectation_type"]

    kwargs = exp["kwargs"]

    cls = EXPECTATION_REGISTRY[exp_type]

    obj = cls(**kwargs)

    print(obj)
