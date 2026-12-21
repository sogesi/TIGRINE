from odoo import models, fields, api, _


class ResPartner(models.Model):
    _inherit = 'res.partner'

    def check_vat(self):
        # Ne pas faire de validation de TVA
        return True
