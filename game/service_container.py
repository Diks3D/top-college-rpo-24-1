__all__ = [
    'ServiceContainer'
]

class ServiceContainer():
    services={}

    @classmethod
    def set_service(cls, alias, service):
        cls.services[alias] = service

    @classmethod
    def get_service(cls, alias):
        return cls.services.get(alias)