"""
BridgeX - The Bridge Between AI Reasoning and Real-World Execution
"""

__version__ = "1.0.0"
__author__ = "BridgeX Team"
__description__ = "Bridge the 96% trust gap between AI reasoning and real-world execution"

from .core.engine import BridgeXEngine
from .core.orchestrator import WorkflowOrchestrator
from .skills.marketplace import SkillMarketplace, SkillPackage, SkillMetadata
from .agents.manager import AgentManager, AgentDefinition
from .trust.verifier import TrustVerifier, VerificationResult
from .execution.runtime import ExecutionRuntime, ExecutionContext
from .connectors.manager import ConnectorManager, ConnectorConfig

__all__ = [
    # Core
    "BridgeXEngine",
    "WorkflowOrchestrator",
    
    # Skills
    "SkillMarketplace",
    "SkillPackage",
    "SkillMetadata",
    
    # Agents
    "AgentManager",
    "AgentDefinition",
    
    # Trust
    "TrustVerifier",
    "VerificationResult",
    
    # Execution
    "ExecutionRuntime",
    "ExecutionContext",
    
    # Connectors
    "ConnectorManager",
    "ConnectorConfig",
]