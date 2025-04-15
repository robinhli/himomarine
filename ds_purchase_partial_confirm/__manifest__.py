# -*- coding: utf-8 -*-
{
    'name': "ds_purchase_partial_confirm",

    'summary': """
        Partially confirm the RFQ to Purchase Order. That is some of purchase order line
        change to a new purchase order, and other purchase order line still at draft.""",

    'description': """
        1. Partially confirm the RFQ to Purchase Order. That is some of purchase order line
        change to a new purchase order, and other purchase order line still at draft.
        2. add a new menu to partially confirm any purchase line.
    """,

    'author': "opendott",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/12.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '18.0.0.1',

    # any module necessary for this one to work correctly
    'depends': ['purchase_stock'],
    # ds_origin_track for showing origin_sale_line_id field
    # ki_po_line_sequence for showing the sequence field
    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'wizard/purchase_partial_confirm_views.xml',
        'views/purchase_order_views.xml',
        'views/res_partner_views.xml',
    ],
}
