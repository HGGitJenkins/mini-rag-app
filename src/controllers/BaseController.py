from helpers.config import get_settings, Settings

class BaseController:
    def __init__(self, app_settings: Settings):
        self.app_settings = app_settings