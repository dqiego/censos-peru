"""censos-peru: Microdatos y documentacion de todos los censos del Peru."""

__version__ = "0.1.0"

from censos_peru import catalog, download, clean, export, harmonize

__all__ = ["catalog", "download", "clean", "export", "harmonize"]
