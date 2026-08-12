from setuptools import setup, find_packages

setup(
    name='madys',
    version='2.1.1-dev',
    packages=find_packages(),
    install_requires=[
        'numpy', 'scipy', 'astropy', 'pandas', 'matplotlib',
        'astroquery<=0.4.7', 'h5py', 'lxml', 'scikit-image',
    ],
)
