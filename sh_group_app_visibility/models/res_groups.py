from odoo import api, fields, models


class ResGroups(models.Model):
    _inherit = "res.groups"

    restrict_visible_apps = fields.Boolean(
        string="Restrict Visible Apps", groups="base.group_system",
        help="When enabled, members see only selected apps they normally have access to. An empty selection hides all apps. Settings administrators bypass this restriction.",
    )
    visible_app_menu_ids = fields.Many2many(
        "ir.ui.menu", "group_visible_app_menu_rel", "group_id", "menu_id",
        string="Visible Apps", domain=[("parent_id", "=", False)],
        groups="base.group_system",
        help="Select root app menus. Multiple restricted groups are combined by intersection.",
    )

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        self.env.transaction.invalidate_ormcache("default")
        return records

    def write(self, vals):
        result = super().write(vals)
        if {"restrict_visible_apps", "visible_app_menu_ids"}.intersection(vals):
            self.env.transaction.invalidate_ormcache("default")
        return result

    def unlink(self):
        result = super().unlink()
        self.env.transaction.invalidate_ormcache("default")
        return result
