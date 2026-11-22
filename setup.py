from setuptools import find_packages, setup

hypen_e_dot='-e .'
def get_requirements():
    with open("requirements.txt","r") as file:
        requirements=file.readlines()

    requirements=[req.strip() for req in requirements]

    if hypen_e_dot in requirements:
        requirements.remove(hypen_e_dot)

    return requirements

setup(
name='mlproject',
version='0.0.1',
author='Yazat',
author_email='aggarwalyazat15@gmail.com',
packages=find_packages(),
install_requires=get_requirements()
)