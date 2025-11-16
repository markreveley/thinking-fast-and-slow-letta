"""Setup configuration for Multi-Agent Cognitive System"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="thinking-fast-and-slow-letta",
    version="0.1.0",
    author="Multi-Agent Cognitive System",
    description="A Letta-inspired multi-agent system implementing System 1 (fast) and System 2 (slow) thinking with evolutionary learning",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/markreveley/thinking-fast-and-slow-letta",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        # Minimal dependencies - uses Python stdlib
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "black>=22.0.0",
            "flake8>=4.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "agentic-system=main:main",
        ],
    },
)
