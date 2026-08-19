
---

### **setup.py**
```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from setuptools import setup, find_packages

setup(
    name='CELLAD_RAT',
    version='3.0',
    author='Senin İsmin',
    author_email='orrrrospu@cellad.com',
    description='CELLAD RAT - Professional Orrrrospu Edition',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    url='https://github.com/SENIN_USER/CELLAD_RAT',
    packages=find_packages(),
    install_requires=[
        'colorama',
        'cryptography',
        'flask',
        'requests',
        'pycryptodome'
    ],
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.8',
    entry_points={
        'console_scripts': [
            'cellad=main:main',
        ],
    },
)
