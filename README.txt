Group App Visibility — Odoo 20 (20.0.1.0.1)

INSTALLATION
Requires a deployment supporting custom Python addons.
Extract the ZIP and place sh_group_app_visibility in your custom addons path.
Restart Odoo 20, update the Apps list, remove the Apps filter, and install
Group App Visibility. For an existing migrated installation, replace the
addon code and upgrade the module. This addon does not migrate an Odoo 19
 database to Odoo 20. Keep only one version in your addons paths.

USAGE
Enable developer mode, then open Settings > App Visibility (next to Technical).
Create or open a group, enable Restrict Visible Apps, select Attendance and
Timesheets (or other apps), and assign users. Reload Odoo afterward.
The App Visibility tab is also available in the standard group form.
Grant ordinary application permissions separately.

BEHAVIOR
Only Settings administrators can configure visibility.
Settings administrators and superuser mode bypass the restriction.
Disabled restriction: normal Odoo menus.
Enabled with no apps selected: no apps.
Multiple restricted groups: intersection of selected apps.
Inherited group memberships are included.
New apps stay hidden until selected. Selections represent root menus.
Hiding navigation does not revoke model, URL, API, or linked-action access.

ODOO 20 CHANGES
Version updated to 20.0.1.0.1.
Replaced removed registry.clear_cache() calls with
self.env.transaction.invalidate_ormcache("default").
Retained model fields, relation table, and XML IDs for existing settings.
Checked the Odoo 20 menu hook, group form, and Settings menu references
against the official 20.0 branch on 2026-12-12.

VALIDATION
Python syntax, XML parsing, manifest files, and ZIP integrity checked.
No Odoo 20 runtime/database is available here; install/upgrade and browser
behavior still require staging verification. Test restricted and unrestricted
users, administrators, inherited groups, multiple restricted groups, empty
selections, and visibility edits after menus have been cached.

SOURCE REFERENCES
https://github.com/odoo/odoo/blob/20.0/odoo/addons/base/models/ir_ui_menu.py
https://github.com/odoo/odoo/blob/20.0/odoo/addons/base/models/res_groups.py
https://github.com/odoo/odoo/blob/20.0/odoo/orm/environments.py
https://github.com/odoo/odoo/blob/20.0/odoo/addons/base/views/res_groups_views.xml
https://github.com/odoo/odoo/blob/20.0/odoo/addons/base/views/base_menus.xml

VERSION 20.0.1.0.1
App Visibility is directly under Settings, sequence 111, after Technical
(sequence 110). The menu requires base.group_no_one and is hidden outside
developer mode by standard Odoo menu loading. The action and fields remain
restricted to Settings administrators. Upgrade the addon and reload Odoo.

TECHNICAL MODULE NAME
sh_group_app_visibility
This is a new technical module identity. If group_app_visibility is already
installed, do not treat this renamed package as an in-place upgrade or
install both side by side. Back up the database and migrate module/XML-ID
ownership with a version-appropriate database migration before deploying
the renamed addon. Existing settings require migration to be preserved.
