from setuptools import setup, Extension
from Cython.Build import cythonize
import numpy

setup(
    name="pyOpenDRIVE",
    version="0.1.0",
    description="Python wrapper of libOpenDRIVE implemented via Cython",
    long_description="pyOpenDRIVE is a Python wrapper of libOpenDRIVE implemented via Cython. It provides parsing of OpenDRIVE files and generation of 3D models, targeting OpenDRIVE version 1.4.",
    author="pageldev",
    license="MIT",
    packages=["pyOpenDRIVE"],
    ext_modules=cythonize([
        Extension("pyOpenDRIVE.CubicSpline", ["pyOpenDRIVE/CubicSpline.pyx"], include_dirs=["pyOpenDRIVE/include", numpy.get_include()]),
        Extension("pyOpenDRIVE.Junction", ["pyOpenDRIVE/Junction.pyx"], include_dirs=["pyOpenDRIVE/include", numpy.get_include()]),
        Extension("pyOpenDRIVE.Lane", ["pyOpenDRIVE/Lane.pyx"], include_dirs=["pyOpenDRIVE/include", numpy.get_include()]),
        Extension("pyOpenDRIVE.LaneSection", ["pyOpenDRIVE/LaneSection.pyx"], include_dirs=["pyOpenDRIVE/include", numpy.get_include()]),
        Extension("pyOpenDRIVE.LaneValidityRecord", ["pyOpenDRIVE/LaneValidityRecord.pyx"], include_dirs=["pyOpenDRIVE/include", numpy.get_include()]),
        Extension("pyOpenDRIVE.Math", ["pyOpenDRIVE/Math.pyx"], include_dirs=["pyOpenDRIVE/include", numpy.get_include()]),
        Extension("pyOpenDRIVE.Mesh", ["pyOpenDRIVE/Mesh.pyx"], include_dirs=["pyOpenDRIVE/include", numpy.get_include()]),
        Extension("pyOpenDRIVE.OpenDriveMap", ["pyOpenDRIVE/OpenDriveMap.pyx"], include_dirs=["pyOpenDRIVE/include", numpy.get_include()]),
        Extension("pyOpenDRIVE.RefLine", ["pyOpenDRIVE/RefLine.pyx"], include_dirs=["pyOpenDRIVE/include", numpy.get_include()]),
        Extension("pyOpenDRIVE.Road", ["pyOpenDRIVE/Road.pyx"], include_dirs=["pyOpenDRIVE/include", numpy.get_include()]),
        Extension("pyOpenDRIVE.RoadMark", ["pyOpenDRIVE/RoadMark.pyx"], include_dirs=["pyOpenDRIVE/include", numpy.get_include()]),
        Extension("pyOpenDRIVE.RoadNetworkMesh", ["pyOpenDRIVE/RoadNetworkMesh.pyx"], include_dirs=["pyOpenDRIVE/include", numpy.get_include()]),
        Extension("pyOpenDRIVE.RoadObject", ["pyOpenDRIVE/RoadObject.pyx"], include_dirs=["pyOpenDRIVE/include", numpy.get_include()]),
        Extension("pyOpenDRIVE.RoadSignal", ["pyOpenDRIVE/RoadSignal.pyx"], include_dirs=["pyOpenDRIVE/include", numpy.get_include()]),
        Extension("pyOpenDRIVE.RoutingGraph", ["pyOpenDRIVE/RoutingGraph.pyx"], include_dirs=["pyOpenDRIVE/include", numpy.get_include()]),
        Extension("pyOpenDRIVE.XmlNode", ["pyOpenDRIVE/XmlNode.pyx"], include_dirs=["pyOpenDRIVE/include", numpy.get_include()]),
    ], language_level="3"),
    include_dirs=["pyOpenDRIVE/include", numpy.get_include()],
    install_requires=["numpy"],
    python_requires=">=3.7",
)