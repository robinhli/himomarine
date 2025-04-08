# -*- coding: utf-8 -*-
{
    'name': "hr_expense_sale_order",

    'summary': """
        add a sale order field to hr expense.""",

    'description': """
        add a sale order field to hr expense.
    """,

    'author': "Robin@opendott",

    'category': 'Sales/Sales',
    'version': '18.0.0.1',

    # any module necessary for this one to work correctly
    'depends': ['hr_expense', 'sale'],
    'data': [
        'views/hr_expense_views.xml',
    ],
}
