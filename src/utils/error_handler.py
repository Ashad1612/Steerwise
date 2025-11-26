"""Turn provider errors into standard ones"""

from src.core.cloud_abstraction import (
    CloudError, Throttled, NotAuthorized,
    NotFound, Cloud
)
import logging

log = logging.getLogger(__name__)
class Errors:
    """Convert any cloud error to our types"""
    
    # AWS errors we recognize
    AWS = {
        "Throttling": Throttled,
        "RequestLimitExceeded": Throttled,
        "UnauthorizedOperation": NotAuthorized,
        "NoSuchEntity": NotFound,
    }
    
    # Azure errors
    AZURE = {
        "ThrottledError": Throttled,
        "Throttled": Throttled,
        "AuthorizationFailed": NotAuthorized,
        "Forbidden": NotAuthorized,
        "NotFound": NotFound,
        "ResourceNotFound": NotFound,
    }
    
    # GCP errors
    GCP = {
        "RESOURCE_EXHAUSTED": Throttled,
        "PERMISSION_DENIED": NotAuthorized,
        "UNAUTHENTICATED": NotAuthorized,
        "NOT_FOUND": NotFound,
    }
    
    @staticmethod
    def aws(code: str, msg: str) -> CloudError:
        """Normalize AWS error"""
        cls = Errors.AWS.get(code, CloudError)
        return cls(msg, Cloud.AWS, code)
    
    @staticmethod
    def azure(code: str, msg: str) -> CloudError:
        """Normalize Azure error"""
        cls = Errors.AZURE.get(code, CloudError)
        return cls(msg, Cloud.AZURE, code)
    
    @staticmethod
    def gcp(code: str, msg: str) -> CloudError:
        """Normalize GCP error"""
        cls = Errors.GCP.get(code, CloudError)
        return cls(msg, Cloud.GCP, code)
    
    @staticmethod
    def convert(cloud: Cloud, code: str, msg: str) -> CloudError:
        """Convert any provider error"""
        if cloud == Cloud.AWS:
            return Errors.aws(code, msg)
        elif cloud == Cloud.AZURE:
            return Errors.azure(code, msg)
        elif cloud == Cloud.GCP:
            return Errors.gcp(code, msg)
        else:
            return CloudError(msg, cloud, code)
