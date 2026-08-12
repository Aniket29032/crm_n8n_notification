from odoo import api, fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    crm_n8n_enabled = fields.Boolean(
        string="Enable CRM n8n Notification",
        config_parameter="crm_n8n_notification.enabled",
    )

    crm_n8n_webhook_url = fields.Char(
        string="Webhook URL",
        config_parameter="crm_n8n_notification.webhook_url",
    )

    crm_n8n_recipient_email = fields.Char(
        string="Recipient Email",
        config_parameter="crm_n8n_notification.recipient_email",
    )

    crm_n8n_email_subject = fields.Char(
        string="Email Subject",
        config_parameter="crm_n8n_notification.email_subject",
    )

    crm_n8n_email_body = fields.Text(
        string="Email Body",
    )

    @api.model
    def get_values(self):
        res = super().get_values()

        params = self.env["ir.config_parameter"].sudo()

        res.update(
            crm_n8n_email_body=params.get_param(
                "crm_n8n_notification.email_body",
                default="",
            )
        )

        return res

    def set_values(self):
        super().set_values()

        self.env["ir.config_parameter"].sudo().set_param(
            "crm_n8n_notification.email_body",
            self.crm_n8n_email_body or "",
        )