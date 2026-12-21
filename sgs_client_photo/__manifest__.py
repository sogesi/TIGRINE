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
    "name": "Client Avatar",
    "version": "17.0",

    "license": "OPL-1",
    'author': 'Tigrine',
    'company': 'sogesi',
    'maintainer': 'sogesi',
    'website': 'https://www.sogesi-dz.com',
    'countries': ['dz'],

    "depends": [
        "website"
    ],
    "data": [
        "views/portal_templates.xml"
    ],
    "assets": {
        "web.assets_frontend": [
            "sgs_client_photo/static/src/css/profile_photo.css"
        ]
    },
    "installable": True,
    "auto_install": False,
    "category": "Website",

}
