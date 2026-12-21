# -*- coding: utf-8 -*-
# Copyright 2025 sogesi - Tigrine Abdel Nasser

from odoo import http
from odoo.http import request
from odoo.addons.auth_signup.controllers.main import AuthSignupHome


class WebsiteCustomSignup(AuthSignupHome):

    def do_signup(self, qcontext):
        res = super().do_signup(qcontext)

        user = request.env['res.users'].sudo().search([('login', '=', qcontext.get('login'))], limit=1)
        if user:
            vals = {
                'nis': qcontext.get('nis'),
                'nif': qcontext.get('nif'),
                'fax': qcontext.get('fax'),
                'street': qcontext.get('street'),
                'street2': qcontext.get('street2'),
                'zip': qcontext.get('zip'),
                'city': qcontext.get('city'),
            }

            if qcontext.get('state_id'):
                vals['state_id'] = int(qcontext.get('state_id'))
            if qcontext.get('country_id'):
                vals['country_id'] = int(qcontext.get('country_id'))
            if qcontext.get('forme_juridique_id'):
                vals['forme_juridique_id'] = int(qcontext.get('forme_juridique_id'))
            if qcontext.get('activity_code_id'):
                activity_code_ids = qcontext.getlist('activity_code_id') if hasattr(qcontext,
                                                                                    'getlist') else qcontext.get(
                    'activity_code_id')
                if isinstance(activity_code_ids, str):
                    activity_code_ids = [activity_code_ids]
                vals['activity_code_id'] = [(6, 0, [int(x) for x in activity_code_ids])]

            user.partner_id.sudo().write(vals)

        return res
