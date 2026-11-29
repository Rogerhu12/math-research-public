# R150. The same planar-waist, exact-rotation solution reaches the complete positive collar and its true 129 body port

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved.** The genuine solutions from [the simultaneous planar-waist and full-rotation theorem](R150-nonlinear-same-planar-waist-and-full-rotation-through-the-true-turning-circle.md) continue through the *entire* original positive collar from the turning radius $r_*$ to the body cut $b_*$. The full raw $10^{-4}$ geometric comparison persists in the original moving angle. The axial waist is unaltered, and the folded return depends only on the inner negative side, so its exact target conjugacy persists. At the body cut the actual nonlinear low129 state is within $1.83\,10^{-9}$ in raw $L^2$ of the original selected linearized mixed collar solution with its **own** genuine root/cut data and original raw forcing. These incoming/outgoing traces are not identified with those to be produced by the still unsolved regular outer positive body and cap.

Put $T=9\,10^{-6}\ge b_*-r_*$, $h=\widehat Q-Q_b$ and $A_b=DF(Q_b,\nu_*)$. Because the parameter change is supported on $[1/20,9/50]$, all positive metric coefficients coincide exactly with the previous selected ones: the original turning radius, body cut, slopes and physical boundary conventions apply. The solution itself changes, so the old true positive trace is not used as initial data. Use [NC](R150-nonlinear-exact-entire-root-collar-and-actual-129-port-quadratic-error.md) for the proven Volterra and mixed linear estimates and [CT](R150-finite-actual-129-coordinate-true-root-to-body-Cauchy-transport.md) for its original linear isomorphism.

## Actual nonlinear continuation at its own turning trace

At $r_*$ the new theorem gives real component errors $\epsilon_1=2.86\,10^{-6}$, $\epsilon_2=.000078$ and the whole ordinary components of $\widehat Q$ have analytic modulus $<7$ on width $\sigma=.00133$. To bound the selected trial itself there, its real component supremum is $<7.002$ and the angular derivative has Wiener bound $<5.438$ with physical support through 384. Thus its modulus there is $\le7.002+\sigma(5.438)e^{384\sigma}<7.015$. For each component of the difference one can therefore use a strip upper of 15. With $s=.0001$ the three-lines inequality and analytic Cauchy estimate give
$$
     H_i=\epsilon_i(15/\epsilon_i)^{s/\sigma},
       \qquad H_1<.00000916,\quad H_2<.00019472,\qquad
          \|\partial_\phi^n h_i(r_*)\|_\infty/n!\le H_i/s^n
                         \quad(n\ge1).                                \tag{1}
$$
The sharpened $n=0$ costs are the $\epsilon_i$ themselves.

Take $Z_0=.00005$, $Z(r)=Z_0-1.40(r-r_*)$, $w=\mathcal A_z(h)$ in NC's angular Taylor majorant. The initial root radius from (1) is new. For the original finite coefficients AC already bounds $\mathcal A_z(Q_b)<7.002$, $\mathcal A_z((Q_b)_\phi)<5.6$ on every core row for $z\le.000056$; this covers $Z_0$ as stated. The measured principal controls are $1.307$ for the off-diagonal matrix and $.022e^{768z}$ for the scalar drift. With $B=4.730,G=13.862$ the full first-order coefficient in the Volterra majorants at $w\le.001$ is
$$
 1.307+.022e^{768Z_0}
                  +[(\pi/8)2B(2(7.002)+.001)+G](.001)<1.40 .
$$
The remaining coefficient is bounded by $1800w$ and $\mathcal A_z(f_b)\le g(r)e^{1152z}$, $\|g\|_{L^2_r}<1.166\,10^{-6}$, as in AC/NC. Along $Z(r)$ the uniform finite-order majorant is consequently
$$
 w\le e^{1800T}[\epsilon_2+H_2 Z_0/(s-Z_0)
                         +e^{1152Z_0}\sqrt T(1.166\,10^{-6})]<.000278.
$$
This strictly closes the analytic Volterra construction; $Z(r)\ge.0000374$. All original radial interfaces and both means enter exactly as in NC. In particular this proves genuine two-sided continuation at $K=0$ before comparing its real components.

