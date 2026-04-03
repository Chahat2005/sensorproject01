# setuptools is a Python package that helps with packaging Python projects. It provides a  way to specify the dependencies and metadata of a project, making it easier to distribute and install.
from setuptools import setup, find_packages
from typing import List

HYPEN_E_DOT='-e.'
def get_requirements(file_path: str) -> List[str]:
    requirements=[]
    with open(file_path) as file_obj:
        requirements=file_obj.readlines()
        requirements=[req.replace("\n","") for req in requirements]

    if HYPEN_E_DOT in requirements:
        requirements.remove(HYPEN_E_DOT)
    return requirements



setup(
    name='Fault_detection',
    version='0.0.1',
    author='Chahat',
    author_email='chahatv679@gmail.com',
    install_requirements=get_requirements('requirements.txt'),
    packages=find_packages()

)