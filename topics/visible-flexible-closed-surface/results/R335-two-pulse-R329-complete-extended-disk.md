# R335　以真实双脉冲把R329三重整盘延至26/25

**Proved for one actual filled disk.** Start with the R329 harmonic-nine filled disk, including its first macro annulus, outer radius $r_0=27/40$, and exact registered mean outer height $17/20$. Attach a nonrotational annulus on the fixed physical radial coordinate to $r_1=26/25$. Its terminal vertical third Fourier coefficient is in $[-1.303752\cdot10^{-5},-1.291406\cdot10^{-5}]$, over 26,000 times the magnitude at $r_0$. The complete filled disk is $C^2$, embedded, has physical reach $>.1329$, and has continuous relative Gram operator error $<7.759\cdot10^{-8}$ on its one piecewise-defined rotational metric. All calculations use the original R329 nonlinear correction at the inner physical mouth. The additional target outside that mouth is specified below. Two subsequent finite radial/harmonic refinements, fixing the same nonzero terminal vertical harmonic and the same metric, reduce independent sampled errors on the new annulus from $2.063\cdot10^{-9}$ to $1.044\cdot10^{-9}$. These two refinements do not inherit the initial field's continuous curvature or Gram bound.

## The exact continuation

All decimals defining the analytic radial profiles here are rational. Put $d=(r_1-r_0)/2$ and $w_b(r)=.000055(2r)^{-17}$. In each of the two intervals $[r_0+jd,r_0+(j+1)d]$, $j=0,1$, use local coordinate $t\in[0,1]$ and knots $0,.08,.29,.54,.76,1$. Put $w=w_b+p$. The six knot values of $p$ are $(l,l,h,h,n,n)$ with
$$
 l=\begin{cases}0&j=0,\\3\cdot10^{-6}\,12^j-w_b(r_0)&j=1,\end{cases}
 \qquad h=.025(2.1)^j,\qquad n=3\cdot10^{-6}\,12^{j+1}-w_b(r_0).
$$
Between knots interpolate by $S_5(t)=10t^3-15t^4+6t^5$ on the respective unit subinterval. Thus $w$ is strictly positive, $C^2$, and agrees with the exact continuation of the old macro on an open initial interval. The new target is $(1+w^2)dr^2+r^2du^2$, agreeing with R329 at the seam.

