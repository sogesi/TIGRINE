from odoo import fields, models


class ResUsersApprove(models.Model):
    """Store Signup Information of Users from Website"""
    _name = 'res.users.approve'
    _description = "Approval Request Details"

    name = fields.Char(help="Nom utilisateur", string='Nom')
    email = fields.Char(help="Email utilisateur", string="Email")
    password = fields.Char(help="Mot de passe utilisateur", string="Mot de passe")
    for_approval_menu = fields.Boolean(string='Menu d\'approbation',
                                       default=False,
                                       help="Vérifiez que la demande est approuvée")
    approved_date = fields.Datetime(string='Date d\'approbation', copy=False,
                                    help="Date d'approbation de la demande d'inscription")
    attachment_ids = fields.One2many('user.approval.window',
                                     'approval_id',
                                     string='Pièces jointes',
                                     help="Stocker le document téléchargé")
    hide_button = fields.Boolean(string='Pour masquer le bouton',
                                 default=False,
                                 help="Vérifiez si le bouton est utilisé ou non.")

    def action_approve_login(self):
        """To approve the request from website"""
        self.for_approval_menu = True
        self.hide_button = True
        user = self.env['res.users'].sudo().search([('login', '=', self.email)])
        if not user:
            user = self.env['res.users'].sudo().create({
                'login': self.email,
                'name': self.name,
                'password': self.password,
                'groups_id': [(4, self.env.ref('base.group_portal').id)]
            })
            template = self.env.ref(
                'auth_signup.mail_template_user_signup_account_created',
                raise_if_not_found=False)
            email_values = {
                'email_to': user.login, }
            template.send_mail(user.id, email_values=email_values,
                               force_send=True)

    def action_reject_login(self):
        """To reject the request from website"""
        self.for_approval_menu = False
        self.hide_button = True
        user = self.env['res.users'].sudo().search([('login', '=', self.email)])
        if user:
            user.unlink()
