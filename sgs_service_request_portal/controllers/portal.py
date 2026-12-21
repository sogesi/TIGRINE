# -*- coding: utf-8 -*-
# Copyright 2025 sogesi - Tigrine Abdel Nasser

from odoo import http, _
from odoo.http import request
from odoo.addons.portal.controllers.portal import CustomerPortal, pager as portal_pager
from odoo.exceptions import AccessError, MissingError
from odoo.tools import groupby as groupbyelem
from operator import itemgetter


class ServiceRequestPortal(CustomerPortal):

    def _prepare_home_portal_values(self, counters):
        values = super()._prepare_home_portal_values(counters)
        if 'service_request_count' in counters:
            service_request_count = request.env['service.request'].search_count([]) \
                if request.env['service.request'].check_access_rights('read', raise_exception=False) else 0
            values['service_request_count'] = service_request_count
        return values

    @http.route(['/my/service_requests', '/my/service_requests/page/<int:page>'],
                type='http', auth="user", website=True)
    def portal_my_service_requests(self, page=1, date_begin=None, date_end=None,
                                   sortby=None, filterby=None, **kw):
        values = self._prepare_portal_layout_values()
        ServiceRequest = request.env['service.request']

        domain = []

        searchbar_sortings = {
            'date': {'label': _('Date la plus récente'), 'order': 'date_requested desc'},
            'name': {'label': _('Numéro'), 'order': 'name'},
            'state': {'label': _('État'), 'order': 'state'},
        }

        searchbar_filters = {
            'all': {'label': _('Tous'), 'domain': []},
            'submitted': {'label': _('Soumis'), 'domain': [('state', '=', 'submitted')]},
            'in_progress': {'label': _('En cours'), 'domain': [('state', '=', 'in_progress')]},
            'done': {'label': _('Terminé'), 'domain': [('state', '=', 'done')]},
        }

        # Default sort and filter
        if not sortby:
            sortby = 'date'
        order = searchbar_sortings[sortby]['order']

        if not filterby:
            filterby = 'all'
        domain += searchbar_filters[filterby]['domain']

        # Count for pager
        service_request_count = ServiceRequest.search_count(domain)

        # Pager
        pager = portal_pager(
            url="/my/service_requests",
            url_args={'date_begin': date_begin, 'date_end': date_end,
                      'sortby': sortby, 'filterby': filterby},
            total=service_request_count,
            page=page,
            step=self._items_per_page
        )

        # Content according to pager and archive selected
        service_requests = ServiceRequest.search(domain, order=order,
                                                 limit=self._items_per_page,
                                                 offset=pager['offset'])
        request.session['my_service_requests_history'] = service_requests.ids[:100]

        values.update({
            'date': date_begin,
            'service_requests': service_requests,
            'page_name': 'service_request',
            'pager': pager,
            'default_url': '/my/service_requests',
            'searchbar_sortings': searchbar_sortings,
            'searchbar_filters': searchbar_filters,
            'sortby': sortby,
            'filterby': filterby,
        })
        return request.render("sgs_service_request_portal.portal_my_service_requests", values)

    @http.route(['/my/service_requests/<int:request_id>'],
                type='http', auth="user", website=True)
    def portal_my_service_request(self, request_id=None, access_token=None, **kw):
        try:
            request_sudo = self._document_check_access('service.request', request_id,
                                                       access_token=access_token)
        except (AccessError, MissingError):
            return request.redirect('/my')

        values = self._service_request_get_page_view_values(request_sudo, access_token, **kw)
        return request.render("sgs_service_request_portal.portal_service_request_page", values)

    def _service_request_get_page_view_values(self, service_request, access_token, **kwargs):
        values = {
            'page_name': 'service_request',
            'service_request': service_request,
        }
        return self._get_page_view_values(service_request, access_token, values,
                                          'my_service_requests_history', False, **kwargs)

    @http.route(['/my/service_requests/new'], type='http', auth="user", website=True)
    def portal_create_service_request(self, **kw):
        values = self._prepare_portal_layout_values()
        values.update({
            'page_name': 'service_request_new',
            'service_types': request.env['service.request']._fields['service_type'].selection,
            'priorities': request.env['service.request']._fields['priority'].selection,
            'csrf_token': request.csrf_token(),
        })
        return request.render("sgs_service_request_portal.portal_create_service_request", values)

    @http.route(['/my/service_requests/create'], type='http', auth="user",
                website=True, methods=['POST'], csrf=True)
    def portal_create_service_request_submit(self, **post):
        ServiceRequest = request.env['service.request']

        values = {
            'title': post.get('title'),
            'description': post.get('description'),
            'service_type': post.get('service_type'),
            'priority': post.get('priority', '1'),
            'partner_id': request.env.user.partner_id.id,
        }

        # Handle file uploads
        attachments = []
        for field_name in request.httprequest.files:
            file = request.httprequest.files[field_name]
            if file:
                attachment = request.env['ir.attachment'].sudo().create({
                    'name': file.filename,
                    'datas': file.read(),
                    'res_model': 'service.request',
                    'res_id': 0,
                })
                attachments.append(attachment.id)

        if attachments:
            values['attachment_ids'] = [(6, 0, attachments)]

        service_request = ServiceRequest.sudo().create(values)

        # Update attachments with correct res_id
        if attachments:
            request.env['ir.attachment'].sudo().browse(attachments).write({
                'res_id': service_request.id
            })

        return request.redirect('/my/service_requests/%s' % service_request.id)
