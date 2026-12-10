# One physical zero-Gauss graph between the two actual turns

Fix the R607 metric and the middle circle $m=5.45176731631273$. Give the Cauchy problem there the actual R607 height and its radial derivative. The same periodic solution of the unprojected Gauss equation is a scalar graph on the closed negative annulus, including both true turns. At each turn it continues to the elliptic side on some open collar. Both continuations use the Cauchy values **of this middle solution**.

Use $z=(v_t/w,v_\theta/w,\sqrt W)$, $q=-w C/\sqrt W$, $d=1/q$, $c=-M/C$, $k=u'>0$ and $s_\pm=c\pm\sqrt k\,d$. A subscript $A$ denotes the locked reference scalar. Put $E=\max_\pm\|s_\pm-s_{\pm,A}\|_\infty$ at equal physical angles and $Z=\|z-z_A\|_\infty$ with the Euclidean fiber norm. Bounds in the table apply throughout the indicated leg, up to its actual endpoint.

| Middle data | Leg | $E<$ | $d>$ | $Z<$ | $\sqrt W>$ |
|---|---|---:|---:|---:|---:|
| R607 height and radial derivative | South | .00034757 | .188413 | .00084456 | .79288 |
| Same data | North | .00008681 | .191314 | .00011235 | .79361 |
| Open data below | South | .00109760 | .188294 | .01281447 | .78091 |
| Same open data | North | .00013774 | .191288 | .01033870 | .78338 |

The open data are consistent analytic periodic real Cauchy data of the same reflection class and metric, with $E_m<10^{-5}$, $|d_m-d_{A,m}|<10^{-5}/.393$, $\max_i\|d_m\partial_\theta s_i(m)\|_\infty<6$ and $Z_m<.01$. In particular these conditions hold if the height, both normalized first derivatives, mixed Hessian and angular Hessian differ from R607 by less than $9\,10^{-7}$ on the physical angular strip of width .0009. The estimates at the end of the [northern graph proof](2026-12-10-e68bc6c3-R634-a-physical-zero-gauss-graph-from-the-middle-through-the-actual-northern-turn.md) give $|\delta d|<15.4(9\,10^{-7})$ on the real circle. The radial Hessian of the new field is determined by its own equation and initial $C<0$.

## Signed comparison on each whole time cell

Write $\sigma=-1$ south and $+1$ north, $h=|\Delta t|$, $S_i=s_{i,A}$, $P_A=S_+S_-$ and $A=u/2+k'/(4k)$. Until a first loss of projection, the material characteristic with velocity $s_j$, $j\ne i$, gives the exact difference equation in increasing $t$,
$$
 (\partial_t+s_j\partial_\theta)e_i
 =-u(1+2P_A)e_i-(\partial_\theta S_i+uS_i^2)e_j
 +A(e_i-e_j)-g_{i,A}
 -u(S_j e_i^2+2S_i e_i e_j+e_i^2 e_j).
$$
These identities and the frame equations hold for the same physical scalar. [Curvature equations and reconstruction](2026-12-10-e68bc6c3-R634-curvature-evolution-and-reconstruction-of-the-same-physical-scalar.md)

Use the upper logarithmic rate
$$
 G_\sigma=\max_i\sup_\theta\{-\sigma u(1+2P_A)+|\partial_\theta S_i+uS_i^2|\},
 \qquad B_\sigma=2(\sigma A)_+ .
$$
The absolute off-diagonal term is formed at a single physical angle before taking a supremum. Multiplying the difference-row matrix by $\sigma$ gives logarithmic norm $2(\sigma A)_+$ in the maximum norm. To bound $\sigma k'/k$, divide its numerator upper bound by $k_{\rm hi}$ when that upper bound is negative, and by $k_{\rm lo}$ otherwise. A denominator used by this rule is strictly positive on the tape. The last root cells have the favorable sign. The proof only follows $k>0$ as far as the actual turn; bounding a rate on the whole enclosing cell covers every shorter final piece.

The forcing is the actual off-equation term of the reference,
$$
 g_{i,A}=-F_{A,\theta}/C_A^2+F_A C_{A,\theta}/C_A^3
 -u c_A F_A/C_A^2\mp\sqrt k\,d_A F_A[u/C_A^2+p_A/(C_AW_A)] .
