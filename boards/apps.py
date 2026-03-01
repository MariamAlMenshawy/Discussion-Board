from django.apps import AppConfig
from suit.apps import DjangoSuitConfig

class SuiteConfig(DjangoSuitConfig):
    layout = 'horizontal'

class BoardsConfig(AppConfig):
    name = 'boards'
