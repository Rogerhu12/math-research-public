"""A two-branch S4 resonant meridian datum, evaluated by torus_mode.Mode2.

The final value is the vertical radius. The two leading cosine coefficients
are high-accuracy approximations to simultaneous Dirichlet roots, rather
than a validated enclosure of an exact root.
"""
import numpy as np
from torus_mode import Mode2, tighten

COSINE_COEFFICIENTS = (
    0.64888900896911550,
    0.18126416055204170,
    -0.031844560648946439,
    0.14537369766333927,
    0.062558001385696907,
    0.086128797275570226,
    0.014758790418906240,
    0.037040114640347295,
    -0.023355646910410574,
    0.0041914018359354389,
    -0.024670557113270288,
    -0.0075909163532127746,
    -0.014405642915295858,
    -0.0077245291334092176,
    -0.0054664279366788190,
    -0.0054867993389886502,
    -0.00095994996213694334,
    -0.0029852445676092653,
    0.0023854252786392706,
    -0.0010548908367773826,
    0.0036127953045515249,
    0.00095604541722724189,
    0.0024727029586159412,
    0.0010911339152242202,
    0.00094124831701661229,
    0.000060450211672399429,
    0.000019824519712423381,
    -0.00095824675822223776,
    -0.00012599047787313752,
    -0.0010337034446200846,
    -0.00047926037737167006,
    -0.00047935267129045850,
    -0.00070287645323823542,
    -0.000072347626718256044,
    -0.00062819169491769148,
    0.00013629131377418123,
    -0.00029287777947661409,
    0.00010981641132517683,
    -0.000045549902106070671,
    0.000069731369986499676,
)
VERTICAL_RADIUS = 1.7886967163791840

def parameters(refine=False):
    values = np.array((*COSINE_COEFFICIENTS, VERTICAL_RADIUS))
    return tighten(values) if refine else values

def world_and_mode(s, q, mode=None):
    s, q = np.broadcast_arrays(np.asarray(s, dtype=float), np.asarray(q, dtype=float))
    v = parameters() if mode is None else mode.v
    if mode is None:
        mode = Mode2(v)
    harmonics = np.arange(1, len(v))
    radius = 1 + np.cos(s[..., None] * harmonics) @ v[:-1]
    position = np.stack((radius*np.cos(q), radius*np.sin(q), v[-1]*np.sin(s)), axis=-1)
    return position, mode.cartesian(s, q)

if __name__ == "__main__":
    mode = Mode2(parameters())
    print("outer and inner normalized return:", mode.residual())