$$
The physical time bands bound the full real $F_A$ and its analytic continuation at $|\Im\theta|\le .0018$. For the derivative use the latter peak divided by .0018. On each original force interval include the R497 reference peak after reducing the first two difference terms by the proven $e^{-294r},e^{-288r}$ at $r=3|\Im\theta|$. This uses all six terms and the full moving-root shoulders. The two coefficient multipliers of $|F_A|,|F_{A,\theta}|$ are columns 14,15 (zero-based) of the physical slope table. [Time bands, reference peaks and their two refinements](2026-12-08-e68bc6c3-R607-time-integrated-negative-gauss-residual.md)

On the common refinement take $m_0\ge\max_i|S_i|$, $f_0\ge\max_i|g_{i,A}|$ and let $b=E_0+.002$ from the preceding upper bound. Write
$$
 g=(G_\sigma+B_\sigma)_++u_{\rm hi}b(3m_0+b),\qquad
 E_1=(E_0+hf_0)e^{hg}.
$$
$E_1<b$ on every cell in all four comparisons. The first-crossing argument makes $E_1$ an upper bound on the entire cell. The sums of $hf_0$ are below .000021233 south and .000066292 north. On the unperturbed data the respective sums of $hg$ are below 4.31745 and 1.62778. Transport the source in its actual position in the sum. Multiplying the combined source integral by the growth of the whole southern leg would discard this information.

## Density and the physical frame

Put $s_*=m_0+E_1$ and $p_*=\sup|P_A|+E_1(2m_0+E_1)$. In the true curvature coordinate, $P=s_+s_-$, $\mathcal B_Y=u(P-\langle P\rangle)$ and $(\log\bar q)'=u\langle P\rangle$. For $L_i=\partial_Ys_i$ the diagonal before mixing is $-u(1+3P-\langle P\rangle)$, with off-diagonal $-u s_i^2$. The outgoing upper rate of $L=\max\|L_i\|_\infty$ is consequently
$$
 R_\sigma=B_\sigma+u_{\rm hi}\big(4p_*+s_*^2+\mathbf1_{\sigma=-1}\big).
$$
Advance the upper $L$ by $e^{hR_\sigma}$ and the lower $\bar q$ by $e^{-hu_{\rm hi}p_*}$. Their quotient bounds $\ell=\|c_Y/\bar q\|$ on the entire cell. At the exact middle, $Y_\theta=q_A/\bar q_A$, so $L_m=\bar q_A\max_i\|d_A\partial_\theta S_i\|$. The slope table integrates $\bar q_A$ using physical measure, with density $3/J$ in the balanced angular coordinate of Jacobian $J$. The separate enclosing cells on the south and north give initial $(L_{\rm hi},\bar q_{\rm lo})=(2.087754,.8974145),(2.106092,.8959025)$. For open data advance $L/\bar q_m,\bar q/\bar q_m$ starting from $6,1$; their quotient has the same units.

Writing $a=u_{\rm hi}p_*$, integration of $D_{\mathcal B}d=c_Y/\bar q-uPd$ gives the lower bound $d_{0,\rm lo}e^{-ha}-h\ell$ as long as it is positive. More generally, comparison with the solution of $\dot x=-ax-\ell$ from a positive lower endpoint up to its first zero justifies use of this lower bound whenever it is positive. Independently, where $k_{\rm lo}>0$, $d\ge \inf d_A-E_1/\sqrt{k_{\rm lo}}$. Use the maximum of the available lower bounds. If only the second is positive it gives the required continuation independently. The upper analogues are $(d_{0,\rm hi}+h\ell)e^{ha}$ and $\sup d_A+E_1/\sqrt{k_{\rm lo}}$. At launch $d_{A,m}\in[1/5.227,1.976]$. The global lower estimates in the table include the initial point and each complete cell. They do not require evaluating $1/\sqrt{k}$ in the uncertainty box of a root.

On the same real physical path $\theta'=c$, the frame equations have the common affine term $w(e_1+ce_2)$. The three entries of the skew matrix difference have bounds given by $0$, $\sqrt{k}\,E+|m_A|E+|b_A|$, and $q_A E$ where $b_A=\rho_A N_A/q_A$, $N_A=w^2F_A/\rho_A^3$. The real propagator is orthogonal in either time direction. Thus increment $Z$ by at most
$$
 2.70h\big[(\sqrt{k_{\rm hi}}+1.726(1.142)/\sqrt{.630}+1/\inf d_A)E_1
          +1.726\sup|F_A|/(\sqrt{.630}\,.386)\big].
