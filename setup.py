# setup.py
from setuptools import setup

setup(
    name                = "text2ipa",
    version             = "0.1.0",
    py_modules          = ["main", "transcriber", "isle_dictionary"],
    install_requires    = [
        "pysle",                                                                                                        # add any other dependencies from your requirements.txt
    ],
    entry_points={
        "console_scripts": [
            "text2ipa=main:main",                                                                                       # adjust if your main function has a different name
        ],
    },
)
