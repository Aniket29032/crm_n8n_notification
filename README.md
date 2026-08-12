# CRM n8n Notification - Odoo 19

CRM n8n Notification is an Odoo 19 integration module that connects Odoo CRM with n8n using a webhook.

Whenever a new CRM lead is created, the module automatically sends the lead information to an n8n workflow. The n8n workflow processes the information and sends an email notification to the configured recipient.

## Features

- Odoo 19 CRM integration
- Automatic notification when a new CRM lead is created
- n8n webhook integration
- Configurable webhook URL
- Enable or disable notifications from Odoo Settings
- Configurable recipient email
- Configurable email subject
- Configurable email body
- Dynamic email placeholders
- Automatic lead data processing
- Automated email notification through n8n

## Lead Information

The following CRM lead information is sent to n8n:

- Lead Name
- Customer
- Email
- Phone
- Salesperson
- Expected Revenue

## Workflow

Odoo CRM
    |
    v
New Lead Created
    |
    v
CRM n8n Notification Module
    |
    v
n8n Webhook
    |
    v
JavaScript Processing
    |
    v
Send Email
    |
    v
Recipient

## Configuration

After installing the module:

1. Go to Odoo Settings.
2. Open the CRM n8n Notification settings.
3. Enable CRM n8n Notification.
4. Enter the n8n Webhook URL.
5. Enter the Recipient Email.
6. Enter the Email Subject.
7. Enter the Email Body.
8. Save the configuration.

## Email Placeholders

The email subject and body support dynamic placeholders.

Available placeholders:

{{lead_name}}
{{customer}}
{{email}}
{{phone}}
{{salesperson}}
{{expected_revenue}}

Example:

Hello,

A new CRM Lead has been created.

Lead Name: {{lead_name}}
Customer: {{customer}}
Email: {{email}}
Phone: {{phone}}
Salesperson: {{salesperson}}
Expected Revenue: {{expected_revenue}}

Regards,
Odoo CRM

When the workflow runs, the placeholders are replaced with the actual CRM lead information.

## n8n Workflow

A basic n8n workflow contains:

Webhook
    |
    v
Code / JavaScript
    |
    v
Send Email

The Webhook node receives the lead data from Odoo.

The JavaScript node processes the data and replaces the configured email placeholders.

The Email node sends the final notification to the configured recipient.

## Installation

1. Copy the crm_n8n_notification folder into your Odoo custom addons directory.

2. Restart Odoo.

3. Update the Apps List.

4. Search for CRM n8n Notification.

5. Install the module.

6. Configure the module from Odoo Settings.

## Requirements

- Odoo 19
- Python compatible with Odoo 19
- n8n
- Configured email service in n8n

## Security

Do not upload sensitive information to GitHub, including:

- n8n passwords
- Gmail passwords
- Gmail App Passwords
- API keys
- Database passwords
- n8n encryption keys
- Private credentials
- .env files
- Production configuration files

The webhook URL and email configuration should be configured separately in each Odoo installation.

## Current Scope

The current version supports:

CRM Lead Creation
    |
    v
Odoo to n8n Webhook
    |
    v
Process Lead Data
    |
    v
Replace Email Placeholders
    |
    v
Send Email Notification

## Future Improvements

Possible future improvements include:

- Webhook connection testing
- Webhook error logging
- Retry mechanism for failed notifications
- Notification history
- Multiple CRM triggers
- Multiple recipients
- Conditional notifications
- Multiple email templates
- Multi-company support
- Webhook authentication
- Additional notification services

## Version

Odoo Version: 19.0

Module Version: 1.0.0

## License

This project is licensed under the MIT License.

See the LICENSE file for more information.

## Author

Aniket Bhadauria

Odoo Developer | Python Developer
