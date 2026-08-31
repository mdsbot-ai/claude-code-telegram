"""Claude-specific exceptions."""


class ClaudeError(Exception):
    """Base Claude error."""


class ClaudeTimeoutError(ClaudeError):
    """Operation timed out."""


class ClaudeProcessError(ClaudeError):
    """Process execution failed."""


class ClaudeParsingError(ClaudeError):
    """Failed to parse output."""


class ClaudeSessionError(ClaudeError):
    """Session management error."""


class ClaudeMCPError(ClaudeError):
    """MCP server connection or configuration error."""

    def __init__(self, message: str, server_name: str = None):
        super().__init__(message)
        self.server_name = server_name


class PersonaBootstrapError(ClaudeError):
    """Canonical standalone persona could not be loaded safely."""

    def __init__(self, code: str, source_relative_path: str):
        self.code = code
        self.source_relative_path = source_relative_path
        super().__init__(f"{code}: {source_relative_path}")
