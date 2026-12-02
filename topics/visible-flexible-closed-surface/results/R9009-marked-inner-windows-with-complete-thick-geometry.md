# R9009. A closed finite-amplitude family with two inner-window markers, full material motion and a uniform normal tube

Use the 256-span finite third/sixth-harmonic closed torus carrying control SHA-256 `bf907effff343d74276e74c146cfea325de240a675f7303fdaa92d027fbe6411` at exact $q=9/20000$. Write its upper-shell horizontal coordinate as $X_{xy}(y,u)$ and its endpoint inner cylinder as $C_{\rm old}(u)=X_{xy}(0,u)$ in the complex plane. Below is an explicit new connected, closed $C^2$ family of marked physical embeddings with
$$\sup_h D_h<1.26201,\qquad \inf_h\operatorname{reach}>.1264,\qquad \delta_{\rm mat}>.06910>.05475\sup D_h,\qquad \delta_E>0.$$
Here the phase endpoints are $h=0,\pi/3$. The family still has a full metric discrepancy. The strict displacement and tube conclusions concern its actual finite positions.

## Two true windows on the new inner waist

Take $p=17/100$, $L=2\pi/3$, $a=2\pi/9$, $w=\pi/9$, $b=10^{-5}$. Extend $f$ with period $L$ from the interval $[0,L]$, setting $x=(u-L/2)/w$ and
$$ f(u)=x\exp(1-1/(1-x^2))\quad (|x|<1),\qquad f=0\quad (|x|\ge1).$$
Define $C'=ip\exp(iu+ibf(u))$, choosing its integration constant to give $C(u+L)=e^{iL}C(u)$. This is possible since the derivative transforms by that rotation and $e^{iL}-1\ne0$. The curve is closed, has constant speed $p$, and on $|u-kL|<a$ its formula is $C=e^{ikL}c+pe^{iu}$, where the real number
$$c=\frac{p}{2\sin(L/2)}\int_0^L\!\big[\cos(u-L/2+bf(u))-\cos(u-L/2)\big]du$$
uses the oddness of $f$ about the gap center. On $0<v=u-L/2<w$, $v+bf$ lies strictly between $v$ and $\pi/2$, so the integrand is negative. Restricting further to $w/4\le v\le w/2$, $f\ge e^{-1/3}/4>1/8$ and $\sin v\ge 2v/\pi\ge1/18$. The even integrand therefore gives $c<-p b/1728$. Numerically $c\approx-2.26667813016\,10^{-8}$. The constant speed, regular endpoint phase and exact circular-window formulas are used at every phase.

Put $t=\min(1,5y/2)$ and $\chi=1-10t^3+15t^4-6t^5$ on the upper shell. Set
$$Y_{xy}=X_{xy}+\chi(y)(C-C_{\rm old}),\qquad Y_z=X_z.$$
Use its reflection on the lower shell, keep the full original outer cylinder, and insert the exact new inner cylinder $(C(u),z)$ for $|z|\le.061$. The cutoff has zero first two derivatives at $0$ and $2/5$. This matches all four physical cylindrical seams to order two, including mixed derivatives. The new inner boundary has angular speed exactly $p$. The threefold rotations and reflection $u\mapsto-u$ of this unmarked surface follow from the periodic and odd choice of $f$.

## Recomputed unmarked tube

For $n=0,1,2$ an upper bound for the $n$-th derivative of $C-C_{\rm old}$ is
$$d_n+\sum_{j=1}^2\left[\frac{|a_j+t_j|}{2}(3j+1)^n+
\frac{|a_j-t_j|}{2}(3j-1)^n\right],\quad
(d_0,d_1,d_2)=(5pb,pb,13pb),$$
where $a_j,t_j$ are the actual $q^j$-scaled radial and azimuthal endpoint coefficients of the old displacement. The sum is its native-frame harmonic expansion in *world* frequencies $1\pm3j$. For the new curve, $|c|<2pb$ and $|C-pe^{iu}|<5pb$ follow by integrating its derivative on one sector. The angular derivative bound is $pb$. For the second derivative use $|f'|<12$: setting $T=1/(1-x^2)$ gives $T^2e^{1-T}\le4/e$ and $|(xe^{1-T})'|\le1+8/e<4$ in the scaled variable. Exact dyadic arithmetic on the fixed spline coefficients gives the respective bounds $13/100000$, $32/100000$, $1/1000$. The shell cutoff has $|\chi'|<5$ and $|\chi''|<37$. The latter follows by maximizing $|60t(1-t)(1-2t)|$ and rescaling by $(5/2)^2$.

