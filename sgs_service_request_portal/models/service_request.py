# -*- coding: utf-8 -*-
# Copyright 2025 sogesi - Tigrine Abdel Nasser

from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class ServiceRequest(models.Model):
    _name = 'service.request'
    _description = 'Service Request'
    _inherit = ['mail.thread', 'mail.activity.mixin', 'portal.mixin']
    _order = 'create_date desc'

    name = fields.Char(string='Numéro de demande', required=True, copy=False,
                       readonly=True, default='Nouveau')
    title = fields.Char(string='Titre', required=True, tracking=True)
    description = fields.Text(string='Description', required=True, tracking=True)
    partner_id = fields.Many2one('res.partner', string='Client',
                                 required=True, tracking=True,
                                 default=lambda self: self.env.user.partner_id)
    user_id = fields.Many2one('res.users', string='Assigné à', tracking=True)
    state = fields.Selection([
        ('draft', 'Brouillon'),
        ('submitted', 'Soumis'),
        ('in_progress', 'En cours'),
        ('done', 'Terminé'),
        ('cancelled', 'Annulé')
    ], string='État', default='draft', required=True, tracking=True)

    priority = fields.Selection([
        ('0', 'Faible'),
        ('1', 'Normal'),
        ('2', 'Élevé'),
        ('3', 'Urgent')
    ], string='Priorité', default='1', tracking=True)

    service_type = fields.Selection([
        ('technical', 'Support Technique'),
        ('maintenance', 'Maintenance'),
        ('information', 'Information'),
        ('other', 'Autre')
    ], string='Type de service', required=True, tracking=True)

    date_requested = fields.Datetime(string='Date de demande',
                                     default=fields.Datetime.now, required=True)
    date_completed = fields.Datetime(string='Date de complétion', readonly=True)

    response = fields.Text(string='Réponse', tracking=True)
    attachment_ids = fields.Many2many('ir.attachment', string='Pièces jointes')

    company_id = fields.Many2one('res.company', string='Société',
                                 default=lambda self: self.env.company)

    color = fields.Integer(string='Color Index')

    is_frontend_multilang = fields.Boolean(string='Frontend Multilang', default=False)

    @api.model
    def create(self, vals):
        if vals.get('name', 'Nouveau') == 'Nouveau':
            vals['name'] = self.env['ir.sequence'].next_by_code('service.request') or 'Nouveau'
        if vals.get('state') == 'draft':
            vals['state'] = 'submitted'
        return super(ServiceRequest, self).create(vals)

    def action_submit(self):
        self.write({'state': 'submitted'})
        self._send_notification_email('submitted')

    def action_start(self):
        self.write({'state': 'in_progress'})
        self._send_notification_email('in_progress')

    def action_complete(self):
        self.write({
            'state': 'done',
            'date_completed': fields.Datetime.now()
        })
        self._send_notification_email('done')

    def action_cancel(self):
        self.write({'state': 'cancelled'})
        self._send_notification_email('cancelled')

    def action_reset_to_draft(self):
        self.write({'state': 'draft'})

    def _send_notification_email(self, state):
        """Send notification email based on state change"""
        template_id = False
        if state == 'submitted':
            template_id = self.env.ref('sgs_service_request_portal.email_template_service_request_submitted',
                                       raise_if_not_found=False)
        elif state == 'in_progress':
            template_id = self.env.ref('sgs_service_request_portal.email_template_service_request_in_progress',
                                       raise_if_not_found=False)
        elif state == 'done':
            template_id = self.env.ref('sgs_service_request_portal.email_template_service_request_done',
                                       raise_if_not_found=False)

        if template_id:
            template_id.send_mail(self.id, force_send=True)

    def _compute_access_url(self):
        super(ServiceRequest, self)._compute_access_url()
        for request in self:
            request.access_url = '/my/service_requests/%s' % request.id

    @api.model
    def _get_report_base_filename(self):
        self.ensure_one()
        return 'Service Request - %s' % (self.name)

    proposal_ids = fields.One2many(
        'service.request.proposal',
        'request_id',
        string='Propositions'
    )
    proposal_count = fields.Integer(
        string='Nombre de propositions',
        compute='_compute_proposal_count'
    )

    @api.depends('proposal_ids')
    def _compute_proposal_count(self):
        for record in self:
            record.proposal_count = len(record.proposal_ids)
