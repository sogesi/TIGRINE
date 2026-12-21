
from odoo import fields, models


class UserApprovalWindow(models.Model):
    """Store Information of Attachment Field"""
    _name = 'user.approval.window'
    _description = 'Attachment Details in User Approval Window'

    attachments = fields.Binary(string='Piéces jointes', attachment=True,)
    approval_id = fields.Many2one('res.users.approve',
                                  help="Informations d'inscription de l'utilisateur",
                                  string="ID d'approbation")
