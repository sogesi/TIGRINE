from odoo import http, _
from odoo.http import request
import logging

_logger = logging.getLogger(__name__)


class WebsiteSignupApprovalFix(http.Controller):
    """Correction du module website_signup_approval pour éviter TypeError."""

    @http.route('/web/signup', type='http', auth='public', website=True, sitemap=False)
    def web_auth_signup_safe(self, *args, **kw):
        """
        Surcharge douce : on vérifie que country_id est valide
        avant que le contrôleur d’origine ne fasse int(None).
        """
        # Récupérer les paramètres envoyés
        qcontext = self.get_auth_signup_qcontext()
        qcontext['country_ids'] = http.request.env['res.country'].sudo().search([
        ])
        qcontext['state_ids'] = http.request.env['res.country.state'].sudo().search([
        ])
        qcontext['commune_ids'] = http.request.env['res.country.state.commune'].sudo().search([
        ])
        params = request.params.copy()

        # Nettoyage des champs sensibles
        for key in ('country_id', 'state_id', 'commune_id'):
            val = params.get(key)
            # Si vide ou None -> on le supprime
            if not val or val in ('None', 'false', 'False', 'null', ''):
                _logger.warning("SignupFix: suppression du champ vide %s", key)
                params.pop(key, None)

        # Réinjecter les valeurs nettoyées dans request.params
        request.params.clear()
        request.params.update(params)

        # Appeler le contrôleur original du module tiers
        # Cela appellera la route définie par le module tiers
        return request.env['ir.http']._dispatch()
