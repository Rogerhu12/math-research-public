# The two registered annuli have different measured areas and a short initial path spans a long terminal hard chord

[Run 47500118863, job 145612011885](https://github.com/Rogerhu12/math-research-public/actions/runs/47500118863/job/145612011885) recovered the initial and terminal rolling-center spheres and their two independent stored material position fields. It computed the area between the two original material circles by two formulas, differentiated the area along an actual support variation, and compared hard-label path lengths in both time directions. These tests use the same material circles through any interior re-registration. [Area formula](../results/R939-the-area-of-an-outer-rolling-surface-between-two-constant-center-heights-has-a-first-order-bulk-integral-and-two-hard-boundary-terms.md) · [Curvature correction for the initial surface](2026-12-05-47499083448-eighteen-intermediate-center-displacements-close-but-angular-curvature-and-one-initial-off-axis-bend-still-fail.md)

| Radial cells, angles, Gauss order | Initial area | Terminal area | Direct minus reduced area, initial | Direct minus reduced area, terminal |
|---|---:|---:|---:|---:|
| 36, 201, 4 | 6.8824063674 | 7.6728853586 | .00061462 | −.00297426 |
| 68, 389, 5 | 6.8824069365 | 7.6728809175 | .00021816 | .00033629 |
| 93, 673, 6 | 6.8824068303 | 7.6728811663 | .00001108 | −.00001762 |

Each area includes both curved donor portions between the original material boundary and the cut of constant center height. On the finest layout these two areas are $.283880229,.514053129$ initially and $.157226636,.046810423$ at the endpoint. The resulting ratio is $1.11485435$. For exact area values this ratio would require relative error at least $.11485435$ against the initial induced metric or at least $.0543084$ against any jointly chosen reference. These are quadrature results. No uniform bound for the omitted quadrature error was computed.

For the support variation $64x^3(1-x)^3(1+.2\cos4\phi)$ in normalized center height $x$, the analytic derivatives and centered differences were $1.99343121226070,1.99343121226046$ at the initial time and $1.96205174462693,1.96205174469577$ at the final time.

| Path source and target | Layout | Source path upper bound at reach $.36$ | Target chord | Target tangent cost | Lower distance divided by upper distance |
|---|---:|---:|---:|---:|---:|
| Initial to final | 1 | .891242 | 1.529981 | .028517 | 1.748681 |
| Initial to final | 2 | .900409 | 1.528154 | .027922 | 1.728188 |
| Final to initial | 1 | 1.246206 | 1.502253 | .042620 | 1.239660 |
| Final to initial | 2 | 1.245875 | 1.502382 | .042671 | 1.240135 |

The first witness pairs the two rims at the same material angle $1.56464150764$. The code saves its full source chain. For an edge of length $d<2r$ it charges $2r\arcsin(d/(2r))$ under the hypothesized reach bound. A target chord lower bound includes the necessary turns into the two actual endpoint tangent planes. The sharpest numerical ratio would require $\epsilon\ge .507132$ for a common metric with two relative bounds $1\pm\epsilon$ under this radius hypothesis. The graphs use stored finite positions and normals. There are no outward-rounded point boxes in this calculation. A separate hard-input theorem proves a registration obstruction at the task's actual reach-to-diameter ratio without using these graph data. [Width and length of the initial mirror](../results/R939-the-width-of-a-height-monotone-mirror-bounds-its-length-and-excludes-two-registered-spindle-endpoints-at-their-actual-reach-scale.md)

The new computation, including imports, took 28.259 seconds. Artifact 15924167445 contains 3,267 bytes, SHA-256 <code>c89bc5222d587aad9b2f969f4a65751e680941d6c9c8b63073e18b7e6f4e5057</code>. Entry blob <code>834600eeffd5731b09b1f69f846063f53f9eaf8c</code>, configuration SHA-256 <code>826f362e0cf3474059b163ad0032f0e3c8136054c9ccfa137ddfacbea12f864a</code>, trigger <code>877a768f3ebcfb1da21cc255a0f7b2cc1ddd4f16</code>, and summary SHA-256 <code>1675d777f3d50bad75bf9213c129809934a257203dedc4b1419ab76f128903a1</code>. [Source](../scripts/r939_compare_the_two_actual_medial_center_spheres_by_their_complete_registered_annular_areas_and_shortest_hard_label_chains.py)
