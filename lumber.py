# Softwood dimensional lumber, by its nominal size.
#
# 'width' and 'height' are the nominal sizes in inches (a "2x4" is height 2,
# width 4) and 'length' is the length in inches, which is not dressed. What is
# modelled is the actual size, per ALSC PS 20: a nominal 1 in. is 3/4 in., 2 to
# 7 in. lose 1/2 in., and 8 in. and up lose 3/4 in.
#
# The width is along X, the length along Y and the height along Z, with one
# corner at the origin -- so a piece cut to length from a board is in that
# board's own coordinates.
import cadquery as cq

width = 4
height = 2
length = 120
# Whether each face says how it was made (see the end of this file). Declared,
# and so on, from the PartCAD that reads it; off in any other.
finishes = False


def actual(nominal):
    """The dressed size of a nominal dimension, in millimetres."""
    if nominal == 1:
        return (nominal - 0.25) * 25.4
    if nominal >= 8:
        return (nominal - 0.75) * 25.4
    return (nominal - 0.5) * 25.4


real_width = actual(width)
real_height = actual(height)
real_length = length * 25.4

result = (
    cq.Workplane("XY")
    .box(real_width, real_length, real_height)
    .translate((real_width / 2.0, real_length / 2.0, real_height / 2.0))
    # Milled lumber has its long edges eased.
    .edges("|Y")
    .fillet(3.2)
)

# How each face was made, as //pub/std/manufacturing/material/wood names it:
# lumber is sold surfaced on four sides, so its long faces - the four flat ones
# and the eased edges between them - are planed, and its two ends, where it was
# cut to length, are crosscut. So is every end of a piece cut from it.
#
# And which way the grain runs on each: along the board, +Y, as the angle on
# the face PartCAD's convention for a finish's lay measures ('lay', which the
# PartCAD that reads one puts beside this script) - 90 on every face along the
# board. The ends have none: the grain runs into them. An older PartCAD has no
# 'lay', and is told no direction.
if finishes:
    WOOD = "//pub/std/manufacturing/material/wood:"
    GRAIN = (0.0, 1.0, 0.0)
    try:
        import lay
    except ImportError:
        lay = None
    for face in result.val().Faces():
        normal = face.normalAt()
        if abs(normal.y) > 0.5:
            set_cmf(face, finish=WOOD + "crosscut")
        elif lay is None:
            set_cmf(face, finish=WOOD + "planed")
        else:
            angle = lay.angle((normal.x, normal.y, normal.z), GRAIN)
            set_cmf(face, finish="%splaned;direction=%g" % (WOOD, round(angle, 6)))

show_object(result)
