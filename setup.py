from setuptools import setup
from setuptools.command.build_py import build_py
class BuildCLI(build_py):
    def find_modules(self):
        return [('', 'flutter_turbo', 'flutter-turbo')]
setup(name='flutter-turbo', version='3.0.0', description='Flutter developer toolkit', python_requires='>=3.9', py_modules=['flutter_turbo'], cmdclass={'build_py':BuildCLI}, entry_points={'console_scripts':['flutter-turbo=flutter_turbo:cli_entry']})
