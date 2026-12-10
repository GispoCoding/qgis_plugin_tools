# SPDX-License-Identifier: GPL-2.0-or-later
#
# Copyright (C)
# - 2019-2020 3Liz, info@3liz.org
# - 2020-2025 Gispo OY, info@gispo.fi
# - 2022-2026 qgis_plugin_tools contributors, info@osgeo.fi
#
# This file is part of qgis_plugin_tools.
#
# qgis_plugin_tools is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 2 of the License, or
# (at your option) any later version.
#
# qgis_plugin_tools is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with qgis_plugin_tools.  If not, see <https://www.gnu.org/licenses/>.

from collections.abc import Callable
from typing import TYPE_CHECKING, cast

from qgis.core import Qgis
from qgis.utils import iface as utils_iface

if TYPE_CHECKING:
    from qgis.gui import QgisInterface

iface = cast("QgisInterface", utils_iface)


def _get_profile_name() -> str:
    return iface.userProfileManager().userProfile().name()


def _get_window_title(
    qgis_version: str,
    qgis_profile: str,
    plugin_version: str,
) -> str:
    return f"QGIS {qgis_version} [{qgis_profile} - {plugin_version}]"


def update_qgis_window_title(plugin_version: str) -> None:
    """Update QGIS window title.

    The title consists of QGIS version, `plugin_version` and QGIS profile name:

    QGIS 4.22.1 [default - 1.2.3]
    """
    qgis_profile = _get_profile_name()
    qgis_version = str(Qgis.versionInt())

    formatted_qgis_version = f"{qgis_version[0]}.{qgis_version[1:3]}.{qgis_version[3:]}"
    iface.mainWindow().setWindowTitle(
        _get_window_title(formatted_qgis_version, qgis_profile, plugin_version)
    )


def create_window_title_updater(plugin_version: str) -> Callable[[], None]:
    """Returns update function for updating the QGIS window title.


    The title consists of QGIS version, `plugin_version` and QGIS profile name:

    QGIS 4.22.1 [default - 1.2.3]

    Use it like this:

    ```
    from qgis_plugin_tools.tools import version
    # plugin.py - initGui
    self._window_title_updater = qgis_window_title.create_window_title_updater(
            version.version() # Version of your plugin or some other text
    )
    iface.mainWindow().windowTitleChanged.connect(self._window_title_updater)
    ...

    # plugin.py - unload
    iface.mainWindow().windowTitleChanged.disconnect(self._window_title_updater)
    ...
    ```
    """

    def _update() -> None:
        update_qgis_window_title(plugin_version)

    return _update
