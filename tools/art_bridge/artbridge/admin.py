"""Operaciones reservadas al operador humano (no expuestas por MCP).

python -m artbridge.admin verify-audit
python -m artbridge.admin rearm <proveedor>     # tras revisar un RESOURCE_EXHAUSTED
"""
import sys

from . import config as cfg
from .providers import today
from .store import Store


def main(argv):
    store = Store(str(cfg.db_path_from_env()))
    if argv[:1] == ["verify-audit"]:
        print(store.verify_audit())
    elif argv[:1] == ["rearm"] and len(argv) == 2:
        with store.tx() as db:
            db.execute("UPDATE quota SET halted=0, halted_reason=NULL WHERE provider=? AND day=?", (argv[1], today()))
            store.audit(db, "operador", "rearm", None, {"provider": argv[1]})
        print("rearmado", argv[1])
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
