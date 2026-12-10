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

from typing import TYPE_CHECKING

import pytest
from qgis.core import QgsUserProfileManager

from qgis_plugin_tools.utils import window_utils

if TYPE_CHECKING:
    from unittest.mock import MagicMock

    from pytest_mock import MockerFixture
    from qgis.gui import QgisInterface
    from qgis.PyQt.QtWidgets import QMainWindow


@pytest.fixture
def mock_profile_manager(
    qgis_iface: "QgisInterface",
    mocker: "MockerFixture",
) -> "MagicMock":
    m_profile_manager = mocker.create_autospec(QgsUserProfileManager, instance=True)
    m_profile_manager.userProfile.return_value.name.return_value = "Test Profile"
    qgis_iface.userProfileManager = lambda: m_profile_manager
    return m_profile_manager


@pytest.mark.parametrize(
    ("version", "title_ends_with"),
    [
        ("1.2.3", " [Test Profile - 1.2.3]"),
        ("latest", " [Test Profile - latest]"),
    ],
    ids=[
        "production",
        "test/local",
    ],
)
def test_update_title_bar_text(
    version: str,
    title_ends_with: str,
    qgis_parent: "QMainWindow",
    mock_profile_manager: "MagicMock",
):
    # Arrange
    mock_profile_manager.reset_mock()

    # Act
    window_utils.update_qgis_window_title(version)

    # Assert
    mock_profile_manager.userProfile.return_value.name.assert_called()
    window_title = qgis_parent.windowTitle()
    # Ignore checking QGIS version, whole title is something like:
    # QGIS 3.40.03 [Test Profile - 1.2.3]
    assert window_title.startswith("QGIS ")
    assert window_title.endswith(title_ends_with)


def test_window_title_updater_is_callable_without_arguments(
    qgis_parent: "QMainWindow",
    mock_profile_manager: "MagicMock",
):
    # Arrange
    updater = window_utils.create_window_title_updater("1.2.3")

    # Act: windowTitleChanged emits the new title as an argument, the slot ignores it
    updater()

    # Assert
    assert qgis_parent.windowTitle().endswith(" [Test Profile - 1.2.3]")
