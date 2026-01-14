from setuptools import setup, find_packages


setup(
    name = "mylibrary",
    version = "2.0.0",
    description = "Utilitty math and string library",
    author = "Muneer bhat",
    packages = find_packages(),
    python_requires = ">=3.6",
    entry_points = {
        "console_scripts": [
           "mylibrary = mylibrary.cli:main"
        ]
    },
)