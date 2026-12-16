# //pub/std/imperial/dimensional-lumber

Dimensional lumber and plywood in imperial units

The standard (US) sizes of softwood dimensional lumber and plywood, as
parametric parts.

A piece of lumber is named by its **nominal** size ("2x4"): the size of the
rough-sawn board before it is dried and planed. What is sold is smaller, by
the amounts ALSC PS 20 gives -- a nominal 1 in. is 3/4 in. actual, 2 to 7
in. lose 1/2 in., and 8 in. and up lose 3/4 in. -- so a 2x4 is 1-1/2 x
3-1/2 in. and a 2x8 is 1-1/2 x 7-1/4 in. The length is not dressed: an 8 ft.
board is 96 in. long. Plywood is named by its nominal thickness and is 1/32
in. thinner than that.

The size parameters are the nominal sizes; the geometry is the actual one.
Each part also takes a `tolerance`: how precisely it is made, in
millimetres -- 1.6 (1/16 in.) for lumber and 0.8 (1/32 in.) for plywood by
default, which is what a saw cuts either to and what a part cut from it has
to be made to.

| Part      | Parameters                                                         | Frame                                                           |
|-----------|--------------------------------------------------------------------|-----------------------------------------------------------------|
| `lumber`  | `width`, `height` (nominal, in.), `length` (in.), `tolerance` (mm) | width along X, length along Y, height along Z; eased long edges |
| `plywood` | `width`, `length` (in.), `thickness` (nominal, in.), `tolerance` (mm) | width along X, length along Y, thickness along Z             |

Both have a corner at the origin, so a piece cut to length from a longer
board is in the coordinates of the board it came from.

## Ports

Both parts implement `cuboid`: the box they fill, at their actual size, with
a port at every corner and at the middle of every edge, on each face that
meets there -- 48 in all. A port's +Z is the inward normal of its face, so
two ports mate where two faces touch.

A port is named by its face and then by where on that face it is: `z1-x0-y0`
is on the top face (Z at its largest), at the corner it shares with the
X = 0 and Y = 0 faces; `z1-x0` is on the top face, at the middle of its edge
with the X = 0 face. At a corner, X and Y run along the two edges into the
face; at the middle of an edge, X points into the face and Y runs along the
edge. So:

* two corners mate with their faces flush, in the same quadrant (a board
  butted against another, flush with its end and its face);
* a corner and the middle of an edge mate with the two edges in line;
* two middles of edges mate with the edges crossed at right angles.

The long edges of `lumber` are eased, so a corner is where two faces would
meet.

## Where a screw goes in

A connection to a port can say where on the face it is made, with two
parameters of `cuboid` that it sets in `toParams`, in millimetres:

* `fromEdge`: how far the connection is moved along the port's X. At the
  middle of an edge, X points into the face, so this is how far in from
  that edge, along the line down the middle of the face;
* `drive`: how far the connection is moved into the material.

Together with the middle of an edge, they say where a screw or a nail goes
into the middle of a face: that far in from the edge, and that deep. The
`//pub/furniture/workspace/basic` desk stands its aprons on edge with
their X = 0 face up, and drives its screws into the middle of the end of
each apron, 1 to 4-1/2 in. down from that face: from `y0-x0`, the middle of
the edge the end (Y = 0) shares with the X = 0 face:

```yaml
- part: //pub/svc/commerce/homedepot:screws/sdws22600db
  connect:
    name: apron
    to: //pub/std/imperial/dimensional-lumber:cuboid
    toPort: y0-x0
    toParams: { fromEdge: 25.4, drive: 63.5 }
    withPort: tip
    interferes: leg-1   # driven through the leg on its way in
```

A connection's `toParams` are read in the frame the two ports meet in, which
has this port turned round to face the other, so `fromEdge` is declared
along that frame's Y (the port's own X) and `drive` along its -Z (the
port's own +Z, into the material).

```shell
pc render -t png --with-ports -p width=4 -p height=2 -p length=24 //pub/std/imperial/dimensional-lumber:lumber
```


## Usage
```shell
pc inspect -p width=4 -p height=2 -p length=96 //pub/std/imperial/dimensional-lumber:lumber
pc inspect -p thickness=0.75 //pub/std/imperial/dimensional-lumber:plywood
```

From another package, as an instance of a standard size:

```yaml
parts:
  stud:
    type: enrich
    source: //pub/std/imperial/dimensional-lumber:lumber
    with:
      width: 4
      height: 2
      length: 92.625
```

## What it is made of

Both parts take a `material`: the softwood the board or the panel is, one
of the species //pub/std/manufacturing/material/wood catalogues. It is
what the part is drawn in, what it weighs, and what a simulation of it
reads. The options are the species groups lumber is graded and sold in:

| Part      | `material`, in `//pub/std/manufacturing/material/wood`                     |
|-----------|----------------------------------------------------------------------------|
| `lumber`  | `douglas-fir-larch`, `hem-fir`, `spruce-pine-fir`, `southern-yellow-pine`, `redwood`, `western-red-cedar`, `ponderosa-pine`, `eastern-white-pine` |
| `plywood` | `southern-yellow-pine-plywood`, `douglas-fir-plywood`                      |

It has no default. A standard size is softwood of no species in
particular until something says which; a store's product does (see
Products, below), and so does a part cut from one:

