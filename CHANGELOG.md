# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## Unreleased

- Feature: Add window utils for updating QGIS window title

## 2.1.2 - 2026-10-03

- Fix: avoiding logging errors in the Python console
- Fix: ignore QGIS core plugins when finding plugin from loaded modules

## 2.1.1 - 2026-10-02

- Fix: find plugin from loaded modules if not called from a plugin
- Fix: support module level `load_ui` during plugin import

## 2.1.0 - 2026-10-01

- Fix: use Qgis.MessageLevel for message bar logger
- Feature: Add typing utils to help with type checking
- Maintenance: Move utils modules to utils package, old import paths are deprecated
- Feature: Add `i18n.setup_all_translators()` to find and install the translators of the calling plugin and its libraries

## 2.0.0 - 2026-09-25

- Breaking maintenance: Drop support for Python 3.11 and Python 3.10
- Breaking maintenance: [Relicense](https://github.com/osgeosuomi/qgis_plugin_tools/issues/106) the project under GPL-2.0-or-later
- Breaking maintenance: Remove deprecated functionality
- Fix: Message bar helpers no longer hide unrelated errors. Only `RuntimeError` is suppressed.
- Fix: Set raster temporal range to UTC correctly on PyQt6
- Maintenance: Add bandit security checks to linting.
- Maintenance: Replace an `assert` with a real check in `resources.plugin_path()` internals. No behaviour change.
- Maintenance: Move the package to a `src/` layout and build with the uv build backend instead of setuptools.
- Maintenance: use qgis-plugin-copier-template in the repository

## [1.1.1] - 2026-7-24

- Feature: Add timeout to network requests

## [1.0.0] - 2026-3-23

- Breaking fix: Log level setting key is no longer double prefixed with the plugin name. Check QGIS3.ini files to check if you need to update your settings.
- Breaking maintenance: Drop support for Python 3.9.
- Maintenance: Major development enviroment improvements.
- Maintentance: Make project compatible with QGIS 4

## [0.5.0] - 2024-5-21

- Feature: Support custom logger names for `log_if_fails` decorator

## [0.4.1] - 2024-2-1

- Fix: Fix submodule usage detection when installed as an embedded dependency
- Fix: Consider only external calls when detecting plugin path

## [0.4.0] - 2024-1-24

- Feature: New method `resources.load_ui_from_file()` to load a ui file from direct filepath
- Feature: Support subplugins. In some special cases it is wanted to include a plugin inside another. Now `resources.plugin_path()` supports this.
- Fix: Change the implementation of `resources.package_file()` to support Python 3.8
- Refactor: Changed the plugin identification logic used in `resources.plugin_path()`
- Maintenance: Updated development dependencies
- Maintenance: Test on three latest LTR release. That means we drop support for QGIS 3.16.

## [0.3.2] - 2023-11-29

- Fix: Recover from `TypeError` when getting plugin path. Enables pytest-xdist usage.

## [0.3.1] - 2023-08-08

- Feature: Add `exc_info` and `stack_info` parameters to message bar logger for capturing exception.

## [0.3.0] - 2023-03-14

- Feature: Add api to safely load package files
- Maintenance: Updated development dependencies
- Maintenance: Added automatic release actions

## [0.2.0] - 2022-05-12

## [0.1.0] - 2022-03-17
