"""Setup configuration for options-tracker."""

from setuptools import setup, find_packages

with open('README.md', 'r', encoding='utf-8') as fh:
    long_description = fh.read()

setup(
    name='options-tracker',
    version='0.1.0',
    author='fjsanznieto',
    description='Track and search US market options with marketdata.app API',
    long_description=long_description,
    long_description_content_type='text/markdown',
    url='https://github.com/fjsanznieto/options-tracker',
    packages=find_packages(),
    classifiers=[
        'Development Status :: 3 - Alpha',
        'Intended Audience :: Financial and Insurance Industry',
        'Topic :: Office/Business :: Financial :: Investment',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
    ],
    python_requires='>=3.9',
    install_requires=[
        'requests==2.31.0',
        'python-dotenv==1.0.0',
        'flask==3.0.0',
        'pandas==2.1.1',
        'numpy==1.24.3',
        'aiohttp==3.9.0',
        'pydantic==2.5.0',
        'pytz==2023.3',
    ],
    extras_require={
        'dev': [
            'pytest==7.4.3',
            'pytest-cov==4.1.0',
            'pytest-asyncio==0.21.1',
            'flake8==6.1.0',
            'black==23.11.0',
            'isort==5.13.0',
            'mypy==1.7.0',
        ],
    },
)
