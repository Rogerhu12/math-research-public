# Five entire spheres at 3.65 ppm after a third strict decrease on one unchanged metric

**Proved.** Keep all five times and exactly the same central metric as in the [5.38 ppm result](./R940-five-spheres-at-5-38-ppm-by-two-sided-projection-with-a-second-strict-decrease-of-the-supremum.md). The sixth layer gives on the entire material sphere at each of these times
$$
             (1-.00000365)g<G_i<(1+.00000365)g,\qquad
             \operatorname{reach}F_i\ge .298654,\quad D_0<2.986228 .
$$
The true peak errors $E_j$ over the five complete spheres after $j$ layers, measured in ppm, now satisfy
$$
    3.20106415<E_6<3.65<4.76586511<E_5<5.38
                   <6.66786<E_4<7.48<8.47424<E_2<9.6 .
$$
The lower and upper bounds above are about the actual suprema on the continuous material domain. Three successive strict reductions have been shown with **the same** comparison metric. The new five-pose candidate still exceeds one ppm and filling the time gaps requires additional work.

## Sixth field

Use [the curvature-constrained two-sided solver](https://github.com/Rogerhu12/math-research-public/blob/a279a3c1a59c83657329a6d8b4b43f3d93023ecc/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/a279a3c1a59c83657329a6d8b4b43f3d93023ecc/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48965834012, archive 16613791629 SHA-256 d2151ff42f094d37068e43cbae3f5c242b8b4c414d05e2a55e63a63da1b38639, local-0.npz SHA-256 c6b31afcca687604b5dda68769ffd0e876d3db96f408309398e4b6fbcaf6683a. The inputs are pivot-1.npz and the five-level file of the preceding proof. The first five levels are copied from that file. The solver inserts a sixth field with 168 angular spans per quadrant, 143 meridional spans and 71,541 free coordinates on each of the two independent noncentral poses. It assigns updates only to those two blocks and explicitly checks all entries of the middle block are zero before saving. Use the exact stored dyadics in the same physical units and signed-cubic convention as before. Thus spatial $C^2$, all polar jets and symmetry extensions follow as in the preceding proof, with no change to the actual central embedding.

## Enclosure and witnesses

Use [the six-field checker and point evaluations](https://github.com/Rogerhu12/math-research-public/blob/00eda73a4b5ad4f7ef565fa0103fedec76bde72a/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/00eda73a4b5ad4f7ef565fa0103fedec76bde72a/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48970622926, archive 16618480166 SHA-256 362a6a68949dd3d211c069ae9c9ba05326a196e2fdfb9ac819318cc15c6ddfe8, disks.json SHA-256 4bec6b9b55ed8b6cc19162bd2c5691f60e2c1a57d9710b5badbb6810ce25e45e. Use 2,520 equal angular panels per quadrant resolving every span of the six levels $40,72,84,120,140,168$. The order-13 angular enclosure uses the odd-order primitive rule. Use the common refinement of all radial knots and separate exact radial re-expression of each cubic field. The checker divides by the common multiplier before testing, as in the preceding proof. At all points the same two signed definiteness tests use $.00000365W$ with the same central Gram $W$. The separate initial radius bound remains $1.493114$ and the full height, polar, cylinder, area and both focal tests use the same $.298654$. All 2,520 angular panels completed with **4,818,156** accepted leaves, maximum additional angular depth three, maximum radial depth eight and no remaining cells. Hence the same two-sided tube argument applies, with $5(.298654)>1.493114$.

In addition compute the two relative eigenvalues at exact labels by evaluating the angular enclosures and radial Bernstein rows before taking the trace and determinant. For pose 0 the following are the largest eigenvalue minus one, in ppm, to within $10^{-10}$.

| $v$ | $\phi$ | five levels | six levels |
|--:|--:|--:|--:|
| .01642052307692308 | 1.5511203811565473 | 4.76586511291 | 3.05053711508 |
| .17150495384615383 | .594024341906842 | 2.67451293653 | 3.20106415522 |

The first row proves the needed five-level lower bound. The second proves the six-level lower bound and also exhibits a label where the error increased. This distinction is relevant to the next refinement. The other lower bounds were proved for the linked four- and two-level inputs.

The sixth-layer initial intercepts in actual units are $1.37877349519206971539$ and $.48232197657139922114$ to within $10^{-20}$. Their gap exceeds $.89645151862066>.6(1.493114)$, so the opposite labels still give the marked bound at the quarter-exchanged final pose. Strict bounds persist on sufficiently short physical chord portions. The piecewise cubic corrections do not change the nonalgebraic parent-oval argument of the five-sphere construction for positive unmarked displacement on an incoming punctured segment. This concerns just small pieces of physical chords, with no assertion on the complete intervening time intervals.