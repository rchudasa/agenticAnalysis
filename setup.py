"""Packaging, so that the analysis can be installed with ``pip install -e .``"""

import setuptools

setuptools.setup(
    name="agenticanalysis",
    version="0.1.0",
    description="H to aa to 4 tau",
    author="",
    packages=setuptools.find_packages(include=["agenticanalysis", "agenticanalysis.*"]),
    package_data={
        "agenticanalysis": [
            "configs/*.yaml",
            "configs/samples/*.yaml",
            "data/*",
        ],
    },
    include_package_data=True,
    python_requires=">=3.9",
)
