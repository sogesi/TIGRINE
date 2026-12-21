
from odoo import fields, models


class SignupApproval(models.Model):
    """Store Information's of User"""
    _name = 'signup.approval'
    _description = "Approval Request Details"

    login = fields.Char(string='Email', help="Identifiants de connexion de l'utilisateur")
    name = fields.Char(string='nom', help="Nom utilisateur")
    approved_date = fields.Datetime(string='Date d\'approbation', copy=False,
                                    help="Date d'approbation de la demande d'inscription")
    for_approval_menu = fields.Boolean(string='pour le Menu d\'approbation',
                                       help="Vérifiez que la demande est approuvée")

    def action_approve_login(self):
        """To approve the request from website"""
        self.env['res.users'].create({
            'name': self.name,
            'login': self.login,
        })
        self.env.ref('base.group_user').users.ids.pop()
