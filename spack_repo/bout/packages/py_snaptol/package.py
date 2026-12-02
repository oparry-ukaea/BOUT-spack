"""Spack recipe for the snaptol pytest plugin."""

from spack_repo.builtin.build_systems.python import PythonPackage
from spack.package import depends_on, license, version


class PySnaptol(PythonPackage):
    """A pytest plugin for snapshot testing with numerical tolerances."""

    homepage = "https://github.com/PlasmaFAIR/snaptol"
    git = "https://github.com/PlasmaFAIR/snaptol.git"

    license("MIT")

    version("0.1.1.dev2", commit="ef07a300c6242b8ce52a518532ab13fadc04278c")

    # Compatible Python versions
    depends_on("python@3.11:", type=("build", "run"))

    # Build dependencies
    # Setuptools 77 added support for SPDX license expressions in pyproject.toml.
    depends_on("py-setuptools@77:", type="build")
    depends_on("py-setuptools-scm@6.2:+toml", type="build")
    depends_on("py-wheel", type="build")

    # Runtime dependencies
    depends_on("py-numpy@2:", type=("build", "run"))
    depends_on("py-pytest@8.4.1:", type=("build", "run"))
