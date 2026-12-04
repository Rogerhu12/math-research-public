# R388. The finite fifteen-percent triangle passes the end of its circular dependence and reaches a full parabolic rim

**已证明。** Astra-exact-a95a6ced-20261205. This result constructs an embedded reflected negative annulus for a specific R385 input. It retains the R383 oscillator metric from the flat-jet waist past the last characteristic from its original circular interval. A subsequently attached thin shoulder uses a changed metric and reaches a full simple parabolic rim. The actual two shape traces and the spatial period exist on the entire rim. No matching positive cap or closed surface is obtained here.

Take $H=3/10$, $e=0$, $\lambda=3/20$, and smooth the normalized R383 triangle by the even unit-mass kernel proportional to $\exp[-1/(1-(r/.022)^2)]$ for $|r|<.022$, zero outside, periodized. This is the R385 choice of smoothing support, different from the narrow 100-box example of R383. Its mean-zero output $f$ has $-2\le f\le1$, and its unique maximum interval per half-period has halfwidth $\pi/6-.022$. Positivity in the interior of the kernel and strict decrease of the input off its plateau give the precise endpoint (or use the centered-box mixture argument in R383). The actual waist radius of curvature in normal angle is $\rho=1+.15 f$, hence $.70\le\rho\le1.15$. Its support $h$ satisfies $|h-1|\le.10$ and $|h'|\le .20$ by the R385 absolute cosine coefficient sum at most two and $n\ge2$. In particular the symmetry-centered waist position $\Gamma=h\nu+h'\nu'$ has $|\Gamma|<1.12$. Material angle means unit arclength at this waist.

## A closed invariant-region estimate on the original oscillator