Let $F$ be the physical vertical third harmonic, and $S=w(rF'-9F)$, $U=S/8$. Retain the actual R329 linear-mode values before its mean and finite angular corrections, namely $F(r_0)=(e/2)(27/20)^9\cos\phi$ and $S(r_0)=-w_b(r_0)(e/2)(27/20)^9\sqrt{72}\sin\phi$, $e=8\cdot10^{-11}$, $\phi=\sqrt{72}\log(27/20)$. In physical radius integrate exactly the linear system
$$
 \left(\binom{F}{S}\right)'=\frac1r
 \begin{pmatrix}9&1/w\\-72w&-8\end{pmatrix}\binom{F}{S} ,
$$
where the prime differentiates the entire column. In particular $U'=-wF'$, $U''=-9w'F/r$, $F''=-w'S/(w^2r)$. These identities cancel the first-order metric terms of the three real cylindrical modes $(U\cos3u,-U\sin3u/3,F\cos3u)$.

With $g_0=(32/9)U^2+(9/2)F^2$, $e_0=(5/9)U'^2+F'^2/2$, set $H=\sqrt{r^2-g_0}$, $V=\sqrt{1+w^2-e_0-H'^2}$. The mean base is $(H e_r,Z)$ with $Z'=V>0$, $Z(r_0)=17/20$. Since $w,F,S$ agree with the R329 analytic continuation on an initial interval, the background radial two-jets agree there. R329 also has a finite nonlinear quintic field. Evaluate its exact jets at rational $R=27/20$ using R330's last-interval rational interpolation, scale to physical radius, and extend these three sets of coefficients by left Hermite quintics on $r_0\le r\le r_0+.018$, all three jets zero at the other end. Remove the constant vertical value from this lift, since the complete old mean has already been registered to $17/20$; retain its vertical constant derivatives. This yields an exactly $C^2$ join to R329 and changes nothing at $r_1$.

## Validated transfer of the actual threefold mode

The scalar initial values use 65-digit interval sine, cosine and logarithm. On each of the ten rational subintervals take 1024 equal cells. Enclose $w$ by separate monotone endpoint ranges for $w_b$ and the monotone quintic. Enclose $w'$ by differentiating and including the extremum of $S_5'$ at $1/2$ when present. These endpoints are rational before rounding outward. For a cell with $0<w_-\le w\le w_+$ choose a positive binary scale $c$ near $\sqrt{w_-w_+}$, transform the state to $(F,S/c)$, and form an interval matrix $A$ enclosing its actual coefficient matrix including the factor $1/r$. For cell width $h$, the ordered-integral expansion of the transition through order six is enclosed by
$$
 I+ hA+\frac{(hA)^2}{2!}+\cdots+\frac{(hA)^6}{6!}.
$$
The interval products permit independent values at ordered times; commutation of distinct point matrices is unnecessary. If $B=\|hA\|_\infty$, the omitted series has norm at most $B^7/[7!(1-B/8)]$, with $B<.12$ on every cell. Hulling each displayed increment with zero before addition covers every interior time of the cell. Propagate the endpoint enclosure, converting $S/c$ back to $S$ after each cell. Pointwise interval formulas on the interior states give
$$
 |F|<1.303752\,10^{-5},\quad |F'|<.000283879,\quad |F''|<.060123,
 \quad |U|<1.651\,10^{-8},\quad |U'|<2.081\,10^{-7},\quad |U''|<1.601\,10^{-5}.
$$
At the exit the propagated $F$ lies in the stated nonzero interval. The full intervals give $|w|<.052501$, $|w'|<2.56675$ and $V^2/w^2>.7912284$. The last quantity is computed from the stable formula
$$
 V^2/w^2=1+[-e_0+(2y-y^2-x)/(1-x)]/w^2,
 \qquad x=g_0/r^2,\quad y=g_0'/(2r).
$$
The same calculation gives $|H-r|<3.678\,10^{-10}$, $|H'-1|<1.567\,10^{-8}$, $|H''|<3.747\,10^{-7}$, $V<.052501$ and $|V'|<2.57619$. During native arithmetic every interval endpoint is rounded outward. The final nonnegative floating sums for the scalar Gram majorants, each containing fewer than 30 elementary operations, are inflated by $1+2\cdot10^{-14}$ and $10^{-290}$ after the outward products.

## Gram and reach of the entire extended disk

The actual tangents in the rotating basis are $(H'+U'\cos3u,-U'\sin3u/3,V+F'\cos3u)$ and $(-(8/3)U\sin3u,H,-3F\sin3u)$. The choice of $H,V$ cancels the angular diagonal means. The two linear background terms in the radial error are $2[(H'-1)U'+(V-w)F']\cos3u$. In the cross error divided by $r$, the otherwise-cancelled first harmonic is bounded by $[(8/3)|H'-1||U|+|H-r||U'|/3+3|V-w||F|]/r$, and the quadratic term by $[(8/3)|U'U|+3|F'F|]/r$. The oscillatory angular error, divided by $r^2$, is at most $[(8U/3)^2+(3F)^2]/(2r^2)$; the radial oscillatory quadratic term is at most $(U'^2+F'^2)/2$. The relative normalization factors $1/\sqrt{1+w^2}$ can only improve these absolute bounds. Their actual maximum diagonal plus cross on all cells is $<6.783\cdot10^{-8}$.

The left lift has first angular derivative $<9.388\cdot10^{-11}$ and first physical radial derivative $<3.202\cdot10^{-9}$ in Euclidean norm; its value is $<1.594\cdot10^{-11}$. These follow by summing R330's actual binary coefficients and their full rotating-frame frequencies against the absolute coefficients of the three Hermite polynomials and their derivatives. The background normalized tangent norms are $<1.002$. Adding all linear and quadratic Gram terms from the lift gives $<7.759\cdot10^{-8}$. The old portion retains the R329 estimate. This also proves immersion. Its additional annulus has $|X_{xy}|<1.040001$ and $.84998<z<.86918$, using $Z'=V$, the bounds on $F$, and the complete lift.

In material Cartesian disk coordinates the norm of the new horizontal derivative minus the identity is $<6.329\cdot10^{-7}$. To see this put $j_i=|(H-r)^{(i)}|+2|U^{(i)}|$, $0\le i\le2$, using the verified uniform envelopes. The fixed-frame horizontal frequencies have orders at most four. Hence the three polar-orthonormal horizontal Hessian entries are bounded by $j_2$, $4j_1/r+4j_0/r^2$, $16j_0/r^2+j_1/r$. The corresponding height bounds are $|V'|+|F''|$, $3(|F'|/r+|F|/r^2)$, $9|F|/r^2+(V+|F'|)/r$. These are the Cartesian Hessian entries in the radial and unit angular orthonormal directions, including the two material Christoffel terms. The lift contributes at most $5.077\cdot10^{-7}$ in the radial-radial derivative, $1.887\cdot10^{-8}$ in the mixed coordinate derivative and $5.630\cdot10^{-10}$ in the twice-angular derivative before conversion. Sum the two coordinate-output operator bounds using the maximum diagonal plus mixed bound. The new physical Hessian is $<2.638$ on every cell. R332 supplies $\|D X_{xy}-I\|<10^{-6}$ and $\|D^2 X\|<7.52$ over the old material disk in the same physical units. The joined domain of radius $26/25$ is convex. Integration over a straight material chord gives $|X(q)-X(p)|\ge(1-10^{-6})|q-p|$, proving global injectivity. For any unit proximal normal $N$ including outer-boundary conormals, $N\cdot DX(p)(q-p)\le0$ by the one-sided derivative test. Taylor's formula thus yields $N\cdot(X(q)-X(p))\le(7.52/2)|q-p|^2$. The global normal-ball inequality gives reach $\ge(1-10^{-6})^2/7.52>.1329$.

## Fixed-target physical refinement

Two R326-type nonlinear feedback solves modify all radial/circumferential/vertical Fourier position components on the new annulus. The mathematical quintic fields use the exact rational $r_0=27/40$ and $r_1=26/25$ as the first and last knots, with the generated binary knot values only in the interior. The solver and sampling observer round these two prescribed rationals to working precision. The stored left three jet coefficients vanish exactly and the stored terminal third vertical value correction is set to zero, so the actual endpoint conditions hold on these unrounded endpoint knots. They retain the complete original R329 portion and its left lift, with identical pulse parameters, outer material radius, and nonzero analytic $F(r_1)$. Independent shifted polar grids and 91 shifted angular values give $2.062177\cdot10^{-9}$ at 1101 radial knots and maximum cylindrical order 9, then $1.043883\cdot10^{-9}$ at 2421 knots and order 15. The first-order and nonlinear quantities on both grids are actual positions and relative Gram matrices. The independent observer consumes the rounded printed R329 correction at the left endpoint; R330's exact replacement is separately bounded, and the uniform theorem above uses the exact one. Neither row proves a zero-error limit. A physical connector from the W040 mother still requires its own full-target and geometric estimates.

Run `3f95_short_pump_enclosure.py --panels 1024 --data coarse.json --coeff coarse.npz` with the R329 coarse data. Use `3f95_short_pumped_port.py port.json extended.json` for the sampled port, then `3f95_short_pump_feedback.py port.json output.npz --panels 100 --order 9 --steps 10` and `--panels 220 --order 15 --steps 18` respectively. The scripts use their original sibling dependencies. The interval sum uses the true rational radii; the printed outer PVA is a numerical evaluation. For the feedback runs the little-endian binary64 SHA-256 of radii, correction positions, first and second derivatives respectively are

- Coarse: `9f36f3892576c5fc4047a95d24b3695809cb4a9352a1b6a0d782a1f54c31ae99`, `8c8ca339ccc39a1c4f267411d5d8f5742020b83145c84b69a9503b5fbe641401`, `4860ee54a0d506b482cd2bb711e6f7ab750f11a609e2f799ae34cd181ed78332`, `754b529ee08d128e71a9b97de79c75b8a76faab53ea5bd898f5f0968aaebc302`.
- Fine: `5652e430fce9d77968a7dfe793af55bbd61bc5fbd5b1f4c21441f1e2cc82ae41`, `5f8199961cfe906d8c10b36d3524926540ba4234de9733983ea32f87b1d6829d`, `4e7decda6ab380e19ce93b782500a24c25cac835aa87a64530aefce9273e79f8`, `57d5304ba9eb03f2ba2bf4c64453c34657d928efa3e672f956fed940a5e7c7e4`.

## 实际检查与身份

根以原R329粗层的四个数组逐个重核，其SHA与R329/R332完全相同；独立重跑1024面板的有向ODE、准确左口提升与整个凸材料盘的Hessian计算，输出SHA-256为 `3728816c2af210ecad5309ac286ef9048cb0658c39ef03d1ed85b78584fb596b`。连续Gram严格上界为7.758596528747293e−8，新段物理Hessian<2.637691，整个填盘reach>.1329。此处只延长已有填盘；它与中央之间的桥尚须用新的真实口求解。
