# -*- coding: utf-8 -*-
# Copyright 2025 sogesi - Tigrine Abdel Nasser

from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class ServiceRequestProposal(models.Model):
    _name = 'service.request.proposal'
    _description = 'Proposition pour Demande de Service'
    _rec_name = 'product_id'

    request_id = fields.Many2one(
        'service.request',
        string='Demande de Service',
        required=True,
        ondelete='cascade'
    )
    user_id = fields.Many2one(
        'res.users',
        string='Utilisateur',
        required=True,
        default=lambda self: self.env.user,
        readonly=True
    )
    product_id = fields.Many2one(
        'product.product',
        string='Produit',
        required=True
    )
    unit_price = fields.Float(
        string='Prix Unitaire',
        required=True,
        digits='Product Price'
    )
    notes = fields.Text(string='Notes')

    _sql_constraints = [
        ('unique_user_request',
         'UNIQUE(request_id, user_id)',
         'Un utilisateur ne peut créer qu\'une seule proposition par demande de service!')
    ]

    @api.model
    def create(self, vals):
        # Vérifier si l'utilisateur a déjà une proposition pour cette demande
        if 'request_id' in vals:
            existing = self.search([
                ('request_id', '=', vals['request_id']),
                ('user_id', '=', self.env.user.id)
            ])
            if existing:
                raise ValidationError(
                    "Vous avez déjà créé une proposition pour cette demande de service. "
                    "Veuillez modifier votre proposition existante."
                )
        return super(ServiceRequestProposal, self).create(vals)

    @api.model
    def search(self, args, offset=0, limit=None, order=None, count=False):
        """Limite la visibilité : chaque utilisateur ne voit que sa propre proposition"""
        if not self.env.user.has_group('sgs_service_request_portal.group_service_request_manager'):
            print("**********")
            args = args + [('user_id', '=', self.env.user.id)]
        return super(ServiceRequestProposal, self).search(
            args, offset=offset, limit=limit, order=order
        )

    def write(self, vals):
        """Empêche la modification des propositions d'autres utilisateurs"""
        for record in self:
            if record.user_id.id != self.env.user.id and not self.env.user.has_group('base.group_system'):
                raise ValidationError(
                    "Vous ne pouvez pas modifier la proposition d'un autre utilisateur."
                )
        return super(ServiceRequestProposal, self).write(vals)

    def unlink(self):
        """Empêche la suppression des propositions d'autres utilisateurs"""
        for record in self:
            if record.user_id.id != self.env.user.id and not self.env.user.has_group('base.group_system'):
                raise ValidationError(
                    "Vous ne pouvez pas supprimer la proposition d'un autre utilisateur."
                )
        return super(ServiceRequestProposal, self).unlink()
