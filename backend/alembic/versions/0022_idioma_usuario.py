"""Idioma del usuario para captura por voz y formato.

Se deduce del pais al crear la cuenta y se puede cambiar en Ajustes.
"""
import sqlalchemy as sa
from alembic import op

revision = "0022_idioma_usuario"
down_revision = "0021_user_sesiones"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column(
        "users",
        sa.Column("idioma", sa.String(5), nullable=False, server_default="es"),
    )
    # Backfill para cuentas existentes: el idioma sale del pais de origen.
    op.execute(
        """
        UPDATE users SET idioma = CASE pais
            WHEN 'US' THEN 'en'
            WHEN 'BR' THEN 'pt'
            ELSE 'es'
        END
        """
    )


def downgrade() -> None:
    op.drop_column("users", "idioma")
