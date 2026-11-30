# R1221. Equal-perimeter rounding realizes both complete returns of the tall ellipse sphere and retains a global two-sided normal tube

Use the actual annulus and cap material of R1220. Its long protected ellipse and its two round protected disks stay in their original positions. One explicit spatial modification realizes all three entries of the R1220 reference metric on **both entire turning fillets, both entire plane returns and both cap charts**, through every phase. The remaining two errors occur only on the two length-$1.25$ necks. On the whole closed sphere the R1220 reference then has uniform relative full Gram error less than $.48$. A separate target with one explicit radial change chosen before freezing reduces that upper bound to $.33$. The same physical field has
$$
 D_0<4.28,\qquad\inf_t\operatorname{reach}F_t(M)>.429,\qquad
 \delta_{\rm mat}\ge1>.2D_0,\qquad \delta_E>0.
$$
The true two-dimensional angular row is exact. The other two rows on the neck still require a simultaneous correction. This is a different reproducible physical initialization from the R1220 seed proposed for Run155.

The complete additional source is `scripts/resume_20261130/r1221_equal_perimeter_round_tail_seed.py`, 5985 bytes, SHA256 `59ee1d0cefc79efc0266be7a88b10d9c15bb9d0f4f50bf93877cc6b7b0a17114`, Git `0d850d7432734e2536ad223c0c04d4aabe1c7607`. It imports `r1220_tall_ellipse_static_seed.py`, 9513 bytes, Git `ed226f478dc1b59fec4077a64844c86cae913b6c`, plus NumPy and SciPy. The reference returned by `reference_metric` is exactly R1220's; `pooled_reference_metric` exposes the separately identified design. Neither source makes floating-point quadrature into an interval certificate.

## 1. All rings, both ends and the true clock

Keep $H=1.255$, $F=.005$, $L=H-F=1.25$, fillet radius $R=.498$, easing width $e=.0001$, arclength $l=\pi R/2+e$. The inner and outer material radii of the protected plane region remain $.15,.45$. Write $h(u)=\sqrt{4\cos^2u+\sin^2u}$, $\rho=h+h''=4/h^3$, $R_0$ for the ellipse perimeter divided by $2\pi$, and $n=(\cos u,\sin u)$, $T=(-\sin u,\cos u)$. The binomial perimeter formula of R1220 gives $1.541<R_0<1.543$. The original small signed inward neck shift is $a=-.00002\,64x^3(1-x)^3$ on $x=(w-F)/L\in(0,1)$ and zero elsewhere; in particular $a\le0$, $|a'|\le.000056$, and $|a''|<.000308$.

Set $\delta=.005,\ T_0=L-\delta=1.245,\ v_*=1.15,\ A=2.70$, and
$$
 t_+=v_*/A,\qquad t_-=2(T_0-1/v_*)-t_+,\qquad d=v_*/t_-<3.55.
$$
The nonnegative piecewise-linear raw velocity starts at zero, accelerates at $A$ for $t_+$, stays at $v_*$ until $T_0-t_-$ and then decelerates at $d$ to zero. Extend it by zero. Its total integral is one. Convolve with the unit-mass box on $[0,\delta]$ and integrate from $-\infty$ to $w-F$, obtaining $\lambda$. It is $C^{2,1}$ and constant 0 and 1 on the respective protected sides. Throughout,
$$
 0\le v=\lambda'\le1.15,\quad -3.55<\lambda''\le2.70,\quad
 v^2\le5.40\lambda,\qquad v^2\le7.10(1-\lambda). \tag{1}
$$
The two energy bounds follow from integrating $2v v'$ forward and backward, respectively. All three derivatives are explicit truncated-power polynomials in the source.

On the two reflected necks at height $\pm w$, take the support section
$$
 k(u,w)=(1-\lambda)h(u)+\lambda R_0-a(w),\quad
 \rho_k=(1-\lambda)\rho+\lambda R_0-a,\quad f=R_0-a.
$$
Its perimeter is $2\pi f$. The material ring is its actual positively oriented arclength divided by $f$, starting at the positive major-axis normal. Thus
$$
 S(u,w)=\int_0^u\rho_k(\xi,w)\,d\xi=f(w)q,\qquad
 X(q,w)=(k n+k_u T,w). \tag{2}
