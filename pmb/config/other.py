# Copyright 2024 Oliver Smith
# SPDX-License-Identifier: GPL-3.0-or-later
import pmb.config.pmaports
import pmb.helpers.ui
from pmb.core import Config
from pmb.core.config import ServiceManagerConfig
from pmb.meta import Cache


@Cache()
def is_systemd_selected(config: Config) -> bool:
    # v25.12 compat
    if pmb.helpers.ui.check_option(
        config.ui, "pmb:systemd-never", with_extra_repos="disabled", must_exist=False
    ):
        return False
    if not pmb.helpers.ui.check_option(
        config.ui, "pmb:systemd", with_extra_repos="disabled", must_exist=False
    ):
        return False
    if config.service_manager == ServiceManagerConfig.SYSTEMD:
        return True
    if config.service_manager == ServiceManagerConfig.OPENRC:
        return False
    current_ui_needs_systemd = pmb.helpers.ui.check_option(
        config.ui, "pmb:default-systemd", with_extra_repos="disabled", must_exist=False
    )

    return current_ui_needs_systemd if current_ui_needs_systemd is not None else False


def systemd_selected_str(config: Config) -> tuple[str, str]:
    # v25.12 compat
    if pmb.helpers.ui.check_option(config.ui, "pmb:systemd-never", must_exist=False):
        return "no", "not supported by selected UI"
    if not pmb.helpers.ui.check_option(config.ui, "pmb:systemd", must_exist=False):
        return "no", "not supported by selected UI"
    if config.service_manager == ServiceManagerConfig.SYSTEMD:
        return "yes", "'systemd' selected in 'pmbootstrap init'"
    if config.service_manager == ServiceManagerConfig.OPENRC:
        return "no", "'openrc' selected in 'pmbootstrap init'"
    if pmb.helpers.ui.check_option(config.ui, "pmb:default-systemd", must_exist=False):
        return "yes", "default for selected UI"
    return "no", "default for selected UI"
