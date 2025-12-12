import os
from testdata import sandpit3_constants, qa_constants

class Config:
    """
    Main Configuration Class.
    Shared settings live here. Env-specific variables are injected below.
    """
    ENDPOINT = "/feedback"
    TIMEOUT = 10

# --- Environment Selection Logic ---

env_name = os.getenv("TEST_ENV", "SANDPIT3").upper()

if env_name == "SANDPIT3":
    Config.BASE_URL = "http://rapid-priors-public-rest-api.sandpit3.rapid-sys.com"
    data_source = sandpit3_constants

elif env_name == "QA":
    Config.BASE_URL = "http://rapid-priors-public-rest-api.qa.rapid-sys.com"
    data_source = qa_constants

else:
    raise ValueError(f"CRITICAL: Unknown TEST_ENV '{env_name}'. Supported: SANDPIT3, QA")

# --- Dynamic Injection ---
Config.EXPECTED_MODULE_NAME = data_source.EXPECTED_MODULE_NAME
Config.EXPECTED_SITE_CODE = data_source.EXPECTED_SITE_CODE
Config.EXPECTED_SYS_CODE = data_source.EXPECTED_SYS_CODE

print(f"--> Configuration loaded for: {env_name}")