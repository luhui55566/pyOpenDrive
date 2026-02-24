# distutils: language=c++

from pyOpenDRIVE cimport RoadSignal

cdef class PyRoadSignal:
    def __cinit__(self, string road_id = "", string id = "", string name = "", double s0 = 0, double t0 = 0, bool is_dynamic = False, double zOffset = 0, double value = 0, double height = 0, double width = 0, double hOffset = 0, double pitch = 0, double roll = 0, string orientation = "", string country = "", string type = "", string subtype = "", string unit = "", string text = ""):
        if road_id != "":
            self.c_self = make_shared[RoadSignal](road_id, id, name, s0, t0, is_dynamic, zOffset, value, height, width, hOffset, pitch, roll, orientation, country, type, subtype, unit, text)

    @property
    def id(self):
        return self.unwrap().id

    @property
    def name(self):
        return self.unwrap().name

    @property
    def type(self):
        return self.unwrap().type

    @property
    def road_id(self):
        return self.unwrap().road_id

    @property
    def s0(self):
        return self.unwrap().s0

    @property
    def t0(self):
        return self.unwrap().t0

    @property
    def zOffset(self):
        return self.unwrap().zOffset

    @property
    def height(self):
        return self.unwrap().height

    @property
    def width(self):
        return self.unwrap().width

    @property
    def hOffset(self):
        return self.unwrap().hOffset

    @property
    def pitch(self):
        return self.unwrap().pitch

    @property
    def roll(self):
        return self.unwrap().roll

    @property
    def orientation(self):
        return self.unwrap().orientation

    @property
    def country(self):
        return self.unwrap().country

    @property
    def subtype(self):
        return self.unwrap().subtype

    @property
    def unit(self):
        return self.unwrap().unit

    @property
    def text(self):
        return self.unwrap().text

    @property
    def value(self):
        return self.unwrap().value

    @property
    def is_dynamic(self):
        return self.unwrap().is_dynamic