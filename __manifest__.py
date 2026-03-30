# -*- coding: utf-8 -*-
{
    'name': "APP ONE",
    'version': '17.0.0.1.0',
    'summary': "Simple test module",
    'description': "A very simple Odoo module for testing.",
    'author': "Youssef",
    'category': 'Services',
    'depends': [
        'base',
        'web',
        'sale',
        'account',
        'mail',
        'contacts',
        ],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',

        'data/sequence.xml',

        'views/base_menu.xml',
        'views/property_view.xml',
        'views/owner_view.xml',
        'views/tag_view.xml',
        'views/res_partner_views.xml',
        'views/sale_order_view.xml',
        'views/building_view.xml',
        'views/property_history_view.xml',
        'views/account_move_view.xml',
        'wizard/change_state_view.xml',
        
        'reports/property_report.xml',
    ],
    'assets': {
        'web.assets_backend': ['app_one/static/src/css/property.css'],
        'web.report_assets_common': ['app_one/static/src/css/font.css']
    },
    'application': True,
    'license': 'LGPL-3',
}
