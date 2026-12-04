# Re-export the registry for convenient 'from harness tools import registry'.

from harness.tools.registry import registry

# Import each tool module for its side effects
# (the @tool decorators run on import).

# Add new tool category? Add its import here.
from harness.tools import filesystem

from harness.tools import git

from harness.tools import bash

from harness.tools import web_search

from harness.rag import recall  # noqa: F401 — imported for side effects

from harness.planning import update_plan

from harness.subagents import spawn_subagent
