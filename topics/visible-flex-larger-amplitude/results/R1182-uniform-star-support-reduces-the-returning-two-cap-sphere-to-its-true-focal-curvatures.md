# R1182. A uniform support margin reduces the complete signed normal tube of the two returning caps to its local principal curvatures

Use the finite three-lobe material sphere of R1176 and the single returning field of R1180, with all its marked meridians and both complete, movable graph caps. Let $o(t)$ be the midpoint of the physical neutral axis. For the entire phase interval and **all** material points, including the four flat-sector ends and the two pole disks, the unit outward normal of the zero-cap-amplitude member satisfies
$$
                      (F-o)\cdot N>.94.                                      \tag{1}
$$
Consequently the nonlocal part of the signed-tube problem up to radius $.93$ is paid analytically. A loss of the tube at or below this radius requires a real focal curvature. This holds on the same material and phase interval also for each sufficiently small fixed positive cap amplitude. The remaining principal-curvature inequality is an honest two-variable spatial inequality with a third phase variable. We give its exact tensors and a full-domain interval calculation for it. No sampled curvature maximum, completed machine enclosure, value of a safe positive cap amplitude, or solution of the missing two metric equations is assumed.

## 1. A signed-tube criterion for a closed sphere

Suppose $F:S^2\to\mathbb R^3$ is a regular embedded $C^2$ sphere, $N$ is its outward normal, $o$ is fixed, $r>0$, and
$$
 (F-o)\cdot N>r,\qquad r\max_i|\kappa_i|<1.                                  \tag{2}
$$
For $|\ell|\le r$ the two-dimensional differential of $F_\ell=F+\ell N$ has positive relative orientation and full rank. Its tangent plane is still $N^\perp$, since the two eigenfactors of its differential relative to $dF$ are $1\pm\ell\kappa_i$ with a common sign convention. Also $(F_\ell-o)\cdot N>0$. Radial projection about $o$ thus gives a local $C^1$ diffeomorphism from $S^2$ to the unit sphere at every $\ell$. Its image is open and closed. A proper local diffeomorphism onto the sphere is a covering, and a connected covering of the simply connected sphere has one sheet. Write $F_\ell-o=\rho_\ell(\omega)\omega$ using this inverse. Differentiate at fixed $\omega$ and dot with the physical normal there. All terms tangent to the varying parameter point drop out, leaving
$$
                  \partial_\ell\rho_\ell=1/(\omega\cdot N)>0.
$$
This proves injection even between *different* offsets. Every nearest point to the original smooth compact surface at distance less than $r$ yields such a signed normal, so the reach is at least $r$. In particular if the support exceeds $r_0$ everywhere then, at scales smaller than $r_0$, the only possible obstruction is a principal curvature of magnitude at least the reciprocal radius. Equality at a threshold where only weak inequalities are known follows from below. Conversely reach is bounded above by the reciprocal of any nonzero absolute principal curvature. For instance the two local normal-ball inequalities of radius $R$ give $2R|(Q-P)\cdot N(P)|\le |Q-P|^2$ on any normal neighborhood admitted by the reach. Taylor expansion along a principal direction gives $R|\kappa|\le1$. The signed normal ball inequalities for $R<\operatorname{reach}$ follow by continuing each nearest normal segment up to $R$ in the unique-projection neighborhood.

This criterion controls every pair of material points at once, including pairs on different caps or separated by a sector edge. Positive support on its own does not bound principal curvature. The proof below pays the support in (2) independently of any curvature computation.

## 2. Actual level, signs and transformed normal

The initial sphere is the zero level of
$$
 G(X)+J(Y)+h(z)-.98,\quad G=L((|X|-1.04)_+),\
 J=L((|Y|-.08)_+),\quad h=M((|z|-2.9)_+)+p(z).
