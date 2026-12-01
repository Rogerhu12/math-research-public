# R442. A closed geodesic support bound at two retained waist inlets

No complete closed embedded \(C^2\) continuation of either of the two specified pairs of waist bands at their original \(v=0.54\) cuts can have reach at least one tenth of its initial diameter. For the R440 field the necessary product of maximum absolute principal curvature and complete diameter exceeds **10.04288366**. For the independent 40-mode field the same product exceeds **10.01476825**. Each obstruction already holds at the initial phase and allows the entire complementary surface to move.

## 1. Width forced beyond the two inlet points

Write \(D\) for the diameter of the prospective complete initial surface and \(K\) for its supremum of absolute principal curvatures. At two retained points \(p_+,p_-\) choose unit normals \(n_+,n_-\). For every unit spatial vector \(e\),

\[
 KD\ \ge\ K e\cdot(p_+-p_-)+2-|e\cdot n_+|-|e\cdot n_-|.
\]

Indeed, at \(p_+\) start a unit-speed geodesic in the direction of the tangent projection of \(e\). Its initial projection on \(e\) is \(a=\sqrt{1-(e\cdot n_+)^2}\). The ambient acceleration is normal and has norm at most \(K\). During the interval from zero to \(\arcsin(a)/K\), the angle of its velocity with \(e\) increases by at most \(Ks\). Integration gives a gain in projected distance of at least \((1-\sqrt{1-a^2})/K=(1-|e\cdot n_+|)/K\). For zero tangent projection the interval has length zero. Apply the same argument to \(-e\) at \(p_-\). The width in direction \(e\) bounds the distance between the two resulting supporting levels from below and is at most \(D\). Geodesics exist for the required time on the compact surface without boundary. Continuous Christoffel symbols suffice for existence and the proof uses any such geodesic. All applications below have \(K>0\).

For opposite points \(p,-p\) with parallel tangent planes choose one unit normal \(n\). Suppose a separate retained curvature witness gives \(K\ge k>0\), with \(kp\cdot n>1\) and \(k|p|^2>p\cdot n\). Set \(e=(kp-n)/|kp-n|\). The first condition gives \(e\cdot n>0\) and the second gives \(e\cdot p>0\). The preceding inequality yields

\[
                 KD\ge 2+2|kp-n|.
\]

A simpler bound uses the actual outward meridian tangent of positive radial projection \(a\) at \(p\) and the opposite tangent at \(-p\). Its velocity projection for time \(s\) is at least \(a-Ks\). Integrating to \(a/K\) at both points gives \(KD\ge 2K|p|+a^2\). These estimates only use the two retained positions, their tangent planes, and a retained lower bound on curvature. The focal bound for a closed embedded surface of reach \(r\) gives \(rK\le1\). Thus \(r/D\ge0.1\) requires \(KD\le10\).


### A two-point test for an arbitrary pair of retained tangent planes

Take any retained points \(P,Q\), choose unit normals \(n,m\), and set \(Z=[-n,n]+[-m,m]\). The support function of this central parallelogram is \(h_Z(e)=|n\cdot e|+|m\cdot e|\). The first inequality gives the general estimate
\[
       KD\ge 2+\operatorname{dist}\bigl(k(P-Q),Z\bigr)
       \qquad(0\le k\le K).
\]
For \(x=k(P-Q)\notin Z\), let \(z\) be its closest point in \(Z\) and put \(e=(x-z)/|x-z|\). The nearest-point variational inequality gives \(e\cdot z=h_Z(e)\), whence \(e\cdot x-h_Z(e)=|x-z|>0\). In particular \(e\cdot(P-Q)>0\), so replacing \(k\) by \(K\) preserves the bound. If \(x\in Z\) and \(k>0\), a unit vector orthogonal to \(\operatorname{span}\{n,m\}\) gives zero for both terms. For \(k=0\) take the sign of this perpendicular vector giving \(e\cdot(P-Q)\ge0\). This handles parallel normals and tangentially unrelated, non-antipodal points. A numerical box projection can select \(e\). A rigorous application can certify the original scalar support inequality in that fixed direction.

## 2. The R440 finite Hermite field

The array SHA-256 is `bee1c044cb35078b57ba952377308f6a259f870e02d08288ad357f6e359ba8fa`. Its first cut is the exact binary64 radius \(607985949695017/1125899906842624\). At angular argument \(41(2\pi)/512\) the actual first and second forms in material direction `(-.7419292804367071, .013757656617010517)` give \(k\ge2.6329240130031093\) with the recorded binary64 lower endpoint. The certificate selects this direction by floating-point eigendecomposition and then reevaluates its literal Rayleigh quotient by outward intervals. On the opposite pair belonging to argument \(127(2\pi)/512\) it encloses \(|p|\) between 1.8914217665999 and 1.8914217666007, \(p\cdot n\) between 1.8284053425642 and 1.8284053425675, and the outgoing meridian projection between .2559712863268 and .2559712863276. Directed evaluation of the optimized support expression gives \(KD>10.04288366\). The two meridians alone give \(KD>10.02657080\).

Keeping the identical coefficients and removing only the innermost original radial element still gives \(KD>10.02026164\) at the new cut \(2441192262300561/4503599627370496\). At the next knot the recorded lower bound falls below ten. This last lower bound leaves the completion question open there.

The directed consumer is `scripts/3f95_r262_d2_planar_band_complete_extension.py` at commit `26b2d449101c4b5adcfd58bb0243d7b1a735e342`, source SHA-256 `b64136afce557bc7ad243eed9b3b89d8939afde43b692f78582d556b03e58fcf`. Run `46576027274`, job `142398596026`, regenerated the original field, checked the signed witnesses and produced receipt SHA-256 `9440a078596d57f8baddfbfcbc47c8be4108416783f5a29e61c46f10a5e847ff`.

## 3. The independent 40-mode inlet

The field uses the four amplitudes `(.29073, .20, -.01435, .00008)`, 96 source angles and 224 radial intervals down to binary64 `.54`. At every knot it retains modes 0 through 40 of each of the three Cartesian position, first-radial-derivative and second-radial-derivative arrays. The resulting 83,025 little-endian doubles have SHA-256 `0794feadba4ff5329b44aac1698a2b74bee83e206838422fbf2ca7a612591f1e`.

At the angular point with cosine \(24/25\) and sine \(7/25\), the pure meridian normal curvature has absolute value greater than \(262/100\). The opposite point pair used for the width is at angles \(\pi/2\) on the first cut and \(3\pi/2\) on its centrally inverted partner. There \(|p|>18962/10000\) and \(a>2805/10000\). Every coefficient is lifted to its exact binary rational. Integer complex multiplication supplies the angular harmonics at the given rational unit vectors. The consumer squares the curvature, radius and tangent inequalities only after checking the signs and nonzero denominators. Thus

\[
 KD>2\frac{262}{100}\frac{18962}{10000}
        +\left(\frac{2805}{10000}\right)^2
   =\frac{1001476825}{100000000},
 \qquad \frac{r}{D}<\frac{100000000}{1001476825}.
\]

Run `node scripts/3f95_short_waist_closed_geodesic_support.cjs` in the topic directory. The frozen consumer is commit `ec65402c1548bceaf83e2fd807827d3e233c6ef2`. The 216-element restriction of these same 224 radial polynomials is a distinct inlet with its own endpoint and array SHA-256 `9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e`.

The two finite bands have boundary, where a geodesic can end. Their existing small metric-error bounds are compatible with this obstruction. A new inlet, a changed curvature witness, or a change of the retained positions or tangent planes defines a different physical completion problem for the same R395 material metric.
