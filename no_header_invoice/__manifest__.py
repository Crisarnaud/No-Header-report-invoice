# -*- coding: utf-8 -*-
{
    'name': "Gestions des headers sur la facture",
    'summary': """Management header in invoice report""",
    'description': """Management header in invoice report""",
    'author': "@crisarnaud",
    'version': '17.0',
    'category': 'Accounting',
    'depends': ['base', 'account', 'web'],
    'licenses': 'LGPL-3',
    'data': [
        'report/report_menu.xml',
       # 'report/report_invoice.xml',
    ],
    'qweb': [],
    'installable': True,
    'application': False,
    'auto_install': False,
}
