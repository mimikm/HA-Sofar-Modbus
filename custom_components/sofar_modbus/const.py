"""Constants for the Sofar Modbus integration."""
DOMAIN = "sofar_modbus"
MANUFACTURER = "Sofar Solar"

CONF_SLAVE = "slave"
CONF_FRAMING = "framing"
CONF_SCAN_INTERVAL = "scan_interval"
CONF_MAX_BATTERY_POWER = "max_battery_power"
CONF_KEEPALIVE = "passive_keepalive"
CONF_AUTO_TIME_SYNC = "auto_time_sync"
CONF_BATTERY_CAPACITY = "battery_capacity"

DEFAULT_PORT = 502
DEFAULT_SLAVE = 1
DEFAULT_SCAN_INTERVAL = 10
DEFAULT_MAX_BATTERY_POWER = 3000
DEFAULT_ACTION_POWER = 500  # W, initial Battery action power on a new install
PASSIVE_HINT = ("ME3000SP / HYD-ES only obey battery commands in Passive mode – set it on the inverter: "
                "Basic Setting > Energy Storage Mode > Passive Mode")
DEFAULT_KEEPALIVE = False
DEFAULT_AUTO_TIME_SYNC = False
DEFAULT_BATTERY_CAPACITY = 0.0  # kWh, 0 = not set
# Seconds to wait before applying "Auto (self use)"; a newer battery command cancels it.
AUTO_DELAY = 2.5
TIME_SYNC_THRESHOLD = 30  # seconds of drift before auto sync

PLATFORMS = ["sensor", "binary_sensor", "select", "number", "switch", "button", "time"]
