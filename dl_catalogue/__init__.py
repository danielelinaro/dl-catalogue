"""
DL Glia Package

NMODL assets of Daniele Linaro

Glia asset bundle. If the Glia Asset Manager (`nmodl-glia`) is installed, the NMODL assets
in this package will automatically be available in your Glia library for use in the Arbor
and NEURON brain simulation engines.
"""

from pathlib import Path
from glia import Package, Mod

__version__ = "0.9.0"
package = Package(
    "dl_catalogue",
    Path(__file__).resolve().parent,
    mods=[Mod("mods/xtra__0.mod", "xtra")],
)
