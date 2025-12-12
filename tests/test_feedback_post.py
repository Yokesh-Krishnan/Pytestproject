import pytest
import allure
import logging
from config.config import Config

logger = logging.getLogger(__name__)


@allure.feature("Feedback API")
@allure.story("POST /feedback - Verify Data Integrity and Mapping")
class TestFeedbackAPI:

    def test_create_feedback_and_validate_mappings(self, api_client, load_feedback_payload):
        # 1. Prepare Data
        payload = load_feedback_payload

        # 2. Action
        logger.info(f"Step 1: Sending POST request to {Config.ENDPOINT}")
        response = api_client.post_request(Config.ENDPOINT, payload)

        res_json = response.json()

        # 3. Validation Logic

        # --- Requirement A: Validate Module Reference & Name ---
        logger.info("Step 2: Validating Module Reference and Name Mapping")

        assert res_json["moduleReference"] == payload["moduleReference"], \
            f"Mismatch! Sent {payload['moduleReference']}, got {res_json['moduleReference']}"

        assert res_json["moduleName"] == Config.EXPECTED_MODULE_NAME, \
            f"Expected moduleName '{Config.EXPECTED_MODULE_NAME}', but got '{res_json.get('moduleName')}'"

        # --- Requirement B: Validate Health Site Reference & Code ---
        logger.info("Step 3: Validating Health Site Reference and Code Mapping")

        assert res_json["healthSiteReference"] == payload["healthSiteReference"]
        assert res_json["healthSiteCode"] == Config.EXPECTED_SITE_CODE, \
            f"Expected healthSiteCode '{Config.EXPECTED_SITE_CODE}', got '{res_json.get('healthSiteCode')}'"

        # --- Requirement C: Validate Health System Reference & Code ---
        logger.info("Step 4: Validating Health System Reference and Code Mapping")

        assert res_json["healthSystemReference"] == payload["healthSystemReference"]
        assert res_json["healthSystemCode"] == Config.EXPECTED_SYS_CODE, \
            f"Expected healthSystemCode '{Config.EXPECTED_SYS_CODE}', got '{res_json.get('healthSystemCode')}'"

        # --- Requirement D: Validate Study Identifiers ---
        logger.info("Step 5: Validating Nested Study Identifiers")

        sent_study = payload["studyIdentifiers"][0]
        received_study = res_json["studyIdentifiers"][0]

        assert received_study["studyReference"] == sent_study["studyReference"]
        assert received_study["studyInstanceUid"] == sent_study["studyInstanceUid"]

        sent_series = sent_study["seriesIdentifiers"][0]
        received_series = received_study["seriesIdentifiers"][0]
        assert received_series["seriesInstanceUid"] == sent_series["seriesInstanceUid"]

        # --- Requirement E: Verify Generated Fields ---
        logger.info("Step 6: Verifying Server-Generated Fields")

        assert "submitDt" in res_json
        assert "reference" in res_json