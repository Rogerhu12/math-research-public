# A thick sphere motion with five constant integrals

One continuous motion of a closed sphere keeps its enclosed surface area, integrated mean curvature and the lengths of all three complete reflection circles exactly constant. The same motion has initial diameter \(D_0<2.989383255\), two-sided reach \(R>.299191547\), and both marked displacement lower bounds above .89706823 at the terminal time. Its initial and terminal enclosed volumes differ by more than .0000143839. An equivariant material registration fixes the area density everywhere and every entry of the metric along all twelve mirror arcs. A separate registration supplies a whole-sphere static metric with relative error below .051. The full one-ppm metric condition on the eight open faces remains open.

## The true horizontal circumference

Use the degree-eighteen T18 motion throughout. The two vertical perimeters, area and integrated mean curvature come from the directed integrals at the 55 physical clocks \(j\pi/108,\ 0\le j\le54\), with reflection giving the exchanged second half. For the horizontal mirror let \(s\) be original waist arclength, \(v=|\partial_s X_\theta|\), and \(P_0=\int ds\). Its integrated quadratic speed gives
\[
 Q_z-P_0=\tfrac12\int(v^2-1)\,ds,\qquad
 0\le Q_z-P_z=\tfrac12\int(v-1)^2\,ds<1.171170\,10^{-6}.
\]
The upper bound uses the original whole-tensor window of 610 ppm. Integration of the 19 actual physical tangent fields on 2048 angular nodes, with the analytic strip error included, encloses the 37 real cosine coefficients of \(Q_z-P_0\). The true period starts at \(6.2910756765558966\). The quadrature bound on each matrix entry is below \(3.836\,10^{-28}\). The native job ran the T18 position archive and the actual registered waist tangent. [Waist integration, job 150835810068](https://github.com/Rogerhu12/math-research-public/actions/runs/49037508661) · [Directed input balls](../computations/20261212-physical-t18-moment-and-meridian-intervals-for-the-five-integral-calibration.json) · [Original physical motion](R940-one-polynomial-thick-sphere-motion-with-the-whole-material-and-time-error-below-610-ppm.md)

## All times and all five quantities on one surface

Write \(a=(M,P_x,P_y,P_z)\). A positive similarity \(d\), a signed parallel \(u_0\), and three mirror half-widths \(u_x,u_y,u_z\) give the four linear quantities \(d a+Bu\) and area \(d^2A+2d a\cdot u+u^TBu\), where
\[
 B=\begin{pmatrix}4\pi&2\pi&2\pi&2\pi\\2\pi&0&4&4\\2\pi&4&0&4\\2\pi&4&4&0\end{pmatrix}.
\]
Put \(b=B^{-1}a,\ J=A-a\cdot b\). The unique positive root and continuous changes of the four controls are \(d=\sqrt{J(0)/J(t)}\) and \(\Delta u=b(0)-d b(t)\). They prescribe the same final integral values at all times. [Five-quantity identities](R940-a-physical-change-on-six-planar-vertices-and-twelve-cylindrical-edges-gives-a-common-flat-neighborhood-throughout-a-closed-thick-motion.md#one-square-root-matches-all-five-complete-sphere-quantities)

The time proof covers 4096 intervals in the common angular clock. Each actual primitive is centered on that interval before computing its first derivatives in all five scalar inputs. For \(f=d(s+m b_i(t))-m b_i(0)\), those derivatives are \(f_A=-d(s+m b_i(t))/(2J)\) and \(f_{a_j}=-2b_j(t) f_A+md (B^{-1})_{ij}\). This directly bounds the signed radius changes and the three width changes. The four previously enclosed primitives retain their reconstruction errors. The true waist adds at most .000003093331 per time cell, including its own quadratic-speed error. The computed windows are
\[
 .3397539456 < J(0)<.3399918401,\qquad .99771943048<d<1.00109008483 .
\]

| Physical quantity before adding the initial control | Lower | Upper |
|---|---:|---:|
| \(.30075d+\Delta u_0\) | .30039155705 | .30154341119 |
| \(.302d-\Delta u_0\) | .30020465036 | .30281558880 |
| \(\Delta u_x\) | −.00076006195 | .00103839995 |
| \(\Delta u_y\) | −.00073804414 | .00106633429 |
| \(\Delta u_z\) | −.00140087857 | .00263287930 |

Take initial parallel \(-.0012\) and initial widths \((.000764,.000764,.001404)\). Every width remains positive. The two signed radius bounds, with the initial parallel included and a \(10^{-8}\) allowance for smooth equivariant preparation, give \(R>.299191547\). The initial diameter is at most the old bound plus twice the Euclidean norm of the width vector and twice the signed parallel, with the preparation allowance. The result is \(D_0<2.989383255\) and \(R-D_0/10>.000253221\). Finite strict bounds persist under arbitrarily small smoothing of the physical movie before solving the five scalar equations. Recompute its true scalar controls by the same positive root. This gives a spatially smooth, time-continuous family with exact prescribed quantities. [Interval evaluator with the complete physical data](../scripts/r940_price_the_five_integral_calibration_on_correlated_physical_time_intervals.js) · [Signed original tube and mirror preparation](R940-a-closed-thick-sphere-movie-holds-area-total-mean-curvature-and-both-vertical-mirror-perimeters-exactly.md)

## Terminal labels and volume on the new closed body

The quarter-turn exchange gives \(d(1)=1,\ \Delta u_0(1)=0\) and equal horizontal widths at the two endpoints. If \(p=(P_x(1)-P_x(0))/4\), the two vertical widths change by \(p,-p\). The directed physical initial lengths give \(-.000188/4<p<-.000012/4\). Thus each signed terminal mark retains a displacement above \(.89711523-.000047=.89706823\), with slack in the displayed bound from the true original marks. This exceeds \(.3D_0\) by more than .00025325.

The two initial widths are equal. After exchange their difference from the rotated initial pair has magnitude \(|p|\). The difference of the two original meridian section areas exceeds 2.2569, and the signed parallel changes it by at most \(.0012(.000188)\). The exact mirror insertion volume formula therefore gives an absolute volume difference greater than
\[
 (|p|-10^{-9})\bigl[2(2.2569-.0012(.000188))
 -4(3+.0024)(|p|+.001404)-8(.001404)|p|\bigr]>.0000143839
\]
using the retained physical interval for \(p\). The common area is below 24 by the initial area formula. If two rigidly aligned images have Hausdorff distance \(h<R\), the signed-distance inclusions and Steiner formula bound their volume difference by \(24h(1+h/R)+4\pi h^3/3\). Hence the terminal unmarked distance exceeds \(5.99\,10^{-7}\) in world units. [Terminal three-insertion volume formula](R940-a-closed-thick-sphere-movie-holds-area-total-mean-curvature-and-both-vertical-mirror-perimeters-exactly.md#both-terminal-marked-motions-and-an-actual-volume-gap)

## Full mirror tensors and the whole-sphere estimate

The three mirror circumferences now stay constant simultaneously. Their commuting reflections exchange each circle's four arcs. Equivariant transport fixes the common area density, followed by area-preserving edge arclength adjustments. At every intersection the two prescribed positive speeds have product one after density transport. Orthogonality at each mirror and equality of the determinant then give equality of both diagonal tensor entries along the whole circle. The off-diagonal entries vanish by reflection. The six axial labels stay fixed. Compactness gives, for every positive tolerance including one ppm, one open material neighborhood of the three entire circles on which that tolerance holds for every time. [Three-mirror area and arclength registration](R940-three-equal-area-material-forms-give-the-exact-static-metric-error-for-all-times.md#exact-area-on-the-sphere-and-the-full-metric-on-all-twelve-mirror-arcs)

On the collar registration the actual signed parallel has magnitude below .001887. With \(h=.45<\pi R/2\), the three Fermi insertions and their inverses stretch lengths by at most
\(\prod_i(1+u_i/h)<1.01714\), since their respective upper bounds are .001803, .001831 and .004037 (the product bound uses the unrounded table). Including the original static tensor and the similarity-plus-parallel gives length factors between .97444 and 1.02495 relative to the original static metric, before arbitrarily small smoothing. The midpoint of their squared factors is a single static scalar rescaling, giving relative error below .051. This global estimate uses the collar material map. The registration that fixes the entire area density and the three entire mirror tensors carries the same tube, axial marks and unmarked discrepancy.

The waist artifact has ID 16646117751 and SHA-256 `2d7265a04584a45b82c23de0e9df2fc788b2f2d2d969b18e85017e998b02a22e`. Running the linked interval evaluator without arguments reads the preserved directed inputs and prints all control bounds.

The two independent readers separately compared the complete logged waist object against the stored period, slack and all 37 coefficients, then ran all 4096 intervals from the stored 55 physical records. Both recovered the displayed bounds, including the initial diameter 2.9893832543912393, the radius lower bound .2991915470537598 and the volume separation .0000143839049942. They reused the earlier validated two-dimensional quadratures.