$$
Here $Q$ is the constant-extended quintic easing $10v^3-15v^4+6v^5$ on $[0,1]$, $L''(v)=Q(v/.01)$ with $L(0)=L'(0)=0$, $M(v)=L(v)-L(v-1)$. For $v\ge.01$,
$L'(v)=v-.005$ and $2L(v)=(v-.005)^2+.0001/28$. The three consecutive waist lobes occupying $[-2.8,2.8]$ have lengths $4b$ with $b=.25,.90,.25$, and the four successive signs of $p''$ on each lobe are $+,-,-,+$, multiplying $.15Q(v/.01)Q((b-v)/.01)$ with local variable $v\in[0,b]$. Integration starts at zero value and slope. Each four-cell lobe returns to zero value and slope by symmetry. Its maximum is $.15b(b-.01)$, peak absolute slope $.15(b-.01)$. Thus $0\le p\le.12015$, $|p'|\le.1335$, and on the outside two lobes $|p'|\le.036$. These profiles and the initial sphere stay fixed throughout.

Write $f=.08+L^{-1}(.98-h)$, $s=Y/f$, $\tau=t^2$, $\Theta=.34\tau$. In the active belt $|z|\le3.89$ we have
$$
 f=.085+\sqrt{1.96-2h-.0001/28},\qquad f'=-h'/J'(f).
$$
Use $\phi=\Theta$ on $|z|\le2.80$, $\phi=0$ on $|z|\ge3.89$; on the intervening interval its derivative in $|z|$ is minus the product of the two quintic end-easings of widths $.05$ times $\Theta/1.04$. With $U=(\sin\phi,\cos\phi)$, $E=(\cos\phi,-\sin\phi)$ in world $(y,z)$, use exactly the R1180 field
$$
 \gamma'=U,\quad W'=f'E,\quad D=W/f,\quad F=Xe_x+\gamma+YD,\quad o=\gamma(0).
                                                                            \tag{3}
$$
The lower straight end has $\gamma=ze_z$, $W=f e_y$. At the upper straight end $W=f e_y$ also, because $f'$ is odd and $E$ even. Beyond either end the formula continues by the actual cap translation. $W,D$ are even and $I=\gamma-o$ is odd. The two half-spheres are interchanged by $(X,Y,z)\mapsto(X,-Y,-z)$ and the same spatial half-turn about the line $o+\mathbb R e_x$. It suffices to examine $z\ge0$ with both signs of $Y$ retained.

