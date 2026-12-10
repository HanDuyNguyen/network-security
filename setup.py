from setuptools import find_packages, setup


def get_requirements():

    with open("requirements.txt", "r") as f:
        requirements = f.readlines()

    requirments = [req.strip() for req in requirements]

    return requirments


setup(
    name="network_security_pkg",
    version='0.0.1',
    author='Han Nguyen',
    packages=find_packages(),
    install_requires=get_requirements()
)
