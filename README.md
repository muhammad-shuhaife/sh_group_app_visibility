# SH Group App Visibility

Control which Odoo apps appear for each user group, directly from Settings.

**Technical name:** `sh_group_app_visibility`  
**Available versions:** Odoo 17, 18, 19, and 20  
**Author:** [Shuhaife Binhamza](http://shuhaife.pages.dev/)  
**License:** LGPL-3

## Features

- Create and configure groups through a dedicated **App Visibility** menu.
- Choose the apps each group can see.
- Assign users from the configuration form.
- Access the menu next to **Technical** in Settings, with developer mode enabled.
- Configure visibility from the standard group form as well.
- Preserve normal Odoo application permissions.
- Include a module icon, banner, and illustrated Apps description page.

## Example

Create a group called **Attendance & Timesheet Users**, enable **Restrict Visible Apps**, and select **Attendance** and **Timesheets**.

Members see those apps if their ordinary access rights permit them. Other app menus are hidden. Settings administrators are exempt.

## Supported versions

Use the package matching your Odoo installation:

| Odoo version | Package |
| --- | --- |
| 17 | `sh_group_app_visibility_odoo17.zip` |
| 18 | `sh_group_app_visibility_odoo18.zip` |
| 19 | `sh_group_app_visibility_odoo19.zip` |
| 20 | `sh_group_app_visibility_odoo20.zip` |

Each package contains the same addon directory: `sh_group_app_visibility`. Keep only the matching version in your addons path.

The version-specific ports adapt group fields, view syntax, and cache handling. Python syntax, XML/SVG, manifest references, and package integrity have been checked. **Installation and runtime behavior have not been verified against live Odoo databases. Test on staging before production.**

## Requirements

- The matching Odoo version.
- A deployment that supports custom Python addons, such as a self-hosted installation or Odoo.sh.
- The `base` and `web` modules.
- Settings administrator access for configuration.

## Installation

1. Extract the package for your Odoo version.
2. Place `sh_group_app_visibility` in a directory included in your Odoo `addons_path`.
3. Restart Odoo.
4. Enable developer mode.
5. Open **Apps → Update Apps List**.
6. Remove the default **Apps** search filter if necessary and search for **Group App Visibility**.
7. Install the module.

The Apps display name is **Group App Visibility**; its technical name is **sh_group_app_visibility**.

For later updates to the same technical module, replace its code, restart Odoo, upgrade the module, and reload the browser.

### Renaming an existing installation

If `group_app_visibility` is already installed, the renamed addon is a different module identity in Odoo. Simply replacing the folder or installing the new name is not an in-place upgrade.

Back up the database and use a version-appropriate database migration to preserve module ownership, external IDs, and existing configuration. Do not install both names side by side. A database migration script is not included.

## Configuration

1. Sign in as a Settings administrator and enable developer mode.
2. Open **Settings → App Visibility**, next to **Technical**.
3. Create a group or open an existing one.
4. Enable **Restrict Visible Apps**.
5. Select the desired apps in **Visible Apps**.
6. Add the relevant users in the **Users** tab.
7. Save and reload the affected users' browsers.
8. Configure normal application permissions separately.

The **App Visibility** tab is also available on the standard group form.

## Visibility rules

| Situation | Result |
| --- | --- |
| User has no restricted groups | Normal Odoo app visibility |
| One restricted group | Only its selected apps that normal permissions allow |
| Multiple restricted groups | Only apps selected in every restricted group, subject to normal permissions |
| Restriction enabled with no apps selected | All app menus hidden for affected non-exempt users |
| Restriction disabled | That group imposes no visibility restriction |
| Settings administrator or superuser mode | Visibility restrictions bypassed |
| New app installed | Hidden from restricted users until selected in each applicable restricted group |

Inherited memberships follow the corresponding Odoo version's standard group behavior. App selections refer to root menus, not installed addon records.

The App Visibility menu is intended for Settings administrators and is shown only when developer mode is enabled.

## Security scope

**This addon controls menu visibility, not data authorization.**

Hiding an app does not uninstall it or revoke access through URLs, APIs, linked actions, or other interfaces. Configure the appropriate Odoo access controls separately. Selecting an app here does not grant its underlying permissions.

## Package structure

```text
sh_group_app_visibility/
├── __init__.py
├── __manifest__.py
├── README.txt
├── models/
│   ├── __init__.py
│   ├── ir_ui_menu.py
│   └── res_groups.py
├── views/
│   ├── app_visibility_menu.xml
│   └── res_groups_views.xml
└── static/
    └── description/
        ├── index.html
        ├── icon.png
        ├── icon.svg
        ├── banner.svg
        ├── configuration.svg
        └── workflow.svg
```

The description page includes illustrative previews rather than screenshots of a running Odoo instance.

## Troubleshooting

**App Visibility does not appear:** Enable developer mode, confirm Settings administrator access, upgrade the addon if necessary, and reload the browser.

**A selected app is missing:** Check the user's normal application permissions and all restricted groups they belong to. Multiple restrictions are combined by intersection.

**All apps are hidden:** Check for a restricted group with an empty selection or restricted groups whose selected apps do not overlap.

**An administrator still sees every app:** Settings administrators are intentionally exempt. Verify restrictions with a regular user account.

**Changes are not visible:** Save the configuration and reload Odoo in the affected user's browser.

## Staging verification

Before deployment, verify installation and upgrades on the target Odoo version. Check regular and administrator accounts, inherited memberships, overlapping restrictions, empty selections, debug-mode menu visibility, and configuration changes after menus have been cached. Confirm that the selected apps' normal workflows remain usable.

## Author

Created by **Shuhaife Binhamza**.

[Visit my portfolio](http://shuhaife.pages.dev/)

## License

The module manifest declares **LGPL-3**. See the [GNU Lesser General Public License v3.0](https://www.gnu.org/licenses/lgpl-3.0.html).
