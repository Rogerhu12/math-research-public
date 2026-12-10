# R1676. A single circular seam and finite angular height force the whole annulus to rotate

**Theorem.** Let $F$ be a spatial $C^2$ isometric immersion on a connected cylinder with coordinates $(s,u)$, $u$ of period $2\pi$, with
$$
                   g=ds^2+r(s)^2du^2,\qquad r>0,\qquad r\in C^2 .
$$
At one latitude (possibly a boundary) fix positions and first derivatives as for a surface of revolution about the vertical axis. Thus after choosing origins and angular orientation, with $e=(\cos u,\sin u,0)$ and $h$ vertical,
$$
       F=r e+z_0 h,\qquad F_s=r_s e+w_0 h,\qquad r_s^2+w_0^2=1
$$
there. Suppose the **one scalar** $z=F\cdot h$ is a finite trigonometric polynomial in $u$, with degree bounded locally in $s$, including at the initial latitude. Then throughout the cylinder
$$
                           F(s,u)=r(s)e(u)+z(s)h .
$$
No bound on the angular complexity of the two horizontal coordinates, Gauss map or second form is assumed. Neither a sign pattern of $K$ nor a finite number or finite order of its zeros is required. The same holds on the regular part of a disk even if the allowed degree increases without bound on approaching its pole.

## Scope and earlier results

The local height assertion at $p=r_s\ne0$ is already the one-end two-trace theorem in [R817](R817-finite-angular-spectrum-rigidity-and-tilt-transfer-bound.md), using radius as coordinate. See also its attribution to Hu for the open radial collar. In particular that earlier theorem already constrains the initial nonstationary-radius portion of a planar entrance. [R1513](R1513-finite-true-angular-spectrum-axis-continuation.md) propagates a rotational germ through stationary radii when **all three Cartesian coordinates** have locally finite angular bandwidth. [R1238](R1238-a-nonaxisymmetric-static-isometric-sphere-with-rotational-metric-needs-infinitely-many-angular-frequencies-in-its-second-fundamental-form.md) concerns a closed sphere with a finite spectrum for the full second form. Neither the horizontal positions nor the second form are assumed to have a finite spectrum here. The additional step for the seam theorem is propagation through $p=0$ with a cutoff on just one height, including starts on the stationary circle itself.

The second result below, (9), treats a whole two-pole meridian **without** the initial circle and allows the highest harmonic to change phase. The first integral for a real coefficient in [R1241](R1241-one-harmonic-radial-potential-forces-a-planar-flat-rim-and-cylindrical-continuation.md) and its use for a finite sum with real top harmonic in [sister R622](../../visible-flex-exact-nearby/results/R622-the-highest-real-angular-harmonic-on-a-smooth-closed-meridian.md) are antecedents. We use the projective version below to control complex phases and possible branch changes.

For the entire sliding aperture in [R1661](R1661-four-moving-marks-on-a-single-circular-disk-and-a-deep-backing.md), locally finite angular height throughout the radial disk would leave every compensated angular slide pointwise fixed, even after the radius turns. This concerns actual spatial height functions. A sequence of increasing degree or a finite sampling grid for a non-polynomial function is outside this conclusion.

We use two local propagation arguments for the prescribed first jet. The first works when $p=r_s\ne0$, including planar, characteristic starting circles. The second treats $p=0$ including intervals and accumulation of zeros. The first argument alone would allow a singular start in the second case.

## A first integral for the highest angular coefficient

Use $dx=ds/r$, so $g=r^2(dx^2+du^2)$ and $p=(\log r)'$, where primes in this section denote $x$ derivatives. The vertical height satisfies
$$
       \det\nolimits_g\nabla^2 z=K(1-|\nabla z|^2),\qquad K=-p'/r^2 .
