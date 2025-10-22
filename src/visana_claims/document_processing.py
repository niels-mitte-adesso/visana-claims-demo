import base64
import json
import os
import time

import requests


class DocumentService:
    def _get_api_credentials(self):
        endpoint = os.getenv("AZURE_DOC_INTELLIGENCE_ENDPOINT")
        api_key = os.getenv("AZURE_DOC_INTELLIGENCE_KEY")
        if not endpoint or not api_key:
            raise ValueError(
                "AZURE_DOC_INTELLIGENCE_ENDPOINT and AZURE_DOC_INTELLIGENCE_KEY environment variables must be set."
            )
        return endpoint, api_key

    def _encode_pdf_to_base64(self, pdf_path: str) -> str:
        with open(pdf_path, "rb") as file:
            return base64.b64encode(file.read()).decode()

    def _send_analysis_request(
        self, endpoint: str, api_key: str, base64_encoded_pdf: str
    ) -> str:
        data = {"base64Source": base64_encoded_pdf}
        headers = {
            "Content-Type": "application/json",
            "Ocp-Apim-Subscription-Key": api_key,
        }
        url = (
            f"{endpoint}/documentintelligence/documentModels/prebuilt-layout:analyze"
            "?api-version=2024-11-30&outputContentFormat=markdown"
        )
        response = requests.post(url, headers=headers, data=json.dumps(data))
        response.raise_for_status()
        operation_location = response.headers.get("Operation-Location")
        if not operation_location:
            raise Exception("No Operation-Location header in response")
        return operation_location

    def _poll_for_analysis_result(self, api_key: str, operation_location: str) -> str:
        while True:
            result_response = requests.get(
                operation_location, headers={"Ocp-Apim-Subscription-Key": api_key}
            )
            result_response.raise_for_status()
            result = result_response.json()

            status = result.get("status")
            if status == "succeeded":
                return result.get("analyzeResult", {}).get("content", "")
            elif status == "failed":
                raise Exception(f"Analysis failed: {result}")
            time.sleep(2)

    def convert_pdf_to_markdown(self, pdf_path: str) -> str:
        endpoint, api_key = self._get_api_credentials()
        base64_encoded_pdf = self._encode_pdf_to_base64(pdf_path)
        operation_location = self._send_analysis_request(
            endpoint, api_key, base64_encoded_pdf
        )
        markdown_content = self._poll_for_analysis_result(api_key, operation_location)
        return markdown_content