Denote these three upper bounds by $d,s,v$. In the native frame each horizontal component of the six physical jet differences $Y-X,Y_y-X_y,Y_u-X_u,Y_{yy}-X_{yy},Y_{yu}-X_{yu},Y_{uu}-X_{uu}$ is contained in a symmetric interval of radius $d,5d,s,37d,5s,v$ respectively. The vertical differences are zero. The enclosures vanish for cells starting at or after $2/5$. The new tube calculation inserts these error intervals *before* forming normals and fundamental forms, and recomputes the entire oriented two-end [proof R472](R472-two-end-leaves-certify-the-full-normal-tube.md), including both cylindrical walls. At 96 angle and 2048 radial cells its two opposite end leaves again have zero failed sectional rectangle pairs; the strict determinant bounds for $I-sII$ are $.01886$ and $.002019$, the longitude Jacobian numerators exceed $.08243$ and $.001194$, and the normal at every possible height extremum has positive vertical component $>.9925$ when its radial component can vanish. The exact tested thresholds are $D<1.262$, reach $\ge.1265$ of this modified unmarked surface. The shell has $|Y_z|>.007$ and the outer cylinder native radial coordinate exceeds $.4$.

## Marked positions for all phases

Take $u_0=-5\pi/36$. With $j=0,1$, set
$$P_j(h)=e^{ijL}c+p\,e^{i(u_0+jL+h)},\qquad e_j(h)=e^{i(u_0+jL+h)},\qquad 0\le h\le\pi/3.$$
The centers are at height zero, and $e_j$ are horizontal directions. Use exponents $\beta_0=1/3,\beta_1=2/3$, support radius $W=1/250=.004$ and coefficient $\epsilon=10^{-9}$. In the two disjoint ambient balls around $P_j(h)$ use
$$T_h(P)=P+\epsilon\, e_j(h)\, t^{2+\beta_j}(1-t^2)^3,\qquad t=|P-P_j(h)|/W\le1,$$
and let $T_h$ be the identity elsewhere. Each support meets only its own exact circular cylinder window. Indeed the upper and lower shells have absolute height $>.007$, the outer cylinder has horizontal radius $>.4$, and the closest angular-window boundary is at angle distance at least $\pi/36$ from any center during the entire sweep. For any point with parameter outside that same window compare with the circle of radius $p$: its distance from the center is at least $2p\sin(\pi/72)-10pb>W$. The two marker centers differ by a rotation of $2\pi/3$ and so have separation $\sqrt3|P_0|>2W$. All patch supports are transported rigidly along their own circle. One may omit the final common postrotation, but for definiteness define the actual material maps by
$$F_h(y,u)=R_{-h}T_h\big(Y(y,u+h)\big)$$
on the shells and both cylinders in their own coordinates. Here $R$ rotates about the global vertical axis. Inside each marked material patch $F_h$ is a rigid motion of $F_0$. Its first fundamental form there is exactly time-independent. The two exponents give precisely two intrinsic-to-the-image losses of local second-derivative Hölder regularity, each at its center, with different critical exponents. In a tangent graph at that center the nonzero transverse leading term has order $2+\beta_j$; elsewhere the surface is locally $C^{2,1}$. The cutoff boundary is $C^{2,1}$. Any congruence between marked images must match the two centers by exponent, including orientation-reversing congruences.