$$
Indeed its covariant Hessian is the second form times the vertical component of the unit normal. Write $b(x)$ for the complex coefficient of $e^{iju}$, $j\ge1$ the largest allowed frequency in the neighborhood considered. The $2j$ coefficient gives
$$
 (b''-p b')(p b'-j^2 b)+j^2(b'-pb)^2-p'(b'^2-j^2 b^2)=0 .              \tag{1}
$$
Here squares are complex bilinear, without conjugation. Set
$$
             D=b'^2-j^2 b^2,\qquad A=r^2(b'-pb)^2 .
$$
A useful exact first integral is
$$
                              A'D-AD'=0.                              \tag{2}
$$
In fact the left side is $2r^2(b'-pb)b$ times the left side of (1). Thus the projective ratio $[A:D]$ is constant on each interval where the pair does not vanish. This includes the ratio at infinity.

At a registered circle with $p\ne0$ use R817 on a small interval taking radius as coordinate, $E=(ds/dr)^2=1/p^2$. Its height and radial derivative have zero nonconstant traces. It follows that height there is radial. We will also use (2) independently on a closed sphere, where the ordinary branch $A=C D$ with $b\ne0$ has logarithmic derivative $w_*=b'/b$ satisfying
$$
 (r^2-C)w_*^2-2r^2p w_*+r^2p^2+Cj^2=0.                              \tag{3}
$$

## From radial height to the actual spatial registration when $p\ne0$

Write $F=(Y,z)$ with $Y$ planar. If $z$ depends only on $s$, the vector $Y_s$ has length independent of $u$ and is perpendicular to $Y_u$. Since $|Y_u|=r$, we must have $Y_s\ne0$ on each such latitude with $p\ne0$. Let $T=Y_u/r$ and write $Y_s=d(s)JT$ for the planar right-angle rotation $J$, using continuity for the sign. Now
$$
          pT+rT_s=d(s)J T_u .
$$
The right side is parallel to $T$. Thus $T_s=0$, so $T=e_u$ as at the original circle. Substitution gives $Y_s=p e$. This fixes the entire registration and both first derivatives.

## Propagating through a stationary radius

Return to arclength, and start this time at any prescribed circle with $p=0$. Use the orthonormal frame $E=F_s$, $T=F_u/r$, $N=E\times T$. Denote the entries of the second form by $l,m,n$ in this order. At the circle $E=\pm h$, $m=0$ and $n$ is a nonzero constant of magnitude $1/r$. On a sufficiently short compact interval $I$ continuing from there, $|E\cdot h|$ and $|n|$ are bounded below, with constant signs. All frame components and second form entries are bounded. Constants below can depend on these bounds, the metric on $I$ and a finite degree bound $j$ for the height there.

Define the vertical components
$$
          e_0=E\cdot h,\qquad t=T\cdot h,\qquad w=N\cdot h,\qquad
                         \tau(s)=\|t(s,\cdot)\|_\infty .
$$
Only $e_0,t$ are directly known to be trigonometric polynomials of degree at most $j$. We will use
$$
 \begin{split}
 P&=w^2=1-e_0^2-t^2,\qquad
 A=nw=(t_u+p e_0)/r,\qquad B=mw=t_s,\\
 w_u&=-r m e_0-r n t .
 \end{split}                                                          \tag{4}
$$
These are the frame identities. In particular $P$ has degree at most $2j$ and $A,B$ have degree at most $j$. The square root $w$ can have zeros. We never assume finite frequency for this square root.

By finite dimensionality $\|t_u\|_\infty\le C\tau$. The first line of (4) then gives $\|w\|_\infty\le C(|p|+\tau)$. We also have
$$
                         \|w_u\|_\infty\le C\|w\|_\infty.
$$
Indeed $\|P_{uu}\|_\infty\le C\|P\|_\infty$ by the same finite frequency bound. Nonnegativity on the line and Taylor's inequality give $|P_u|^2\le 2P\|P_{uu}\|_\infty$. Use $P_u=2ww_u$ and continuity, including intervals of zeros. Hence
$$
                  \|m\|_\infty\le C(|p|+\tau),\qquad
                  |\tau'|\le C\|m\|_2\quad\text{a.e.}                 \tag{5}
$$
The second estimate follows from the finite degree of $t_s=B$, its $L^2$ bound and integration of the derivative of $t$. Norms here and below are on the angular circle with normalized measure.

Use the projection $\Pi$ to frequencies of absolute value at most $2j$, $\Pi_*$ the same projection without the constant, and set
$$
          a(s)=\|\Pi_* n\|_2,\qquad b_0(s)=\|\Pi m\|_2.
$$
The weak Codazzi and Gauss equations give
$$
              (rn)_s=m_u+p l,\qquad (r^2m)_s=r l_u,\qquad
                        l=(K+m^2)/n .                                 \tag{6}
$$
They hold for spatial $C^2$ immersions by commuting frame derivatives in distributions. Equivalently smooth approximation in $C^2$ gives the weak identities using the convergence of the metric, its first derivatives and the second forms. No derivative of $K$ enters. Projecting the first two equations on the finite set of modes gives continuously differentiable coefficient vectors. Their norms are locally Lipschitz. In particular,
$$
 \begin{split}
 |a'|&\le C(a+b_0+|p|\|l-\bar l\|_2),\\
 |b_0'|&\le C(b_0+\|l-\bar l\|_2)
 \end{split}                                                          \tag{7}
$$
almost everywhere, where bars denote angular means.

**Where the vertical normal stays separated from zero.** Fix a sufficiently large $C_0$. On $|p|>C_0\tau$ the expression for $A$ and the lower bound on $|e_0|$ imply $c|p|\le |w|\le C|p|$ everywhere on that latitude, with $c>0$. There we have the exact norm controls
$$
                  \|m\|_2\le C b_0,\qquad
                  \|n-\bar n\|_2\le C a .                              \tag{8}
$$
In the first one pair $B=mw$ with $m$. The pairing has absolute value at least $c|p|\|m\|_2^2$, and also equals the pairing with $\Pi m$ since $B$ has bounded degree. For the second use the trigonometric polynomial
$$
              A^2-\bar n^2 P=(n+\bar n)w^2(n-\bar n).
$$
Pair with $n-\bar n$. The absolute pairing is at least $c_1 p^2\|n-\bar n\|_2^2$, since $n$ is bounded away from zero with a single sign. It is bounded above by $C p^2\|n-\bar n\|_2 a$ by projection. This proves (8) with constants independent of how small $|p|$ is. The formula for $l$ and angular constancy of $K$ now give $\|l-\bar l\|_2\le C(a+b_0)$.

**Where a zero cannot be ruled out.** On $|p|\le C_0\tau$ we instead know $\|m\|_\infty\le C_2\tau$ by (5), $|a'|\le C(a+\tau)$ by (7) using boundedness of $l$, and $|\tau'|\le C\tau$. The second inequality of (7) need not have a small right hand side here.

Choose $C_3>C_2$ and put
$$
                   W=a+\tau+(b_0-C_3\tau)_+ .
$$
This nonnegative absolutely continuous function vanishes at the original circle. On the first region (5), (7), (8) and $b_0\le W+C_3\tau$ imply $|W'|\le C W$. On the second region the positive part vanishes, and so does its derivative almost everywhere on that set. Thus the same bound holds there too, with no assumption about the number of transitions between the two regions. Gronwall gives $W=0$ on $I$.

We obtain $t=0$ and $m=0$ throughout by (5) and (8). The second identity of (6) then gives $l_u=0$, and the first one transports the initial angular constancy of $n$. In particular $T_s=mN=0$, so $F_u=r e_u$ and $F=r e+c(s)$ for a spatial vector $c$. Orthogonality to $e_u$ forces the horizontal component of $c'$ to vanish. This proves the required registration through the stationary radius.

## Conclusion

Latitudes with the prescribed rotational position and first jet form a nonempty closed subset of the parameter interval. Each of the two arguments gives openness in the interval, including one-sided neighborhoods where relevant. Connectedness proves the theorem. At a regular pole use continuity of the embedding.

In particular the obstruction applies to a proposed static disk even before testing the all-time reach. It only requires a locally bounded degree for the physical height on the radial region. It does not impose a Fourier cutoff on the unknown curvature or on the horizontal registration. Infinite angular tails, nonradial metrics and other types of attachment require separate arguments.

## A second application without a seam, including complex phases

Let $g$ now be a rotational sphere in these coordinates between two regular poles. Use increasing arclength from the first pole, so $p\to1,-1$ at the respective ends, and the conformal coordinate ranges over the whole line. Let $f$ denote either the height in any fixed direction or the squared distance to any fixed point divided by two. Suppose $f$ has finite angular spectrum with one global degree bound. If its highest nonzero frequency is $j\ge2$, then necessarily
$$
                 \max_s\{r_s^2+r r_{ss}\}\ \ge\ j^2 .                  \tag{9}
$$
It suffices to take a supremum including the pole limits. In particular when the left side is below four only the constant and first angular harmonics are possible. For a half-turn invariant scalar this forces radiality. This test does not require an angular reflection or a common phase of the modes.

Both scalars satisfy (1) at the highest frequency. For $f=|F-O|^2/2$ one uses
$$
 \det\nolimits_g(\nabla^2 f-g)=K(2f-|\nabla f|^2),
$$
since $\nabla^2 f-g$ is the second form times $(F-O)\cdot N$. The extra constant and linear terms disappear from the $2j$ coefficient. Also $b/r\to0$ at **both** poles. Indeed the linear part of a differentiable scalar in geodesic polar coordinates has only first harmonics, and the polar radius is asymptotic to $r$. The same facts follow by taking the first jets of the immersion at the poles.

Suppose (9) fails. Then $p^2+p'<j^2$ with $p'=r r_{ss}$, and $|p|<j$ everywhere. For the second assertion take an interior extremum of $p$ if a pole value does not already bound its magnitude. On a component with $b\ne0$, the pair $(A,D)$ cannot vanish simultaneously since $|p|<j$. Put $u_*=b/r$ and $v=u_*'/u_*$. The modulus of $u_*$ tends to zero at both ends of the component, finite or infinite. By (2) we have one constant ratio there. $A=0$ identically would force $u_*$ constant. $D=0$ identically would give $v=\pm j-p$ with a fixed sign choice, again impossible. For $A=C D$ with $C$ finite and nonzero let $a=r^2/C$. Equation (3) becomes
$$
 (1-a)v^2+2p v+p^2-j^2=0,\qquad
                 \Delta=j^2-(j^2-p^2)a .                             \tag{10}
$$
In particular $v$ cannot vanish.

If $C$ is nonreal, $\Delta$ stays off the real axis on the interior and has a continuous square root with positive real part tending to $j$ at both poles. Also $1-a\ne0$. Thus the solution is one fixed choice $v=(-p\pm\sqrt\Delta)/(1-a)$. No finite endpoint of the component is possible since $v$ stays bounded there. On the full line the plus choice has positive limiting real part at the right pole, and the minus choice negative limiting real part at the left pole. Neither permits the required decay on both ends.

It remains to treat real $C$, including flat or higher-order discriminant zeros. At an interior maximum of $|u_*|$, the real part of $v$ is zero. Since $v\ne0$, the coefficients of (10) imply $\Delta<0$ there, $C>0$ and $a>1$. On the connected open interval about the maximum where $b\ne0$ and $\Delta<0$,
$$
 \Re v=\frac{p}{a-1},\qquad |v|^2=\frac{j^2-p^2}{a-1},\qquad
 |u_*|=c_0\sqrt{(a-1)/a},\quad c_0>0 .                                \tag{11}
$$
The last equation follows from $a'=2pa$. This interval has finite endpoints since $a\to0$ at the poles. Take either endpoint $x_0$.

If $b(x_0)\ne0$ then $\Delta(x_0)=0$ and $v$ is $C^1$ there. From $\Delta=((1-a)v+p)^2$ we obtain $\Delta'(x_0)=0$. But
$$
                     \Delta'=-2pa(j^2-p^2-p').
$$
Thus $p(x_0)=0$ and $a(x_0)=1$, contradicting (11) with $b(x_0)\ne0$.

If $b(x_0)=0$, (11) again gives $a(x_0)=1$ and then $\Delta(x_0)\le0$ forces $p(x_0)=0$. The modulus of $u_*'$ tends to $c_0 j>0$ by (11). Differentiability at that zero gives $|u_*|^2\sim c_0^2 j^2(x-x_0)^2$. Hence $a-1\sim j^2(x-x_0)^2$. As $a'=2pa$, this forces $p'(x_0)=j^2$, another contradiction. These two alternatives prove (9) with no assumption of analyticity.

When the highest radial-potential coefficient has a fixed phase the older real theorem R622 gives the sharper requirement $\sup |p|\ge j$ without the derivative term. Estimate (9) covers varying complex phase.

For the squared distance version one can recover actual rotational symmetry from a radial scalar if $(F-O)\cdot N$ is nowhere zero. Its magnitude is fixed by $2f-|\nabla f|^2$ and its sign is fixed by connectedness. The equation for the full Hessian then makes the second form invariant under angular shifts. Matching one oriented frame and integrating the frame equations along paths shows each shift is an ambient rigid motion of the immersion. The resulting continuous circle action fixes the two pole images of an embedding, so it is a group of rotations about their common line. This last conclusion needs the stated support hypothesis.
