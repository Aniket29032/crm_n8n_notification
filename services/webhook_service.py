import logging
import requests

_logger = logging.getLogger(__name__)


class WebhookService:

    @staticmethod
    def send(webhook_url, payload):

        try:
            response = requests.post(
                webhook_url,
                json=payload,
                timeout=10,
            )

            if response.status_code in (200, 201, 202):
                _logger.info(
                    "n8n webhook success: %s",
                    response.status_code,
                )
                return True

            else:
                _logger.warning(
                    "n8n webhook failed: %s - %s",
                    response.status_code,
                    response.text,
                )
                return False

        except requests.exceptions.RequestException as e:
            _logger.error(
                "n8n webhook connection error: %s",
                str(e),
            )

            return False