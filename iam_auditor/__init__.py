"""IAM policy analyzer that detects overly permissive roles, unused permissions, and privilege escalation paths"""

from .core import IamAuditor

__all__ = ["IamAuditor"]
__version__ = "1.0.0"
