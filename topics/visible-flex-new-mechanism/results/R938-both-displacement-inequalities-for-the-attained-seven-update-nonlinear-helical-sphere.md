# Both displacement inequalities for the attained seven-update nonlinear helical sphere

Consider the fixed initial helical material and the changed final Cartesian field with SHA-256 `8524f46509403972b3bc4fc7fcc6d49cd6542df067b0c5e153c820de3504af5c` from run `46638419678`. The displacement with material labels, minimized over both rigid handednesses and translations, exceeds three tenths of the full initial diameter. The rigid Hausdorff distance between the two unlabelled complete images is at least $1/524288$. The proof applies to this particular final position, including its complete terminal affine and localized position fields.

The outward whole initial diameter bound is $D_0\le431093894299819/448600744132608$. The two material labels `[0,1,.111111111111111,-.777777777777778]` and `[0,-1,-.176470588235294,-.764705882352941]` have an absolute change of material chord length whose half is at least $10584669401058973/36028797018963968$. This exceeds $3D_0/10$ by direct rational comparison. The bound applies to every rigid registration because moving both endpoints of a chord by at most $d$ changes its length by at most $2d$.

For the unlabelled images, the exact interval calculation enclosed the full finite initial position within $\epsilon_0=3771/9007199254740992$ of the thick ideal helical sphere, using the same material point. The transfer used eleven longitudinal knots and all eighty positive weights of the actual finite primitive. Its upper error bounds on velocity, integrated primitive and the absolute moment sum were respectively $223/9007199254740992$, $1211/36028797018963968$ and $151/36028797018963968$. The comparison ideal sphere for these binary design constants has reach at least $r=101/1000$. This argument only uses the initial positional transfer. It does not establish that the finite initial reference inherits the same reach.

Take the true changed terminal label `[2,-1,.529411764705882,-.764705882352941]`. Use its three terminal chords to `[1,-1,.529411764705882,-.647058823529412]`, `[2,-1,.529411764705882,-.756893382352941]`, and `[2,-1,.527458639705882,-.764705882352941]`. If a rigid copy of the initial image were within $\delta=1/524288$, the corresponding ideal copy would be within $e=\delta+\epsilon_0$. Points on it corresponding to the source and each of the three targets may be chosen independently. Their chords differ from the terminal chords by at most $2e$. The source on the ideal surface has a unit normal $n$, and the two tangent balls there yield $|n\cdot d|\le |d|^2/(2r)$ for every ideal chord $d$ from that source.

For each terminal chord let $v_i$ be the rational center of its interval enclosure, $a_i$ an upper bound for its Euclidean interval error, and $b_i$ an upper bound on its length. The three necessary centered slabs are therefore
\[
 |n\cdot v_i|\le a_i+2e+(b_i+2e)^2/(2r).
\]
The rows $v_i$ are rationally independent. The exact comparison enumerated all eight vertices of this three-slab parallelepiped. The maximum squared length was
\[
  \frac{212942604986373394823891023259177322099452470802331766426557431335380781698173927728707393480896086789822050866627467695364436358472903153925885024263229688736538350677}{256118823179376816712433952107740551080883558542665649584639414264102991993135289812677117059008711235881106108995426824590402792503701993843834009153806913447716192256} < 104/125 <1 .
\]
This excludes any unit normal. The argument covers every relative rigid pose, including reflections, without assigning material labels to the matching initial points. The separate certificate at the **received** terminal position gave $1/8192$; only the recomputed $1/524288$ applies to the changed terminal field here.

The public calculation used job `142610919029` on main `c20a8c953ad40db7dde2fcba6b359c1a50cd561f` and finished at 12:12:22 UTC on 2026-12-01. It retained seven working steps from thirteen visits and sixty candidates, with 1,999,076,211,526 ns of new exclusive scientific cost. Official artifact `15486282053`, 472,327 bytes, SHA-256 `da1eef8dd435403e4bcc0ef80d8fb3ea2195295316c4040c5f9841363d705509`. The full stored position change was used in both final comparisons.

| Finite observable at the sufficient radius .097 | Restored two-update path | Final seven-update path | Final physical time |
|---|---:|---:|---:|
| Maximum relative Gram error | 1.1082122319184409 | 1.0821097527617232 | 1 |
| Maximum absolute principal curvature times .097 | 1.894785671242733 | 1.876178605541957 | .6759880935999854 |
| Maximum ordered normal-ball ratio | 1.8936316969881035 | 1.8078421272499852 | .8041557731456866 |
| Minimum relative Gram eigenvalue | .2705382243837009 | .26704972400988564 | .9808459172451962 |

The Gram peak moved to `[2,1,-.764705882352941,-.294117647058824]`, the curvature peak to `[2,-1,.746705882352941,-.294117647058824]`, and the positive ordered-ball peak to the pair `[1,1,-.764705882352941,-.194470588235294]`, `[1,1,-.773705882352941,-.185470588235294]`. These observations still exceed the common-metric and rolling-ball thresholds. The strictly positive image-gap evidence uses a terminal constellation that is incompatible with the ideal initial reach at this tolerance. Later physical corrections may remove that constellation; their image gap must be re-established.
