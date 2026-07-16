"""
setup.py
---------
Ye file dikhati hai ke agar hum is project ko PyPI par publish karna
chahein to kaise setup karte hain. (Submission ke liye actual publish
karna zaroori nahi, ye bas topic "Publishing on PyPI" cover karne ke
liye hai.)

PyPI par publish karne ke steps (reference ke liye):
    python setup.py sdist bdist_wheel
    pip install twine
    twine upload dist/*
"""

from setuptools import setup, find_packages

setup(
    name="library-management-system",
    version="1.0.0",
    description="A simple Library Management System demonstrating OOP, SQLite, and JSON in Python",
    author="Your Name",
    packages=find_packages(),
    python_requires=">=3.8",
)
