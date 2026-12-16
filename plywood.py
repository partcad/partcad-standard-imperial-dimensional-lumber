# A plywood panel, by its nominal thickness.
#
# 'width' (along X) and 'length' (along Y) are in inches, and so is the nominal
# 'thickness' (along Z); the actual thickness is 1/32 in. less, which is why the
# panel sold as "3/4 in." is labelled "23/32 in.". One corner is at the origin.
import cadquery as cq

width = 48
length = 48
thickness = 0.5
# Whether each face says how it was made (see the end of this file). Declared,
# and so on, from the PartCAD that reads it; off in any other.
finishes = False

real_width = width * 25.4
real_length = length * 25.4
real_thickness = (float(thickness) - 1.0 / 32.0) * 25.4

result = (
    cq.Workplane("XY")
    .box(real_width, real_length, real_thickness)
    .translate((real_width / 2.0, real_length / 2.0, real_thickness / 2.0))
)

# How each face was made, as //pub/std/manufacturing/material/wood names it:
# a sanded panel's two faces are sanded, and its four edges, where it was cut
# to size, are sawn.
#
# And which way the grain runs on each, as the angle on the face PartCAD's
# convention for a finish's lay measures ('lay', which the PartCAD that reads
# one puts beside this script): the face veneers' grain runs along the panel,
# +Y, and so does an edge along it; an edge across it, where the face veneers
# end, runs as its cross plies do, +X. An older PartCAD has no 'lay', and is
# told no direction. The faces are sanded at the finish's own default grit.
if finishes:
    WOOD = "//pub/std/manufacturing/material/wood:"
    try:
        import lay
    except ImportError:
        lay = None
    for face in result.val().Faces():
        normal = face.normalAt()
        broad = abs(normal.z) > 0.5
        name = "sanded" if broad else "sawn"
        if lay is None:
            set_cmf(face, finish=WOOD + name)
            continue
        grain = (1.0, 0.0, 0.0) if abs(normal.y) > 0.5 else (0.0, 1.0, 0.0)
        angle = lay.angle((normal.x, normal.y, normal.z), grain)
        set_cmf(face, finish="%s%s;direction=%g" % (WOOD, name, round(angle, 6)))

show_object(result)
