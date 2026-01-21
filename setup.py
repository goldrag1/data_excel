from setuptools import setup, find_packages

with open("requirements.txt") as f:
	install_requires = f.read().strip().split("\n")

# get version from __version__ variable in data_excel/__init__.py
from data_excel import __version__ as version

setup(
	name="data_excel",
	version=version,
	description="Data Excel",
	author="User",
	author_email="user@example.com",
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=install_requires
)
