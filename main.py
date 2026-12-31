from utilities.config_manager import ConfigManager

config = ConfigManager("stage")

print(config.base_url)

print(config.browser)