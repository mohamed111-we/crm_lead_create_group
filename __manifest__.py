{
    'name': 'CRM Lead Create Button Access',
    'version': '18.0.1.0.0',
    'category': 'CRM',
    'summary': 'Restrict Create button on CRM Leads by user group',
    'description': """
This module restricts the Create button on CRM Leads (Form, Tree, Kanban views)
and makes it visible only for users belonging to a specific group.
    """,
    'author': 'Mohamed Yehya',
    'website': 'https://www.yourcompany.com',
    'depends': [
        'crm',
    ],
    'data': [
        'security/crm_lead_create_group.xml'
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
