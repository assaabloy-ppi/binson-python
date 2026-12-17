import setuptools

with open("README.md", "r") as fh:
    long_description = fh.read()

setuptools.setup(
    name="binson-python",
    version="0.1.0",
    author="Simon Johansson",
    author_email="simon.johansson@assaabloy.com",
    description="A Python implementation of Binson",
    license="MIT",
    license_files=('LICENSE',),
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/assaabloy-ppi/binson-python",
    packages=setuptools.find_packages(exclude=['tests']),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
)
