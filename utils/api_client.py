import requests
import allure
import json
import logging

logger = logging.getLogger(__name__)


class APIClient:
    def __init__(self, base_url):
        self.base_url = base_url

    def post_request(self, endpoint, payload):
        url = f"{self.base_url}{endpoint}"
        headers = {"Content-Type": "application/json"}

        logger.info(f"Initiating POST request to: {url}")

        # Attach request details to Allure
        allure.attach(url, name="Request URL", attachment_type=allure.attachment_type.TEXT)
        allure.attach(json.dumps(payload, indent=4), name="Request Body", attachment_type=allure.attachment_type.JSON)

        try:
            response = requests.post(url, json=payload, headers=headers)

            logger.info(f"Response Received. Status: {response.status_code}")

            # Attach response details to Allure
            allure.attach(str(response.status_code), name="Response Status Code",
                          attachment_type=allure.attachment_type.TEXT)
            try:
                allure.attach(json.dumps(response.json(), indent=4), name="Response Body",
                              attachment_type=allure.attachment_type.JSON)
            except:
                allure.attach(response.text, name="Response Text", attachment_type=allure.attachment_type.TEXT)

            return response

        except Exception as e:
            logger.error(f"Request Failed: {e}")
            raise e