```yaml
parts:
  stud:
    type: enrich
    source: //pub/std/imperial/dimensional-lumber:lumber
    with:
      width: 4
      height: 2
      length: 92.625
      material: //pub/std/manufacturing/material/wood:spruce-pine-fir
```

(PartCAD 0.10.23 and later; an older one shows both parts without it.)

Each face says how it was made, too, as a finish of the same catalogue: a
board's four long faces and the eased edges between them are `planed`, as
surfaced (S4S) lumber is sold, and its two ends `crosscut` - which is what
the ends of a piece cut from it are as well; a panel's two faces are
`sanded` and its edges `sawn`. `finishes: false` leaves them unsaid.
(PartCAD 0.10.43 and later.)

And each says which way the grain runs on it, as the finish's `direction`:
along a board, and along a panel's face veneers. The catalogue lists how
each species grips in each finish, along the grain and across it, so a
face grips as it was made - a planed face at 0.17 along the grain and
0.20 across it, a crosscut end at 0.30 every way - in a simulation whose
engine applies friction face by face and along a direction, as Gazebo's
does. Any other gives a piece less, and says so. (PartCAD 0.10.100 and later.)

## Products

The sizes stores stock are declared once, as the standard sizes they are and
nobody's product, in the package
[`//pub/std/imperial/dimensional-lumber/stock`](stock/partcad.yaml):
`lumber/2x4x8`, `lumber/2x4x12`, `lumber/2x4x20`, `lumber/2x6x8`,
`lumber/4x4x8` and `plywood/3-4x4x8`. A store publishes what it sells as an
alias of one of them with its own `vendor` and `sku`, and with the wood it
is (`with: {material: ...}`), as
[`//pub/svc/commerce/homedepot`](https://github.com/partcad/svc-commerce-homedepot)
and [`//pub/svc/commerce/lowes`](https://github.com/partcad/svc-commerce-lowes)
do.

A part cut to length names the size as its stock, not a store's product, and
is bought from whichever store its package lists under `suppliers:` sells
that size. Since the stores say which wood each product is, the stock names
the wood as well, and only a store selling that size *in that wood* has it
-- which is how the
[`//pub/furniture/workspace/basic`](https://github.com/partcad/partcad-furniture-basic)
desk is bought from either store:

```yaml
manufacturing:
  method: subtractive
  source: "//pub/std/imperial/dimensional-lumber/stock:lumber/4x4x8;material=//pub/std/manufacturing/material/wood:douglas-fir-larch"
  cut:
    cuts:
      - along: +Y
        length: $length in
```


## Parts

### lumber
<table><tr>
<td valign=top><a href="lumber.py"><img src="././lumber.svg" alt="lumber" style="width: auto; height: auto; max-width: 200px; max-height: 200px;"></a></td>
<td valign=top>Softwood dimensional lumber, by its nominal size</td>
<td valign=top>Parameters:<br/><ul>
<li>width: <ul>
<li>1</li><li>2</li><li>3</li><li><b>4</b></li>
<li>5</li><li>6</li><li>8</li><li>10</li><li>12</li></ul>
</li>
<li>height: <ul>
<li>1</li><li><b>2</b></li>
<li>3</li><li>4</li><li>5</li><li>6</li><li>8</li><li>10</li><li>12</li></ul>
</li>
<li>length: 120</li>
<li>tolerance: 1.6</li>
<li>material: <ul>
<li>//pub/std/manufacturing/material/wood:douglas-fir-larch</li><li>//pub/std/manufacturing/material/wood:hem-fir</li><li>//pub/std/manufacturing/material/wood:spruce-pine-fir</li><li>//pub/std/manufacturing/material/wood:southern-yellow-pine</li><li>//pub/std/manufacturing/material/wood:redwood</li><li>//pub/std/manufacturing/material/wood:western-red-cedar</li><li>//pub/std/manufacturing/material/wood:ponderosa-pine</li><li>//pub/std/manufacturing/material/wood:eastern-white-pine</li></ul>
</li>
<li>finishes: True</li>
</ul>
</td>
</tr></table>

### plywood
<table><tr>
<td valign=top><a href="plywood.py"><img src="././plywood.svg" alt="plywood" style="width: auto; height: auto; max-width: 200px; max-height: 200px;"></a></td>
<td valign=top>A plywood panel, by its nominal thickness</td>
<td valign=top>Parameters:<br/><ul>
<li>width: 48</li>
<li>length: 48</li>
<li>thickness: 0.5</li>
<li>tolerance: 0.8</li>
<li>material: <ul>
<li>//pub/std/manufacturing/material/wood:southern-yellow-pine-plywood</li><li>//pub/std/manufacturing/material/wood:douglas-fir-plywood</li></ul>
</li>
<li>finishes: True</li>
</ul>
</td>
</tr></table>

<br/><br/>

*Generated by [PartCAD](https://partcad.org/)*
