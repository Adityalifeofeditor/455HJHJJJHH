import os
from os.path import basename, dirname, isfile, join


def __list_all_modules():
    """
    Dynamically list all modules in this directory to be imported.
    ⚡ Bolt optimization: Replaced glob.glob with os.listdir.
    glob is powerful but incurs more overhead. For a simple directory listing,
    os.listdir is significantly faster, giving a minor startup boost.
    """
    module_dir = dirname(__file__)
    all_files = os.listdir(module_dir)

    all_modules = [
        basename(f)[:-3]
        for f in all_files
        if isfile(join(module_dir, f))
        and f.endswith(".py")
        and not f.endswith("__init__.py")
    ]

    return all_modules


ALL_MODULES = sorted(__list_all_modules())
__all__ = ALL_MODULES + ["ALL_MODULES"]
