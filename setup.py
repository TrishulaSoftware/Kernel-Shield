from setuptools import setup
from Cython.Build import cythonize

setup(
    name="KernelShield",
    ext_modules=cythonize("vss_sentinel.py", compiler_directives={'language_level': "3"}),
    zip_safe=False,
)
