{
    "name": "CRM n8n Notification",
    "version": "19.0.1.0.0",
    "summary": "Send CRM Lead notifications to n8n using Webhooks",
    "description": """
CRM n8n Notification

This module sends CRM Lead information to n8n whenever
a new lead is created.
""",
    "author": "Aniket Bhadauria",
    "website": "",
    "category": "CRM",
    "license": "LGPL-3",
    "depends": [
        "base",
        "crm",
    ],
    "data": [
        "views/res_config_settings_views.xml",
    ],
    "installable": True,
    "application": True,
}