$$
Finally $\rho\ge\sqrt{.630}-Z$. The preceding positive bounds and $\theta_Y=\bar qd$ preclude a first failure of the physical projection. The analytic continuation argument for the [curvature evolution](2026-12-10-e68bc6c3-R634-the-nonlinear-curvature-evolution-from-the-physical-middle-to-both-roots.md) uses bounded real speeds and their first angular slopes. The same bounds now hold for the open data up to both ends. The regular $(c,d)$ equations in that proof bound $d$ and the frame through each simple root without a characteristic-speed denominator. Compactness and the holomorphic inverse function theorem leave a positive physical angular width. On a smaller width the regular system gives a solution past each endpoint, since its principal and lower-order terms are analytic in the angular unknowns and smooth in time. A one-sided angular width or collar length for matching a separate positive solution must be estimated for that application.

## Two boundary data for the fixed positive receivers

With exact R607 middle data, put $g=v-v_A$ and $\Delta z=z-z_A$. At either physical turn the vector of normalized first-derivative differences has Euclidean norm at most $Z$. Along $\theta'=c$, $|D_c g|\le w(1+c^2)^{1/2}Z$, with $g(m)=0$. The southern and northern lengths are below $.78036$ and $.77916$, respectively, from the middle and root intervals. Using these bounds, $w<1.726$ and $\sup |c|\le\sup\max_i |S_i|+E$ with reference maxima $1.63255$ and $.82499$ from the two full slope enclosures gives the following physical endpoint data.

| Quantity | South | North |
|---|---:|---:|
| $\|g\|_\infty$ | $<.0021800$ | $<.00019636$ |
| $\|(g_t,g_\theta)\|_{L^\infty(\ell^2)}$ | $<.00145772$ | $<.00019393$ |
| $\|g\|_{H^{1/3}_\theta}$ | $<.002319$ | $<.0002200$ |

For the last line use normalized physical angular measure, the Fourier weight $(1+n^2)^{1/3}$ in the squared norm, and $\|g\|_{H^{1/3}}\le\|g\|_2^{2/3}\|g\|_{H^1}^{1/3}$. These are height and slope errors against the two R607 wings at their actual physical turns. Imposing their full nonlinear Poisson response, polar conditions and prescribed rotation is the remaining boundary problem.

The [integer comparison](r508_physical_material_integral/r634_rational_two_physical_cauchy_legs.py) checks the four strict speed, frame and density bounds directly from the unchanged slope enclosure and force tape. It represents all dyadic inputs by enclosing integers in units of $10^{-42}$, rounds every signed product and quotient outward, and brackets square roots by integer square roots. For $0\le x\le1$ it sums the exponential through degree 30 and adds twice the first omitted term as an upper remainder. Bisection and reciprocal intervals handle larger and negative arguments. Each source intersection checks both endpoints against all three partitions. It also reports the lower density on **every cell intersecting** the true root box, and integrates the height error on the same cells. Invoke it with the same three arguments as the floating comparison.

Run the [physical slope enclosure](r508_physical_material_integral/r634_original_physical_curvature_slopes.py) with the original scalar directory, R607 clock and 2048 angular cells. Run the [two directed-leg comparisons](r508_physical_material_integral/r634_physical_cauchy_graph_gate.py) with the resulting 3484-by-24 table, the same clock and the original Gauss bundle. Run 48621000607, artifact 16441217131 contains the non-repository table (SHA256 ff832e0317f504dbe70be15e72a8cfee4f73340f649110204bb67a5406d7586c) and output (SHA256 bef8fd8c22c86e2406065bf4fdaf4afab4963c09dfe19d7e7eda802a573fbda6). The original inputs and their hashes are specified by those programs, the northern graph proof and the time-band source above.


Run 48623499954, job 149427837086 used the integer comparison with the same inputs, CPython 3.12 and NumPy 2.3.5. Its standard output with the final LF has SHA256 982430f64e15c6f59260dc16096162f55a868f6bf0c2100bff6561279dc31c6d. For the exact middle data the density lower bounds restricted to the two root boxes are greater than .42097329 and .84129740 respectively. The integrated height bounds reported there are below .00019581 and .00004327. Indeed on each refined cell the comparison integrates its own local upper bound on $w(1+c^2)^{1/2} Z$, using the enclosing coefficient cells and the propagated frame upper bound at the far edge of that cell. These sharpen the first line of the last table for the exact middle input. The open-data height integral only estimates change from the initial height difference.
