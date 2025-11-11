from setuptools import setup, find_packages

setup (
    author="Emiliano Balaguer",
    description="A package of tools for Exploratory Data Analysis",
    name="EDAtools",
    version="0.1.0",
    packages=find_packages(include=["EDAtools", "EDAtools.*"]),
    install_requires=['pandas','numpy','scikit-learn','matplotlib','seaborn']
)