$$
There is a unique inverse with the degree-one deck since $\rho_k\ge.5$. In particular these are the old materials on the waist and the actual polar angles on the round side. In the turning region replace the entire section by the circle $X=(f(w)\cos q,f(w)\sin q,z(w))$ with $f=R_0-a_{\rm turn}$ and with the original true meridian arclength and height from R1220. In the whole plane return use its earlier reference radius $f=\bar k$ and height $Z$. Here $\bar k$ is the support interpolation with $h$ replaced by $R_0$, and $\bar k_v<0$ everywhere in the plane part. Complete the original disks, retain the four original upper markers, and reflect the lower annulus in $z=0$. The motion is $q\mapsto q+\pi t/2$ on every annulus and rigid rotation of both complete cap charts about the same vertical axis. The new outer fillet is a circular end of the three-dimensional body, although the protected waist remains the prescribed ellipse.

For independent checking of the six jets, at fixed $q$ the inverse derivatives are
$$
 u_q=f/\rho_k,\quad u_w=(f'q-S_w)/\rho_k,\quad
 u_{qq}=-\rho_{k,u}u_q^2/\rho_k,
$$
$$
 u_{qw}=(f'-(\rho_{k,w}+\rho_{k,u}u_w)u_q)/\rho_k,\quad
 u_{ww}=(f''q-S_{ww}-2\rho_{k,w}u_w-\rho_{k,u}u_w^2)/\rho_k .
$$
The subscripts on $S,\rho_k$ in these numerators are partials in $u,w$. Differentiate $(k n+k_uT,w)$ at fixed $u$ and then apply these two orders of the ordinary chain rule. On the round part the displayed circular position is differentiated directly. The neck derivatives of $a,\lambda$ through order two vanish at each join. At $H$ the true turn has inward derivative zero, vertical derivative one and zero second derivatives. At its other end the horizontal derivative has unit magnitude, height derivative zero and both second derivatives zero. The soft clock in (2) of R1220 satisfies the same two-jet match on entering the plane. The original disk collar remains exactly flat. Thus all interfaces, both actual poles and every material deck are strongly $C^2$ at every phase.

## 2. Two exact ends and explicit full Gram bounds on the remaining necks

Let $A_0(u)=R_0-h(u)$ and $W(u)=\int_0^u(h-R_0)\,d\xi$. At fixed $q$, differentiating (2) gives
$$
 X_q=fT,\qquad X_w=e_z+U n+V T,\qquad
 U=v A_0-a',\qquad V=vW+a'(u-q). \tag{3}
$$
In fact $k_{uw}+\rho_k u_w=f'q-\int_0^u k_w$, since $k_{uw}(0)=0$. Both $W$ and the difference of the two degree-one angular lifts are periodic. For either true orientation the material Gram on this neck in its outward $w$ chart is
$$
 (I_{ww},I_{wq},I_{qq})=(1+U^2+V^2,\ fV,\ f^2). \tag{4}
$$
On each round fillet and full planar return the same triple is exactly $(E,0,f^2)$ for the unmodified R1220 reference, by its actual arclength and plane radius. The cap charts have their original fixed graph metrics under rigid motions. In particular, at the minor axis $V=0$ by symmetry and $U=v(R_0-1)-a'$, so the material route to the lower center has strictly positive extra length on the active neck. Its path through the new round turn and planar face differs from the earlier short minor-axis route of R1220.

For a bound valid simultaneously at every $u$, write $x=\cos 2u$ and $h=1.5+.5x+g(x)$. Concavity of $\sqrt{2.5+1.5 x}$ and its tangent at the maximum secant gap give $0\le g\le1/12$. Its mean is $R_0-1.5\in(.041,.043)$. Symmetry about the endpoints of a quadrant therefore gives
$$
 |A_0+.5\cos2u|<.043,\quad
 |W-.25\sin2u|\le.043\,\pi/4<.034,\quad |W|\le.284 .
$$
The second bound integrates $g-\bar g$ from whichever quadrant endpoint is nearer. In particular $|A_0|\le.543$ and for $k\ge0$,
$$
 A_0^2+kW^2\le\max(.25,.0625k)+.045+.0182 k. \tag{5}
$$
We used the complementary squared sine and cosine. Retaining them matters for a full operator estimate.

Compare with $g_{ww}=E_d$, $g_{wq}=0$, $g_{qq}=f^2$. The two $2$-by-$2$ determinant tests for relative full error at most $\varepsilon$ reduce exactly to
$$
 1+U^2+(1+1/\varepsilon)V^2\le (1+\varepsilon)E_d,\qquad
 1+U^2+(1-1/\varepsilon)V^2\ge (1-\varepsilon)E_d. \tag{6}
$$
Both angular diagonal entries in the two tests are positive. Since $|u-q|\le2\pi$, replacing $U,V$ in (6) by $vA_0,vW$ costs less than $.0011$ in either tested expression when $\varepsilon\ge.33$: the two scalar differences are at most $.000056$ and $.000352$, respectively. For $E_d=1$ and $\varepsilon=.48$, the upper added term is at most $1.3225[.25+.045+.0182(1+1/.48)]+.0011<.48$. The possible lower loss is bounded by $1.3225(1/.48-1)(.284)^2+.0011<.48$. This is a whole-surface improvement on the **same reference**.

For the alternative design let $E_d=1+.11v^2$ on the neck. Both targets are identical off it. With $\varepsilon=.33$ the excess above $1+(1+\varepsilon).11v^2$ in the upper test is at most
$$
 1.3225[\max(.25,.0625(1+1/.33))+.045+.0182(1+1/.33)-1.33(.11)]+.0011<.33.
$$
The lower test follows from
$$
 1.3225[(1/.33-1)(.284)^2+.67(.11)]+.0011<.33 .
$$
The change is an explicit once-selected target design, not a refinement with a changing target. Both bounds include all phases by angular periodicity. Neither reaches one part per million.
## 3. Curvature and the whole normal parallels of the new body

A normal radius certified for the earlier ellipse-to-ellipse turn does not automatically transfer through the change of side shape. We prove a new radius for this source.

On the unmarked upper part first use the independent physical variables $(u,w)$, $w$ the true height on the neck. Subscripts on $k$ in this section hold that normal angle fixed. Put $m=\sqrt{1+k_w^2}$. The outward unit normal is $N=(n,-k_w)/m$. The two forms in this chart are
$$
 I=\begin{pmatrix}\rho_k^2&\rho_k k_{uw}\\\rho_k k_{uw}&m^2+k_{uw}^2\end{pmatrix},
 \qquad
 II=\frac1m\begin{pmatrix}-\rho_k&0\\0&k_{ww}\end{pmatrix}.
$$
Here $II_{ij}=N\cdot X_{ij}$. For the inward parallel $X-\sigma N$ the critical positivity test is $I+\sigma II>0$. For $r=.430$ it is enough that
$$
 \rho_k-r/m>0,\qquad
 (m^3+r k_{ww})(\rho_k-r/m)-r k_{uw}^2>0. \tag{7}
$$
This is the ordinary Schur complement in the two coordinate directions. By positivity at $\sigma=0$ and linearity of the matrix the whole interval $0\le\sigma\le r$ then passes. For the outward sign the same computation gives
$$
 \rho_k+r/m>0,\qquad
 m^3-r k_{ww}+r k_{uw}^2/(\rho_k+r/m)>0;
$$
indeed $|k_{ww}|\le3.55(.543)+.000308<1.929<1/r$. Thus the exterior sign costs no worst-case estimate on $k_{uw}$ here.

### Explicit one-variable proof of (7)

Write $x=h(u)\in[1,2]$, $b=v^2\le b_*=1.3225$, and
$$
 d(x)=\min(1.541,4/x^3),\quad H_2(x)=(h')^2=5-x^2-4/x^2\le1.
$$
Always $\rho_k\ge d(x)\ge.5$. For $x\ge1.543$ we have the sharper
$$
 \rho_k\ge 4/x^3+b(1.541-4/x^3)/5.40,
$$
by (1). Since $k_{uw}=-v h'$, the subtracted term in (7) is $.430 b H_2(x)$. For $|a'|\le.000056$, $|a''|<.000308$,
$$
 m^3+r k_{ww}\ge C(x)+1.5b\,\mathrm{dist}(x,[1.541,1.543])^2,\quad
 C(x)=.99975-.430\max\{2.70(x-1.541),3.55(1.543-x),0\}. \tag{8}
$$
In fact $m^3\ge1+1.5k_w^2$, the cross term in $1.5(v A_0-a')^2$ costs at most $3(1.15)(.543)(.000056)$, and $r|a''|<.000133$. Their sum is below $.00025$. The two asymmetric accelerations paired with the sign of $A_0$ give the maximum in (8). In particular $C(x)>0$ throughout. We may use $\rho_k-r$ in place of the larger first factor's companion $\rho_k-r/m$.

First let $1\le x\le1.25$. Use $\rho_k-r\ge1.111$ in (7). The lower estimate obtained this way is affine in $b$, so test zero and $b_*$. The zero endpoint is positive. At $b_*$ put $t=1.541-x$. The first factor in (8) is at least
$$
 .99975-1.5265(t+.002)+1.98375 t^2
 \ \ge\ .99975-.003053-1.5265^2/(4\cdot1.98375)>.70 .
$$
Its product with $1.111$ exceeds $.430 b_* H_2\le.569$. On each of the next three intervals we may discard the positive square in (8) altogether. On $[1.25,1.38]$ the two factors $C,\ d-r$ exceed $.552,1.091$; on $[1.38,1.47]$ they exceed $.750,.828$; on $[1.47,1.543]$ they exceed $.888-.001,.65$. Each product exceeds $.569$.

For $1.543\le x\le2$ set
$$
 C=.99975-1.161(x-1.541),\quad d=4/x^3,\quad \beta=b_*/5.40.
$$
For $1.543\le x\le1.544$ the other term $3.55(1.543-x)$ in (8) is nonpositive; the same is true on the rest of this interval. Use the sharper lower bound for $\rho_k$, and discard the nonnegative term quadratic in $b$ from the product. Again it suffices to check the endpoints $0,b_*$. At zero both factors are strictly positive. At $b_*$ the remaining numerator, after multiplication by $x^3$, is
$$
 P(x)=C[4(1-\beta)+(\beta\,1.541-r)x^3]
 +1.5b_*(x-1.543)^2(4-rx^3)
 -r b_*(5x^3-x^5-4x). \tag{9}
$$
Here is a short rational check of its full sign. For $P=\sum p_jx^j$, expansion of (9) gives
$$
 -.285<p_5<-.283,\quad 2.68<p_4<2.71,\quad
 -5.04<p_3<-5.00,\quad p_2=7.935 .
$$
Hence $P'''(x)\ge-17.10x^2+64.32x-30.24>27$, by checking the endpoints of this concave quadratic. The same coefficient bounds give $P''(1.543)>24$ and therefore $P''>24$ on the entire interval. Direct substitution into the factored (9) gives $P(7/4)>.27$ and $|P'(7/4)|<1$. Taylor's formula and completion of the square give $P>.27-1/48>0$ everywhere. This completes the all-angle, all-height proof of (7) with its actual mixed coefficient.

### From regular offsets to nonlocal reach

Fix a signed offset $\sigma\in[-r,r]$. On the upper neck the new vertical height is
$$
 \zeta=w+\sigma k_w/m,\qquad
 \partial_w\zeta=1+\sigma k_{ww}/m^3>0.
$$
The last inequality follows already from $|k_{ww}|<1.929$. Both boundary heights $0,H$ are unchanged, since $k_w=0$ there. At each fixed $\zeta$ and $u$ the original $w$ is unique. The horizontal derivative in $u$ of the resulting level curve of $X-\sigma N$ is perpendicular to $n(u)$: the original normal is still orthogonal to the regular parallel. The tangent derivative at that fixed height is nonzero since both the normal parallel and this change of vertical coordinate are regular. Its coefficient in direction $T(u)$ is positive by continuity in $\sigma$ from $\rho_k>0$. Consequently the closed level curve has unit normal-angle degree one and strictly positive curvature radius. Such a curve is a simple convex boundary: its support in any given direction strictly increases and then decreases between the opposite normal angles, giving a unique support point in each direction. Different $\zeta$ levels cannot intersect.

In the true round fillet the signed parallel has radius $R_0-a-\sigma\cos\theta$ and height $z-\sigma\sin\theta$. The meridional velocity is $(1-\sigma\theta')$ times the old one, with $|\sigma|\le.43<R$ and $\theta'\le1/R$. The radius stays positive and the height increases from $H$ to $Z-\sigma$. Its final face is the full plane disk at that height, joined on the unique boundary circle. Reflection gives disjoint lower levels and the correct common waist. The same argument applies to both signs. Therefore every signed parallel of absolute radius at most $.430$ is regular and embedded over the whole unmarked surface.

To connect this statement to two-sided reach, any point with two nearest points at distance $0<d<.430$ would have the normal projection representation at both feet. The two signed distances are the same. Indeed the physical sphere is the boundary of the body filled by the convex horizontal sections on each level, and a shortest segment to a nearest foot has no earlier boundary crossing. Its sign is determined by whether the point is in that body or outside it. The representation would give a double point on the corresponding signed parallel of level $d$, already excluded. Existence of at least one nearest point follows by compactness. This proves the unmarked two-sided radius $.430$ independently of any comparison to the old seed.

The radius-$.45$ protected disk, the moving graph bounds $h_0=.00000722,\eta=.00048,K_h=.046$, and the unaffected outer material collar are unchanged. The proof of R1217 §5 applies to this very unmarked static field with $r_*=.430$: all ordered support-to-outside chords have old length at least $.33$, the other two cases are the old parallel estimate and the convex plane graph Taylor bound. Its marked two-sided radius at every phase is at least
$$
 \min\left(.430,1/.046,\,
 \frac{(1-.00000722/.33)^2}{1/.430+2(.00048)/.33+
                                2(.00000722)/.33^2}\right)>.429 .
$$

## 4. Diameter, material witnesses, and the scope of the correction

At any neck height the circumradius is bounded by $2-(2-R_0)\lambda+.00002$. This follows by the Minkowski support interpolation of the ellipse and circle, followed by a disk addition of radius $-a$. If $w\le.65$, combine the radius bound $2.00002$ with that vertical height. For $.65\le w\le1.05$, (1) and $\lambda(H)=1$ give $\lambda\ge1-1.15(H-.65)>.304$ and radius below $1.862$. For $w\ge1.05$ one has $\lambda>.764$ and radius below $1.652$. In all three ranges the squared horizontal bound plus the squared greatest associated height is less than $2.14^2$, with room exceeding the marker displacement. On the round fillet its coordinates are the sum of a vector of length $R$ and the meridional inner-center vector of components $R_0-a-R\cos\theta,\ z-R\sin\theta$. These are nonnegative and bounded by $R_0-R,\ H+e$, respectively, by the integrated turn formulas in R1220. Thus even including the flat disk and the $7.22\cdot10^{-6}$ mark, the norm there is at most $R+\sqrt{(1.543-R)^2+(H+e)^2}+.00000722<2.14$. This proves $D_0<4.28$ including all possible diagonal chords. In particular the just-proved radius exceeds $.1D_0$.

The original material flow sends the protected pair $q=0,\pi$ to the opposite minor-axis tips at $t=1$. Their chord lengths change from 4 to 2, giving $\delta_{\rm mat}\ge1$ even after minimization over $E(3)$. The four distinguishable noncoplanar upper markers are the only points whose actual second fundamental forms have the four exponents less than 1 from R1220. The new neck clock is $C^{2,1}$. A rigid map between the endpoint images, allowing reflections, must induce the true quarter-turn on the four markers and hence everywhere, contradicting the preserved midplane ellipse. Compactness again gives strictly positive shape-quotient distance. These claims transfer to new corrected fields only under the corresponding stated embedding, marker and same protected-material hypotheses; their diameter and normal chords need independent bounds.

The full-reference angular row and both complete round tails now have zero analytic residual. The elliptical waist holds little focal margin but was kept pointwise in the static seed. Inside the free neck (3) ordinarily has $V\ne0$ along the circumference, and the large directional changes in $U$ still contribute to the longitudinal row. A truly qualifying fixed metric requires reducing those two errors together with all three spatial components available, or another explicit physical construction. The two choices in (6) are distinct fully specified comparisons; their quoted finite error bounds are not an iteration to zero on a single frozen metric.
