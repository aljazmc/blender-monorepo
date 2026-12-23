"""Tests an extension in Blender without installing it: registers it, runs
the universal tests of tests/, which every extension passes, then its own
tests of <extension>/tests/, and unregisters it. A test is a function
test_<what>(module, folder) of a file test_<what>.py.

    blender -b --factory-startup --python-exit-code 1 -P test.py -- <extension>"""

import importlib
import importlib.util
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))


def extension():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if not args:
        sys.exit("usage: blender -b -P test.py -- <extension>")
    name = args[0]
    if not os.path.isfile(os.path.join(ROOT, name, "blender_manifest.toml")):
        sys.exit(f"extension not found: {name}")
    sys.path.insert(0, ROOT)
    return importlib.import_module(name), os.path.join(ROOT, name)


def tests(folder):
    """The test functions of the test_*.py files of a folder, in order."""
    if not os.path.isdir(folder):
        return []
    found = []
    for file in sorted(os.listdir(folder)):
        if file.startswith("test_") and file.endswith(".py"):
            path = os.path.join(folder, file)
            spec = importlib.util.spec_from_file_location(file[:-3], path)
            test_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(test_module)
            found += [(f"{file}::{name}", getattr(test_module, name))
                      for name in vars(test_module)
                      if name.startswith("test_")]
    return found


module, folder = extension()
own = tests(os.path.join(folder, "tests"))
if not own:
    sys.exit(f"no test in {module.__name__}/tests/")
module.register()
try:
    for name, test in tests(os.path.join(ROOT, "tests")) + own:
        test(module, folder)
        print(f"  {name}: ok")
    print(f"{module.__name__}: ok")
finally:
    module.unregister()
