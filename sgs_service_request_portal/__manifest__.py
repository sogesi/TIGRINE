###########################################################
# Copyright © 2025 SOGESI                                 #
# https://sogesi-dz.com/                                  #
# support: sogesi@sogesi-dz.com                          #
# author: Tigrine Abdel Nasser                            #
#                                                         #
#                                                    /$$  #
#                                                   |__/  #
#   /$$$$$$$  /$$$$$$   /$$$$$$   /$$$$$$   /$$$$$$$ /$$  #
#  /$$_____/ /$$__  $$ /$$__  $$ /$$__  $$ /$$_____/| $$  #
# |  $$$$$$ | $$  \ $$| $$  \ $$| $$$$$$$$|  $$$$$$ | $$  #
#  \____  $$| $$  | $$| $$  | $$| $$_____/ \____  $$| $$  #
#  /$$$$$$$/|  $$$$$$/|  $$$$$$$|  $$$$$$$ /$$$$$$$/| $$  #
# |_______/  \______/  \____  $$ \_______/|_______/ |__/  #
#                      /$$  \ $$                          #
#                     |  $$$$$$/                          #
#                      \______/                           #
###########################################################

{
    'name': 'Service Request Portal',
    'version': '17.0.0.0.1',
    'category': 'Services',
    'summary': 'Allow portal users to create service requests',
    'description': """
        Service Request Management
        ==========================
        * Portal users can create service requests
        * Track request status
        * Internal team can manage requests
        * Email notifications
    """,
    'author': 'Tigrine',

    'company': 'sogesi',
    'maintainer': 'sogesi',
    'website': 'https://www.sogesi-dz.com',
    'countries': ['dz'],

    'depends': ['base', 'portal', 'mail', 'web', 'website'],
    'data': [

        'security/ir.model.access.csv',
        'security/service_request_security.xml',

        'data/service_request_data.xml',
        'views/service_request_views.xml',
        'views/service_request_portal_templates.xml',
        'views/service_request_menus.xml',

        # 'views/website_portal_signup.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
