# -*- coding: utf-8 -*-
# Copyright 2025 sogesi - Tigrine Abdel Nasser

from odoo import http
from odoo.http import request
import base64


class WebsiteProfilePhotoController(http.Controller):

    @http.route(['/my/profile_photo/upload'], type='http', auth='user', methods=['POST'], website=True)
    def profile_photo_upload(self, **post):
        upload_file = None
        try:
            upload_file = request.httprequest.files.get('image_1920')
        except Exception:
            upload_file = None

        # Find partner for current user
        user_env = request.env['res.users'].sudo()
        user_ids = user_env.search([('id', '=', request.session.uid)]).ids
        partner_env = request.env['res.partner'].sudo()
        partner_rec = None
        for id in user_ids:
            user_rec = user_env.search([('id', '=', id)])
            if user_rec and user_rec.partner_id:
                partner_ids = partner_env.search([('id', '=', user_rec.partner_id.id)]).ids
                for id in partner_ids:
                    partner_rec = partner_env.search([('id', '=', id)])
                    if partner_rec:
                        break
            if partner_rec:
                break

        if not partner_rec:
            return request.redirect('/web/login')

        if upload_file:
            try:
                filecontent = upload_file.read()
                if filecontent:
                    b64 = base64.b64encode(filecontent)
                    # write to the related field; write operates on the partner recordset we found
                    partner_rec.write({'image_1920': b64})
            except Exception:
                # For robustness, ignore errors and redirect back (could add flash message)
                pass

        # Redirect back to the profile photo page
        return request.redirect('/my/account')