Put $d_E=D\cdot E$, $d_U=D\cdot U$, $c=sf'$, $B=d_E-cd_U$. The three physical columns relative to $(X,Y,z)$ are $e_x,D,U+c(E-D)$. The area-free normal covector pulled from the true level, in the orthonormal axes $(e_x,E,U)$, has components
$$
 n_x=G',\quad
 n_E=((1-cd_U)J'-d_Uh')/B,\quad
 n_U=(d_Eh'-c(1-d_E)J')/B,\qquad
 n_E=(J'-d_U n_U)/d_E.                                                     \tag{4}
$$
Indeed $n\cdot D=J'$ and $n\cdot[U+c(E-D)]=h'$. The determinant $B$ is positive. For completeness the total variation of $f$ on the lower half before any given point is $<.58$, its downward variation $<.099$, and $f>1.02$ on the belt. These follow from the lower shoulder increase less than $.47$, the alternating small outer depth bounded by $2(.009)/1.31$, and the central half-depth bounded by $.12015/1.31$. In $D=e_y+f^{-1}\int f'(E(v)-e_y)\,dv$, testing against the current $E,U$ gives $.908<d_E<1.034$, $|d_U|<.368$, since the $E$ component of the integrand has magnitude at most $1-\cos(.34)$, and the $U$ component on the lower half has one nonpositive sign and magnitude at most $2\sin(.17)$. Upper estimates follow by the symmetry. In particular $B>.908-1.07(.368)>.51$ on the actual material belt where $|s|\le1$. Formula (4) is the true outward covector, and $N=n/|n|$.

Write $q=\sqrt{G'^2+J'^2}$, $I_E=I\cdot E$, $I_U=I\cdot U$. The unnormalized support is
$$
 S=n\cdot(F-o)=G'X+J'Y+n_E I_E+n_U I_U.                                    \tag{5}
$$
Here $L'(v)\le v$, so $G'X+J'Y\ge q^2+1.04|G'|+.08|J'|\ge q^2+.08q$. The inequality also applies on flat parts. For either soft primitive $P=L$, $0\le 2P-P'^2\le.0001$. Its derivative is $2P'(1-P'')\ge0$ until the end of the easing and is then zero. Thus $1.96-2h-.0002\le q^2\le1.96-2h$.

## 3. Through the waist and its slope reversals

For $0\le z\le2.8$, $I=zU_\Theta$, $q>1.31$ and $|f'|<.103$. On this interval $d_E/B<1.045$, by bounding $|cd_U/d_E|$ by $.103(.368)/.908$. Also $|(1-d_E)J'/B|<.151$ by $|J'|\le1.4$ and $B>.908-.103(.368)$. Hence
$$
 |n_U|\le1.045|p'|+.151|f'|<.156.
$$
The two outside small lobes and the central half-lobe separately give $|zp'|<.241$, $|zf'|<.184$. Thus $|z n_U|<.281$. From (4),
$$
 |n|\le\sqrt{[(q+.369(.156))/.907]^2+.156^2}<1.103q+.074.
$$
The first inequality uses $d_E>.907$ to dominate both horizontal components. For the second one may use $\sqrt{x^2+a^2}\le x+a^2/(2x)$ and $q>1.31$. Meanwhile $S\ge q^2+.08q-.281$. At $q=1.31$ this already exceeds $.94(1.103q+.074)$, and the difference increases thereafter. This estimate includes the joins of all finite lobes and the full height of the central constant-clock section.

## 4. Upper turning shoulder with both signs of the transverse label

Let $2.80\le z\le3.89$, $v=(z-2.90)_+$, $0\le v\le.99$. In this range $(v-.01)_+\le h'\le v$ and
$$
 1.96-v^2-.0002\le q^2\le1.96-(v-.01)_+^2,\qquad
 q_f=J'(f)\ge\sqrt{1.96-v^2-.0002}.
$$
A stronger relation used below is $q^2+h'^2\le1.96$, since here $h=M(v)=L(v)$ and $L'^2\le2L$. On the corresponding lower half-shoulder the entire history of $W$ has $f'\ge0$. Thus $D$ is a convex combination of vectors $E_{\phi(w)}$ for $0\le\phi(w)\le\phi(z)$, counting the initial end weight at zero angle. We have
$$
 \cos\phi\le d_E\le1,\qquad 0\le d_U\le\sin\phi,\qquad |D|\le1.
$$
On the upper shoulder, $cJ'\le0$. Formula (4) gives
$$
 n_U\ge h'/(1+|f'|\tan\phi),\qquad
 |n_U|\le[h'+|f'|(1-\cos\phi)q/\cos\phi]/(1-|f'|\tan\phi).
$$
Each use of the second inequality below has positive denominator. Set $\alpha=\Theta-\phi$. For $w\in[0,z]$ the angle $\phi(w)-\phi(z)$ lies in $[0,\alpha]$, so
$$
 0\le I_E\le z\sin\alpha,\qquad I_U\ge z\cos\alpha,\qquad
 I_U-(d_U/d_E)I_E\ge z\cos\Theta/\cos\phi.
$$
Using the last formula of (4) and the lower bound on $n_U$ gives
$$
 n_E I_E+n_U I_U\ge z\left[
  {.942 h'\over1+|f'|\tan\phi}-{q\sin\alpha\over\cos\phi}\right].              \tag{6}
$$
We used $\cos(.34)>.942$ and dropped a factor $\sec\phi\ge1$ only on the nonnegative term. Also $\sin\alpha\le\min(.334,.327(v+.10))$. Where $v>0$, $\phi\le .34(.99-v)/1.04$ by the remaining true clock integral. We supply bounds through the entire transition, to avoid assuming that a material extremum occurs at a grid point.

* On $0\le v\le.35$ one has $q,q_f>1.355$, $q\le1.4$, $|f'|<.259$, $\tan\phi<.355$. Therefore $|n_U|<(.35+.259(.058)1.4/.942)/(1-.259(.355))<.412$. Hence $|n|<1.062q+.207$ from $\sqrt{(q/.942+.355(.412))^2+.412^2}$. Formula (6) is bounded below by $z[.862(v-.01)_+-.487(v+.10)]>-.175$, using $z\le3.25$. Now $q^2+.08q-.175>.94(1.062q+.207)$ at $q=1.355$ and above.
* On $.35\le v\le.65$, $\phi<.210$, $\cos\phi>.978$, $\tan\phi<.214$, $1.239<q<1.36$ and $|f'|<.526$. Thus $|n_U|<(.65+.526(.022)1.4/.978)/(1-.526(.214))<.753$. The norm is bounded by $\sqrt{(1.36/.978+.214(.753))^2+.753^2}<1.73$. The bracket in (6) is at least $.845(v-.01)-.469(v+.10)>.076$ and $z\ge3.25$. Therefore $S>1.239^2+.08(1.239)+3.25(.076)>.94(1.73)$.
* On $.65\le v\le.99$, $\phi<.112$, $\cos\phi>.993$, $\tan\phi<.113$, $q<1.247$, $|f'|<1.005$. The preceding upper inequality gives $|n_U|<1.13h'+.012$. In particular the Euclidean two-vector consisting of the horizontal-plane norm $\sqrt{n_x^2+n_E^2}$ and $|n_U|$ is componentwise bounded by
$$
 \begin{pmatrix}1.008&.129\\0&1.13\end{pmatrix}
    \binom q{h'}+\binom{.002}{.012}.
$$
The matrix has Euclidean operator norm $<1.17$ by its two-by-two Gram matrix, so $|n|<1.17(1.4)+.014<1.66$. The bracket in (6) is at least $.844(v-.01)-.337q$. Through $.65\le v\le.80$, $q>1.148$ and the bracket is $>.119$. This gives $S>1.148^2+.08(1.148)+3.55(.119)>.94(1.66)$. Through $.80\le v\le.99$ one has $.989<q<1.157$, the bracket exceeds $.276$ and $S>.989^2+.08(.989)+3.70(.276)>.94(1.66)$.

There is no sign restriction on $X,Y$ in these estimates. In particular a slope-zero facet is treated with its entire width, rather than a single point in a normal angle parameterization.

## 5. The graph caps and the positive cap amplitude

On $z\ge3.89$ the cap is a translation at zero cap amplitude. There $D=e_y$, $N$ is the normalized initial level gradient, and $I_y\le3.89\sin(.34)<1.30$, $I_z\ge3.89\cos(.34)>3.664$. Also $h'\ge.985$, including the entire $M''$ soft ending and the outer graph disk at $h'=1$. For general $v\ge.99$, $h'^2\le2h$: $0\le M''\le1$ gives the inequality by differentiating $2M-M'^2$ starting at zero. Thus $|n|^2=q^2+h'^2\le1.96$. Equations (4)–(5) or the original Cartesian level give $S\ge-1.30(1.4)+.985(3.89)(.942)>1.78>.94(1.4)$. The same estimate applies up to the flat polar rectangle, without ever dividing by $q$ there. Reflection supplies the entire lower cap. This proves (1).

At each time the margin in (1) is strict on the compact original sphere. All the fields, normals and $o(t)$ are continuous jointly in phase and material coordinates, so their minimum margin is positive on the full product. For each sufficiently small fixed positive $\eta$, R1180 constructs the *same marked family* with two nonrigid caps, exact two-end position and all radial metric, time-continuous in strong $C^2$, uniformly $C^2$ close to (3). The original $o(t)$ is an admissible center for all these fields, whether or not a physical mark lies at $o(t)$. Embedding and an oriented unit normal persist and (1), possibly with any slightly weaker constant such as $.935$, holds for all phases. Thus reach loss before $.93$ requires curvature at the corresponding reciprocal radius even on these nonrigid-cap fields. This argument specifies a positive interval of amplitudes by compactness; it does not prescribe a particular machine value. Uniform strict curvature at radius $.93$ for (3), if obtained, would transfer by the *same* $C^2$ perturbation to an actual fixed positive amplitude, preserving at least $.917$ and hence $.1D_0$ since $D_0<9.17$.

## 6. The remaining full curvature tensor and the reproducible interval problem

For (3), differentiating at fixed Cartesian horizontal labels gives
$$
 D'=(f'/f)(E-D),\qquad
 D''=(f''/f-2(f'/f)^2)(E-D)-(f'/f)\phi' U.
$$
For a tangent $w=(w_x,w_y,w_z)$ of the original level, the physical metric is
$$
 g(w,w)=|w_x e_x+D w_y+[U+c(E-D)]w_z|^2.
$$
The pulled-back second form multiplied by $|n|$, with the harmless choice of sign giving the positive Hessian of the outward level, is
$$
 \mathcal B(w,w)=G''w_x^2+J''w_y^2+h''w_z^2
 -2(f'/f)(n_E-J')w_yw_z
 -[\phi'n_E+s(f''-2f'^2/f)(n_E-J')-sf'\phi'n_U]w_z^2.                       \tag{7}
$$
Indeed the second derivative of the ambient level in material Cartesian coordinates equals its physical Hessian evaluated on $dF\,w$ plus the contraction of its physical gradient with the second derivative of the ambient map in (3). The latter has just the mixed column $D'$ and the vertical column $\gamma''+YD''$. This equality also fixes the signs in (7). When $q>0$ set $u_x=G'/q$, $u_y=J'/q$ and use the two everywhere-independent true tangent vectors
$$
 w_0=(-u_y,u_x,0),\qquad w_1=(-h'u_x/q,-h'u_y/q,1).
$$
The exact remaining local question is positivity of both matrices $|n|g\pm r\mathcal B$ in this basis throughout the belt. On the translated end caps the initial convex level estimate of R1176 gives $|\kappa|\le1/.94$ there; equivalently on $z\ge3.89$ the positive level Hessian is at most identity and $|n|^2\ge1.96-.0002-(2M-M'^2)$. Up to $v=1.01$ the last deficit is at most $.021$ (it is constant below $v=1$ after the first easing, and grows at rate at most two for $.01$ more), and for $v\ge1.01$ one has $h'=1$, so $|n|\ge1$. This also checks the polar cap at $q=0$. Both caps are included in the hull and orientation statements above.

Run149 is the following separately reproducible continuum enclosure for the zero-cap-amplitude field in (3). Its source is in scripts/resume_20261130, with scientific entry r1180_run149_signed_tube_interval.py and parameters computations/run149-r1180-full-signed-tube-interval-parameters.json. It imports r1180_run149_interval.py, r1180_run149_primitives.py and r1180_run149_geometry.py. No fitted geometry or saved tabulation is an input. Boxes cover $\tau\in[0,1]$, $0\le z\le3.89$, and the complete signed rounded normal-angle coefficient or whole flat-facet coordinate. Horizontal reflection, the joint $Y,z$ half-turn, and both analytic true caps account for the rest. A facet has an independent full material coordinate even though its horizontal gradient angle is constant. The parameterization of a rounded sector uses monotonicity of the actual softened derivative to enclose its coordinate and second derivative, including its limiting zeros. The finite endpoints of split boxes may overlap. Neither material seams nor phase endpoints are excised.

For interval enclosures the primitive evaluator retains integrals of the bounded powers of the true clock up to degree thirteen and uses rigorous pointwise sine/cosine remainders. The integrals of $U$ and $f'E$ run over the *whole* history needed for (3), with interval rectangular enclosures of the integrand on each full primitive cell and outward expansion for the prefix sums. The source encloses the polynomial easing analytically, uses rational decimal brackets, widens its primitive prefix accumulation, and rounds elementary interval endpoints outward. The labels of a given box are accepted for a radius only when the lower bounds for the actual support, both leading minors and both determinants imply the strict inequalities; the spatial information comes from actual tensors (4), (7). A strict upper-negative diagonal or determinant is an actual local focal obstruction for that radius. A failed star-center test in an interval scheme alone would only concern that sufficient support criterion. Positive (.93 or .917) and negative (.877) conclusions have different geometric thresholds: a local curvature exceeding $1/.93$ need not rule out $.1D_0$, whereas a strict focal bound below $.877$ would do so because the original two pole marks give $D_0\ge8.77$.

There are three successive levels with increasing primitive enclosure resolution. All undecided domains carry forward from one level to the next on the same input, with respective split budgets $90000$, $410000$ and $1500000$ and respective wall-time allocations $2400$, $5400$ and $10200$ seconds. Only a genuine complete enclosure with no unresolved material can certify the universal positive verdict at that radius. A negative box gives an actual local witness within the proved enclosures. Stopping at a resource budget with remaining boxes leaves that assertion undecided. This paper relies on none of these possible numerical outcomes. Its unconditional conclusions are the uniform analytic support, the signed normal reduction and the exact two-form curvature problem on the full R1180 family. In particular the true remaining mixed metric error in R1180 is still greater than $.18$ at a physical station and is not addressed by certifying a tube.
