"""Configuración inicial segura. Falla con mensajes claros en lugar de KeyError o rutas relativas."""
import json
import os
import stat
from dataclasses import dataclass, field
from pathlib import Path

from . import ROOT


class ConfigError(RuntimeError):
    pass


@dataclass
class ProviderPolicy:
    enabled: bool = False
    daily_limit: int = 0
    authorized_by: str = ""


@dataclass
class Config:
    db_path: Path
    providers: dict = field(default_factory=dict)
    lease_seconds: int = 900


def db_path_from_env(env=None):
    env = os.environ if env is None else env
    raw = env.get("ART_BRIDGE_DB", "").strip()
    if not raw:
        raise ConfigError("ART_BRIDGE_DB no está definido: indicar una ruta absoluta a un archivo SQLite fuera del repositorio")
    path = Path(raw).expanduser()
    if not path.is_absolute():
        raise ConfigError(f"ART_BRIDGE_DB debe ser absoluta: {raw}")
    if path.exists() and path.is_dir():
        raise ConfigError(f"ART_BRIDGE_DB apunta a un directorio: {path}")
    if not path.parent.is_dir():
        raise ConfigError(f"No existe el directorio de ART_BRIDGE_DB: {path.parent}")
    try:
        path.resolve().relative_to(ROOT.resolve())
        raise ConfigError("ART_BRIDGE_DB está dentro del repositorio; guardarla fuera para no versionar originales ni registros")
    except ValueError:
        pass
    if path.exists():
        mode = stat.S_IMODE(path.stat().st_mode)
        if mode & 0o077:
            raise ConfigError(f"ART_BRIDGE_DB es legible por otros usuarios ({oct(mode)}); ejecutar chmod 600 {path}")
    return path


def providers_from_env(env=None):
    """ART_BRIDGE_PROVIDERS: JSON con las autorizaciones explícitas de proveedores automáticos.

    Sin este valor, solo funcionan los proveedores manuales. Ejemplo:
    {"mock": {"enabled": true, "daily_limit": 3, "authorized_by": "pruebas"}}
    """
    env = os.environ if env is None else env
    raw = env.get("ART_BRIDGE_PROVIDERS", "").strip()
    if not raw:
        return {}
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ConfigError(f"ART_BRIDGE_PROVIDERS no es JSON válido: {exc.msg}") from None
    out = {}
    for name, spec in data.items():
        policy = ProviderPolicy(**{k: spec[k] for k in ("enabled", "daily_limit", "authorized_by") if k in spec})
        if policy.enabled and (policy.daily_limit <= 0 or not policy.authorized_by.strip()):
            raise ConfigError(f"{name}: un proveedor automático exige daily_limit > 0 y authorized_by")
        out[name] = policy
    return out


def load(env=None):
    return Config(db_path=db_path_from_env(env), providers=providers_from_env(env))
