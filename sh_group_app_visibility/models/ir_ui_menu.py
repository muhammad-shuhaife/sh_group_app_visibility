from odoo import api, models


class IrUiMenu(models.Model):
    _inherit = "ir.ui.menu"

    @api.model
    def _visible_menu_ids(self, debug=False):
        visible = super()._visible_menu_ids(debug=debug)
        if self.env.su or self.env.user.has_group("base.group_system"):
            return visible
        groups = self.env["res.groups"].sudo().browse(
            self.env.user.groups_id.ids
        ).filtered("restrict_visible_apps")
        if not groups:
            return visible
        allowed_roots = None
        for group in groups:
            roots = set(group.visible_app_menu_ids.filtered(
                lambda menu: not menu.parent_id
            ).ids)
            allowed_roots = roots if allowed_roots is None else allowed_roots & roots
        if not allowed_roots:
            return frozenset()
        allowed = self.sudo().with_context(**{"ir.ui.menu.full_list": True}).search([
            ("id", "child_of", list(allowed_roots)),
        ])
        return frozenset(set(visible).intersection(allowed.ids))
