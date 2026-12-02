"""H to aa to 4 tau

Search for H -> aa -> 4 tau with two hadronic taus, looking for a peak in the ditau mass.
"""

import os

# Absolute path of this package: configs/, data/ and friends are found relative to it,
# so the analysis runs the same from a notebook, a script or a batch worker.
BASE_DIR = os.path.dirname(os.path.realpath(__file__))

# Name of the TTree that holds the events in the input files.
TREE_NAME = "Events"

# Run period of a sample whose config names none ("" for none). The periods are in
# configs/run_periods.yaml.
YEAR = "2024"

__version__ = "0.1.0"
