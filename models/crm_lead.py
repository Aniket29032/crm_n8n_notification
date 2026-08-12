from odoo import api, models
from ..services.webhook_service import WebhookService


class CrmLead(models.Model):
    _inherit = "crm.lead"

    @api.model_create_multi
    def create(self, vals_list):

        leads = super().create(vals_list)

        params = self.env["ir.config_parameter"].sudo()

        enabled = params.get_param(
            "crm_n8n_notification.enabled"
        )

        webhook = params.get_param(
            "crm_n8n_notification.webhook_url"
        )

        if enabled and webhook:

            for lead in leads:

                

                payload = {
                    "lead_id": lead.id,
                    "lead_name": lead.name,
                    "customer": lead.partner_name or "",
                    "email": lead.email_from or "",
                    "phone": lead.phone or "",
                    "salesperson": lead.user_id.name if lead.user_id else "",
                    "expected_revenue": lead.expected_revenue,

                    # Email Configuration
                    "recipient_email": params.get_param(
                        "crm_n8n_notification.recipient_email"
                        ) or "",

                    "email_subject": params.get_param(
                    "crm_n8n_notification.email_subject"
                    ) or "",

                    "email_body": params.get_param(
                        "crm_n8n_notification.email_body"
                    ) or "",
                }

                WebhookService.send(
                    webhook,
                    payload,
                )

        return leads