Write $a$ for the rotational metric radius, $s$ for increasing meridional arclength, $b=a'/a$, $n=\sqrt{-K}$. Primes in the evolution below denote $s$ derivatives. Use the R368 physical material fields $u=M/C$, $v=1/C<0$, where $A,M,C$ are the normal second form in the orthonormal meridian and angular frame. Introduce $E=u-nv$, $L=-u-nv$ and the transport derivatives $D_+=\partial_s+(L/a)\partial_\theta$, $D_-=\partial_s-(E/a)\partial_\theta$. Direct addition and subtraction of the two Codazzi rows in R368 give
$$
 D_+ E=bL(1+E^2)+(n'/2n)(E+L)=F,\qquad
 D_- L=bE(1+L^2)+(n'/2n)(E+L)=G.
$$
For the rotational reference $E=L=e_0=na/\sqrt{1-a'^2}$. Set $R=E/e_0$, $S=L/e_0$. Their material equations are
$$
 D_+R=B_1(S-R)+B_2(R^2S-R),\qquad
 D_-S=B_1(R-S)+B_2(S^2R-S),
$$
where
$$
 B_1=b+n'/2n,\qquad B_2=b e_0^2
 =a'a''/(1-a'^2).
$$
The R379 reverse-root theorem gives an actual short solution with $v(0)=-\rho$ at the corresponding material point, $u(0)=0$, $u=O(s)$, and simple one-sided $n\asymp\sqrt s$. Thus $R,S$ have initial range $[.70,1.15]$ in the sense of uniform limiting bounds. All subsequent estimates concern both fields at every angular point.

Use $x=t^{2/3}$, $q=2/3-x^3$, $Z=Z_1$ from R383, and $V=-t^{1/3}(Z_1)_t$ (a radial scalar distinct from $v$). The interval here ends at $x_*=79/100$, hence $t_*=x_*^{3/2}$, strictly below the original outer zero $\sqrt{2/3}$. Direct change of variables gives
$$
 Z_x=-3V/2,\quad V_x=3xqZ/2,\quad a=1/Z,\quad
 a'=V/\sqrt{H^2+V^2},\quad s_x=3\sqrt{H^2+V^2}/(2Z^2),
$$
$$
 n=H\sqrt{xq}\,Z^2/(H^2+V^2),\qquad
 B_2s_x=VV_x/(H^2+V^2),\quad
 B_1s_x=1/(4x)-3x^2/(4q)-B_2s_x .
$$
In particular $B_2\ge0$. At the larger running maximum of both transported fields, when it is above one, its outward derivative in $x$ is bounded by
$(-B_1s_x)_+(U-L_0)+(B_2s_x)(U^3-U)$ on any enclosing positive interval $[L_0,U]$. At the smaller running minimum, below one, the outward decrease is at most $(-B_1s_x)_+(U-L_0)+(2/5)B_2s_x$, since $\max_{0\le y\le1}y(1-y^2)=2/(3\sqrt3)<2/5$. Maxima can equivalently be clamped from below by one and minima from above by one. These inequalities follow along the true characteristics, by the upper Dini derivative of the spatial extremum on the compact circle. Start at $x=\epsilon$ and use uniform initial limits as $\epsilon\downarrow0$; the singular part of $B_1$ at zero has the favorable sign.

The exact rational checker below propagates these two bounds on 4000 equal $x$ cells. Starting with the last certified bracket $[l,h]$, it uses the testing bracket $[L_0,U]=[l-20\Delta x,h+20\Delta x]$ rounded outwards. The computed outward rates on this entire testing bracket are strictly below 20, so by the first-exit argument it is valid on the cell. The sharper integrated rates give the next bracket, rounded outwards again. In particular the testing brackets remain positive on all cells and the final bracket is contained in $(.34,1.59)$. This is a nonlinear bound for the entire angular circle. No foot sampling enters it.

To justify continuation, let $g=E+L$, positive and separated from zero on each compact strict-negative subinterval by the bounds just proved. The differentiated equations have no uncontrolled quadratic gradient. Indeed
$$
 D_+g=F+G+(g/a)L_\theta,\qquad
 D_-g=F+G-(g/a)E_\theta .
$$
Consequently $P=gE_\theta$, $Q=gL_\theta$ solve the linear transport system
$$
 D_+P=((F+G)/g+F_E)P+F_LQ,\qquad
 D_-Q=G_EP+((F+G)/g+G_L)Q .
$$
Its zeroth-order coefficients are bounded on each such subinterval. The characteristic supremum estimate bounds both gradients there. Ordinary first-order hyperbolic continuation now bounds all higher derivatives on that same subinterval, by differentiating successively or using the usual energy estimate with bounded first derivatives. Starting from the genuine short waist solution proves smooth continuation up to the fixed $x_*$. Exact periodic position and frame follow by the compatible meridian Gauss–Weingarten equations from the original closed waist. The initial reflection and half-turn symmetries persist by uniqueness. Reflecting in the waist plane gives the genuine $C^2$ two-sided embedding once injectivity is verified below.

## Curvature, embedding, and actual circular propagation

Pointwise the recovered shape is
$$
 A=ne_0\,\frac{2RS}{R+S},\qquad
 M=-n\,\frac{R-S}{R+S},\qquad
 C=-\frac{\sqrt{1-a'^2}}a\,\frac2{R+S}.
$$
Use $2RS/(R+S)\le U$, $|R-S|/(R+S)\le(U-L_0)/(U+L_0)$ in each testing bracket. The checker gives on the whole belt $|A|<2.8$, $.43<|C|<2.16$, $|M|<.45$, and absolute principal curvatures $<3.2$ by the row-sum norm. Write $\delta=\int\sup_\theta |A|\,ds$ and $m=\int\sup_\theta|M|\,ds$ up to each latitude, with the cell upper bounds used under the integrals. Since $ne_0\,ds=H\,dV/(H^2+V^2)$, the meridian unit tangent $S_1$ turns from the vertical by at most $\delta<.751$. The angular unit tangent $T$ turns from its initial $T_0=\Gamma'$ by angle at most $m<.145$ because $\partial_sT=MN$. The length is $<.405$, and the horizontal position $P_h$ satisfies $|P_h-\Gamma|\le\int\delta\,ds<.143$ using the cumulative integral, not its final maximum. In particular $z_s>0$.

Here is an injection proof for the entire annulus, including points at different latitudes. At each latitude
$$
 \det(P_h,T_h)\ \ge\ .90-1.12m-.143>0
$$
because initially $\det(\Gamma,T_0)=h$, and $|T-T_0|\le m$. The horizontal radius stays positive. The polar angle has degree one from the waist homotopy and increases strictly with material angle. At a fixed polar angle the derivative of height in $s$ has the sign of
$$
 \det(P_h,T_h)(S_1)_z-\det(P_h,(S_1)_h)T_z
 \ \ge\
 (.90-1.12m-.143)(1-\delta^2/2)-(1.12+.143)\delta m>0 .
$$
This determines a single latitude at each given height and polar angle. The reflected halves are separated by their strictly signed height. Moreover the horizontal tangent direction is proportional to $T-\eta S_1$, with $|\eta|\le m/(1-\delta^2/2)$. Per cell the checker verifies
$$
 -k_h\ \ge\
 \frac{|C|_{\rm low}-2|\eta|_{\rm up}|M|_{\rm up}-|\eta|_{\rm up}^2|A|_{\rm up}}
 {1+|\eta|_{\rm up}^2}>0,\qquad |K/k_h|<3.05 .
$$
These are the local shape and level-curvature hypotheses of the full tube criterion in R364, paid on the present belt only.

On the real circular waist patch of radius $p=1.15$, the normal-angle characteristic travel to $x_*$ in the circular comparison model is
$$
 d_p=\int_0^{x_*} \frac{3H\sqrt{xq}}{2\sqrt{H^2+(1-p^2)V^2}}\,dx > .504 .
$$
$V<.23$ follows already from R383. This travel exceeds $\pi/6-.022<.502$, the sole initial circular halfwidth. The circular model is regular throughout, and localized uniqueness on each shrinking domain is that of R383. Thus the open domain forced to be circular by that waist interval has ended before this actual regular cut. No assertion about unrelated coincidences on other subarcs is needed.

## A genuine finite parabolic rim and the remaining equation

From $x_*$ choose an arbitrarily short outward shoulder as in R368, multiplying the smoothly continued negative oscillator $K$ by a smooth nonincreasing cutoff, one near its incoming edge, positive before its far rim and with a simple zero there. $K$ of the oscillator increases on a neighborhood of this cut: equivalently $n$ decreases there, as also follows from $n=H\sqrt{xq}Z^2/(H^2+V^2)$ and $1/(2x)-3x^2/(2q)<0$ at $x_*$. The radial equation $a''=-Ka$ preserves the exact incoming germ. R368's damping/energy argument for nonincreasing $n$ gives a real periodic continuation up to the whole new simple root; $M,C$ there and throughout the short shoulder tend uniformly to their *actual* incoming functions as its width tends to zero. The two-sided heights, embedding and horizontal curvature retain their strict signs by the preceding open inequalities and Gauss–Weingarten continuation. Explicitly, on the cut $n^2<.48$ (the checker also verifies this there). On the shoulder $K$ stays between $-.49$ and zero and, with sufficiently small width, $|C|>.42$, $|M|<.46$, $|\eta|<.204$. Then $|A|\le\max(.49,.46^2)/.42<1.17$, $\|II\|<3.3$ by the bounded $C,M$ traces and the row-sum bound, and $-k_h>(.42-2(.204)(.46)-.204^2(1.17))/(1+.204^2)>.17$. Thus $|K/k_h|<2.9$ on the new shoulder. One can continue the intrinsic metric positively past this new simple root. Existence of a positive *isometric immersion* realizing both full root traces is still required.

The waist retains $a'=a''=0$, $M=A=0$, the vertical meridians and the same finite triangle. R385 therefore inserts its height-.780 straight cylinder on the actual pair of open pieces with the stated registered grip and conditional whole-image displacement. The cut or the new root is not a pole. Neither a closed normal tube nor a diameter for a future cap follows from these open-piece bounds.

## Reproducibility

[R388-triangle-negative.py](R388-triangle-negative.py) uses only integer square roots and exact rational arithmetic for all comparisons. All bounds are rounded outwards on a $10^{12}$ lattice. To enclose the radial coefficients, write $Z=\sum c_j(x^3)^j$. From the two first-order equations,
$$c_0=1,\quad c_{-1}=0,\quad (3j+3)(3j+2)c_{j+1}=-(3/2)c_j+(9/4)c_{j-1}.$$
Induction gives $|c_j|\le1/j!$, and $x^3<1/2$, so the absolute remainders of $Z$ and $V=-2x^2\sum j c_j(x^3)^{j-1}$ after degree 16 are each $<4/16!$. Also $Z\ge 2-\exp(1/2)>0$, hence $V$ increases and $Z$ decreases. Endpoint bounds enclose both functions on each full cell. All rational comparisons, including the bounds on $B_1,B_2$, the testing intervals, the cumulative turn and the lower optical integral, are directly visible in the checker. No computed angular node or assumed regularity of a truncated PDE substitutes for the characteristic argument.

The exact checker was executed with Python 3 on 2026-12-04 at about 20:44 UTC (2026-12-05 in Taipei), exit status 0. The source SHA-256 is `9762b94d40bda768d371ace3a0b8c3ff4390b0e69fdc3ff4ad1837f535774193`. The five displayed lines were:

```text
cells 4000 scale 1000000000000 x_end 79/100
R L outside: 0.351123938684 1.575202488962 integrated circular loss >= 0.504878480288
length tilt turn drift upper: 0.403491543483 0.748134441892 0.142384072448 0.140887971767
A |C| |M| upper, |C| lower: 2.743180388385 2.105424135246 0.428367717178 0.463940886147
shape and |K/k_horizontal| upper: 3.138112259393 2.996326864332
```

The printed decimals are for reading; the proof uses the exact rational comparisons and outward lattice bounds in the source, before any float conversion. No output data file is needed to reproduce the calculation.
