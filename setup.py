from setuptools import setup, find_packages
setup(
    name='mypackage',
    version='0.1',
    packages=find_packages(exclude=['tests']),
    lincense='MIT',
    description='EDSA example python package',
    long_description=open('README.md').read(),
    author='Steve Addey',
    author_email='addeysteve@gmail.com',
    url='https://github.com/Steve0993/mypackage',
    install_requires=['numpy']
)