The squared center distance is
$$|P_1(h)-P_0(h)|^2=3(c^2+p^2+2cp\cos(u_0+h)).$$
Since $c<0$ and $\cos(7\pi/36)<\cos(5\pi/36)$, these distances differ strictly between the two endpoints. The observed chord change is approximately $3.42174\,10^{-9}$. Thus no rigid motion matches the endpoint images. The full-Euclidean Hausdorff infimum is strictly positive: any sequence of motions with Hausdorff distance tending to zero on nonempty compact bounded sets has a bounded translation subsequence and compact orthogonal parts, giving a congruence in the limit. No numerical Hausdorff lower bound is inferred from the marked chord.

The ambient perturbation has $\|DT_h-I\|\le9\epsilon/W<3\,10^{-6}$ and $\|D^2(T_h-I)\|\le72\epsilon/W^2=.0045$ uniformly. These follow by product differentiation on $[0,1]$; the radial Hessian eigenvalues of the scalar bump are its second radial derivative and its first radial derivative divided by radius. The supports are disjoint. The elementary normal-ball bound for a global $C^2$ ambient map $I+H$ is
$$\operatorname{reach}((I+H)S)\ \ge\frac{r(1-a)^2}{1+a+br},\quad r=\operatorname{reach}_{\rm lower}(S),\quad a=\|DH\|<1,\quad b=\|D^2H\|.$$
Indeed Taylor's remainder contributes $b|x-y|^2/2$ in the target unit normal, the linear term contributes at most $(1+a)|x-y|^2/(2r)$ by the original tangent-ball inequality and the transformed normal, and the squared target chord is at least $(1-a)^2|x-y|^2$. With $r=.1265$ the resulting uniform bound exceeds $.1264$. The diameter increases by at most $2\epsilon$. The old outer waist, including the two centered equilateral material triples, is untouched throughout: its rigorous endpoint lower bound $2q|A(1)|>.06910$ survives.

## Reproduction and remaining metric condition

`inner_window_curve.py` evaluates all four real position patches including both time-dependent features; its evaluated line integrals are numerical, while the mathematical input is defined by the exact integrals above. `inner_window_control_bounds.py` audits the three derivative allowances against the exact finite control entries. Run `OPENBLAS_NUM_THREADS=1 python inner_window_tube.py` with `finite_window_tube_interval.py`, `finite_tube_sections.py`, the original R9008 interval module, and the 256-span physical field dependencies. The verified finite marked geometry supplies the tube, material, and image requirements together. The angular metric of the surrounding shell still varies with the phase. A future fixed-metric solve must retain both inner windows and their true positional jets or replace their image-change proof on the new physical input.

## Continuity and exact transfer threshold

Angular translation of the compact C² parameter surface depends continuously on phase in the spatial C² norm. Each compactly supported marker is a fixed C² profile transported by continuous translations and rotations, so its second derivatives vary uniformly continuously under the motion. Their composition gives the required C²-continuous family. The marker formula introduces no loss of this time continuity at its center or cutoff.

With the conservative rational a=3/1000000, b=9/2000 and r=253/2000, the displayed ambient-map tube inequality gives the exact lower number 252998482002277/2001144500000000, which is strictly greater than 316/2500=.1264. The diameter upper number 1.262+2·10⁻⁹ is strictly below 1.26201. The original exact triplet lower number remains above .06910. The proof does not use the floating 3.4·10⁻⁹ chord change to infer a quantitative Hausdorff bound; the noncongruence and positive Hausdorff infimum follow from the strict integral sign and compactness.

## Frozen sources

All sources below are adjacent to the unchanged [R9008](R9008-finite-resonant-torus-own-normal-tube.md) dependencies in `Astra-visible-flex-fdae9923-20261202/resonant-torus/`.

| Source | SHA-256 |
|---|---|
| `inner_window_curve.py` | `1ebd1c20ed4f440aedde1af04e9cb30f145d3eaf88be10602ec1bd067d583d7e` |
| `inner_window_control_bounds.py` | `a5ed443aa5c03547633213adf08faae37cdcc9c61887967ed9b487034712183e` |
| `finite_window_tube_interval.py` | `e87c5dabcee762acf4a20aba664905efe12c07e607e1aef19e49e69ec953424d` |
| `inner_window_tube.py` | `f603700d273626d909aae5dca1b284c1de2d39fcef4c760148b1b1d0aeb7ea78` |
