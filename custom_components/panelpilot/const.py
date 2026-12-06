"""Stałe integracji Panel Pilot."""

DOMAIN = "panelpilot"
VERSION = "0.1.48"
PLATFORMS = ["binary_sensor", "button", "light", "select", "sensor"]

STATIC_URL = "/panelpilot_static"
# Dźwięki dzwonka wgrane w edytorze: folder w konfiguracji HA (aktualizacja integracji ich nie usuwa).
SOUNDS_URL = "/panelpilot_sounds"
SOUNDS_DIR = "panelpilot_sounds"
SOUND_MAX_BYTES = 2 * 1024 * 1024
EDITOR_PATH = "panelpilot"
CONF_SIDEBAR = "sidebar"

SIGNAL_NEW_PANEL = "panelpilot_new_panel"
SIGNAL_PANEL = "panelpilot_panel_{}"
SIGNAL_ADMIN = "panelpilot_admin"

MAX_PANELS = 30
