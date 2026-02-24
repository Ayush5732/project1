from setuptools import find_packages,setup
from typing import List

def get_requirments(file_path:str)->List[str]:
    '''Return a list of requirments '''
    requirments = []
    with open(file_path) as file_obj: 
        requirments = file_obj.readlines()
        requirments = [i.replace("\n","") for i in requirments ]

        if '-e .' in requirments:
            requirments.remove('-e .')
    return requirments
    

setup(
    name = 'Mlproject',
    version = '0.0.1',
    author='ayush',
    author_email='ayush97choudhary@gmail.com',
    packages= find_packages(),
    install_requires = get_requirments('req.txt')
)
