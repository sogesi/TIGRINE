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
    'name': 'Client Signup Address',
    'description': """ Signup Address Fields """,
    'summary': """ Signup Address Fields """,
    'category': 'Website',
    'version': '17.0.0.0',
    'author': 'Tigrine',

    'company': 'sogesi',
    'maintainer': 'sogesi',
    'website': 'https://www.sogesi-dz.com',
    'countries': ['dz'],

    'depends': [
        'portal', 'base'
    ],
    'data': [
        'views/auth_signup_template.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'sgs_client_signup_address/static/src/js/auth_signup.js',
            'sgs_client_signup_address/static/src/scss/auth_signup.scss',
        ],
    },

    'installable': True,
    'application': False,

}
