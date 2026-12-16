"""${message}

Revision ID: ${up_revision}
% if down_revision:
Revises: ${down_revision | comma,n}
% else:
Revises:
% endif
Create Date: ${create_date}

"""
<%!
import json

def fmt(value):
    if isinstance(value, str):
        return json.dumps(value)
    if isinstance(value, (tuple, list)):
        items = ", ".join(fmt(item) for item in value)
        if len(value) == 1:
            return f"({items},)"
        return f"({items})"
    return repr(value)
%>
from collections.abc import Sequence
% if imports or upgrades or downgrades:

import sqlalchemy as sa
from alembic import op
% if imports:
${imports}
% endif
% endif

revision: str = ${fmt(up_revision)}
down_revision: str | Sequence[str] | None = ${fmt(down_revision)}
branch_labels: str | Sequence[str] | None = ${fmt(branch_labels)}
depends_on: str | Sequence[str] | None = ${fmt(depends_on)}


def upgrade() -> None:
    """Upgrade schema."""
    ${upgrades if upgrades else "pass"}


def downgrade() -> None:
    """Downgrade schema."""
    ${downgrades if downgrades else "pass"}