For the real comparison keep the independent off-diagonal angular principal as in NC.4. With $x=1.307T/s=.11763$ its chronological homogeneous evaluation has component upper
$\epsilon_i+(H_i x^2+H_{3-i}x)/(1-x^2)$, by exact alternation of off-diagonal factors. At any source radius the required Taylor radius for that propagation is $\le1.307(b_*-r)$, at least $.0000374$ below the corresponding $Z(r)$. Hence $\partial_z w\le.000278/.0000374<7.44$. The remaining first-order coefficient there is at most $.022e^{768Z_0}+[(\pi/8)2B(2(7.002)+.000278)+G](.000278)<.0413$. The common inhomogeneous real contribution is thus less than
$T[.0413(7.44)+1800(.000278)]+e^{1152(1.307T)}\sqrt T(1.166\,10^{-6})<.0000073$. Combining the two terms gives on the entire collar
$$
        \|h_1\|_\infty<.0000336,\qquad \|h_2\|_\infty<.0000892.           \tag{2}
$$
The selected-to-raw transfer costs $<2\,10^{-9}$ and both components retain the actual target ball. The normalized angle and radial frame extend from the same canonical waist world as on the negative interval; by compatibility no independent angular isometry or translation enters.

## Physical mixed response at the cut

Put $\delta=.00009$. The original selected equation for $h$ is
$h_r=A_b h-f_b+N$ with the complete quadratic remainder of NC.6--7, since the positive metric has not changed. From (2), each component is bounded by $\delta$ and its real angular derivative by $7.44$. The same actual constants $65.89\delta,\ 265\delta,\ 220\delta^2$ bound the angular multiplier, its differentiated scalar drift, and the remaining component terms, respectively (their displayed formulas in NC stay below these constants at this $\delta$). Therefore
$$
 \|N\|_{L^2_rL^2_\phi}<.000188,\qquad
 \sup_r\|\Pi_{\le k}N\|_2\le n_k=\sqrt2[4k(65.89)+265+220]\delta^2 .
$$
The full unprojected sup is at most $\sqrt2[65.89\delta(7.44)+220\delta^2]$. The small projected estimate is integration by parts on the finite **output**, leaving all high inputs and the ordinary mean. In particular $n_{64}<.000199,\ n_{256}<.000779,\ n_{448}<.001359$.

Let $h^{\rm lin}$ solve CT/NC's linear mixed collar system with the actual low129 root data of $h$, all its true low-to-middle root-even and unbounded Airy stable data, actual high $I_{\ge65}(b_*)$ cut inputs and original $-f_b$ source. The difference uses zero changes of every one of these ports and the full $N$. For the forced high-only state $Y_0=G_Y P_{\ge65} N$, its physical $L^2_r L^2_\phi$ norm is $<.433(.000188)<.0000815$. For the two necessary shell bounds $B_k=\sup_r\|P_{65:k}Y_0(r)\|_2$, apply the zero-port two-endpoint estimate NC.8 with $A_k=1.329(4)k+1.593,\ D_k=.022(4)(k+192)+1.593$. It yields
$$
 \begin{split}
 B_{448}&\le {2.416\over1-2.416 T A_{448}}
 [T(.001359)+\sqrt T D_{448}(.0000815)]<.0000363,\\
 B_{256}&\le {2.416\over1-2.416 T A_{256}}
 [T(.000779)+T D_{256}(.0000363)]<5.2\,10^{-8}.
 \end{split}
$$
The original true operator couples the second output only to modes through 448, which is why the first solved shell is sufficient there. The independent mean uses the original genuine short-row receiver, not the nonmean norm:
$$
 \sup_{[r_*,b_*]}\|P_{\mathrm{low129}}(h-h^{\rm lin})\|_2
 \le {T(.000199)+[T(24.121)+8.062\,10^{-8}e^{500T}\sqrt T](5.2\,10^{-8})
                \over 1-.00545226}<1.83\,10^{-9}.
$$
Thus the exact planar-waist and exact-phase field reaches the original regular-body entrance in the physical mixed variables of its real linear solver. Equality of its outer/incoming state with a cap-selected regular-body response is the next spatial matching requirement.
