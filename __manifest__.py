# -*- coding: utf-8 -*-
{
    'name': "Sales Order Basic Enhancement ",
    'summary': """
    """,
    'description': """
    """,
    'author': "CDS Solutions SRL",
    'website': "www.cdsegypt.com",
    'contributors': [
        'Ramadan Khalil <rkhalil1990@gmail.com>',
    ],
    'version': '0.1',
    'depends': ['sale', 'sale_management'],
    'data': [
         'security/groups.xml',
        # 'security/ir_rule.xml',
         'security/ir.model.access.csv',
         'views/sale_order_views.xml',
    ],
    'license': 'OPL-1',
    "pre_init_hook": None,
    "post_init_hook": None,
}
