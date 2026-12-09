# Complete regular temporal-diagonal propagation and a spectral buffer

At the R607/R609 lock the regular potential in either one of the two temporal diagonal blocks generates a unitary evolution on **all** its optical orders, including its one mean mode. In the original positive Wronskian diagonal \(D\), its complete half-weight amplification is below **36703**, and its half-weight commutator is below **29131**. These estimates keep low orders throughout time. A buffer estimate below compares this evolution with a Galerkin evolution without discarding any intervening visits to low orders.

The calculation concerns the regular temporal diagonal block. Opposite temporal signs, the pure shear, the original polar graphs, the material finite block and the two gauge/phase rows still require their own estimates. A numerical bound for the buffer also requires the stated weighted **parent** operator, including its two different-foot blocks.

## Full temporal diagonal block and exact half weights

Let \(\rho\) be fixed. Use the actual positive diagonal \(D_j=W_j\), with \(D_0>.63\) and \(D_j\ge6|j|\) for nonzero orders. After extracting these diagonal factors, write the real regular potential generator as
\[
 A(t)=D^{-1/2}M(t)D^{-1/2},\qquad M(t)=M(t)^*.
\]
The evolution \(U(t,s)\) solves \(\partial_tU=i\rho A(t)U\). The variable \(t\) here is material time, not optical time. Both angular-sign groups have a common physical height output on each material leaf; their cross term is retained in \(M\).

For every real \(\kappa\ge0\) the actual Jost amplitude has
\[
 |a_\kappa|\le1+\frac5{36(1+\kappa)}\le\frac{41}{36}.
\]
The variable-height evaluation argument of the [true Jost dictionary](2026-12-09-e68bc6c3-R617-equal-foot-jost-dictionary.md) applies also at zero. On either angular-sign group, its complete norm before the \(D^{-1/2}\) factors is at most
\[
 B_0=\frac{41}{36}\,
       \frac{1+.791509/(6\sqrt2)}{\sqrt{.754}}.
\]
Assign the single mean mode of this temporal block to either group. Its angular carrier is constant, so that choice changes no evaluation. The two input groups are orthogonal; their physical outputs need not be. Their sum therefore has norm at most \(\sqrt2 B_0\). The full material integral
\(\int\|\ell U_{\rm reg}\|_\infty\,dt<2811.284\) gives
\[
 \mathcal M_0:=\int\|M(t)\|\,dt
 \le 2 B_0^2(2811.284)<11561.                         \tag{1}
\]
This is the complete matrix, including its different-foot entries. It is not the sum of just two separate diagonal foot estimates. The [material-leaf flux construction](2026-12-09-e68bc6c3-R617-material-slice-jost-shear.md) fixes the time variable and Wronskian normalization.

For any positive diagonal \(D\ge d_0I\) and integrable bounded self-adjoint \(M\), the generator \(A\) is bounded and self-adjoint. Thus \(U\) is unitary. Moreover
\[
 [D^{1/2},A]=MD^{-1/2}-D^{-1/2}M=:C(t),\qquad
 k(t):=\|C(t)\|\le2\|M(t)\|/\sqrt{d_0}.              \tag{2}
\]
The exact commutator identity is
\[
 [D^{1/2},U(T,t)]
   =i\rho\int_t^T U(T,s)C(s)U(s,t)\,ds.             \tag{3}
\]
Consequently
\[
 \|[D^{1/2},U(T,t)]\|\le\int_t^T k(s)\,ds,
\quad
 \|D^{1/2}U(T,t)D^{-1/2}\|
 \le1+\frac1{\sqrt{d_0}}\int_t^T k(s)\,ds.           \tag{4}
\]
The same relative bound holds with the two half weights reversed, by applying the result to the adjoint evolution. Equations (2)–(3) first hold on finite diagonal cores. The bounded commutator with \(D^{1/2}\), integrable in time, gives invariance of its domain; equivalently use bounded resolvent regularizations and pass to the closed graph. No norm of \(D^{1/2}U D^{1/2}\) alone is asserted.

For the actual \(d_0=.63\), (1)–(4) imply
\[
 \int k<29131,\qquad
 \|D^{1/2}U D^{-1/2}\|,\ \|D^{-1/2}U D^{1/2}\|<36703. \tag{5}
\]
These decimal bounds use exact rational cross multiplication. Specifically
\(1414213562373095/10^{15}<\sqrt2\) and
\(793725393319377/10^{15}<\sqrt{.63}\); both are checked by squaring. Substituting the first lower bound in (1) gives the rational upper bound
\[
 \frac{813388290582734008820004488786374287479200000000000000000}
 {70357247999999995144223464203785961600000000000000000}<11561.
\]
Then \(23122/(793725393319377/10^{15})<29131\) and
\(1+23122/(63/100)<36703\). Thus no floating-point rounding is used for the three claimed constants.

## Buffer theorem on the complete parent space

Let \(K_j=|j|\), including \(K_0=0\), and let \(L,J\) be integers with \(1\le L<J\). Put
\[
 P=1_{\{K\ge L\}},\quad Q=I-P,\quad E=1_{\{K\ge J\}},
\]
\[
 d_L=\inf_{K_j\ge L}D_j,\quad
 \overline d_L=\max_{K_j<L}D_j,\quad
 R_J(a)=\sup_{K_j\ge J}\sqrt{D_j}e^{-aK_j}.
\]
Assume \(a>0\), \(R_J(a)<\infty\), and the two similarities
\[
 M_-(t)=e^{-aK}M(t)e^{aK},\qquad
 M_+(t)=e^{aK}M(t)e^{-aK}
\]
extend to bounded operators with integrable norms on the **full** parent space. On finite diagonal cores they are adjoints of each other. Define
\[
 A_\pm=D^{-1/2}M_\pm D^{-1/2},\quad
 c_a(t)=\|QA_-(t)P\|,\quad
 g_L(t)=\tfrac12\|P(A_-(t)-A_+(t))P\|,
\quad G_L(t)=\int_0^t g_L(s)\,ds .
\]
Let \(V(t,s)\) be the Galerkin evolution on \(P\mathcal H\), generated by \(i\rho PAP\), and regard \(VE\) as a vector in the full space. Then
\[
\begin{split}
 &\|D^{1/2}E[U(T,0)-V(T,0)]ED^{1/2}\|\\
 &\quad\le e^{a(L-1)}R_J(a)
 \int_0^T
 \left(\sqrt{\overline d_L}+\int_t^T k(s)\,ds\right)
 c_a(t)e^{G_L(t)}\,dt .                             \tag{6}
\end{split}
\]
The difference extends to a bounded operator in these two exterior half weights. The estimate includes arbitrarily many low-order interactions after departure from the Galerkin space.

To prove (6), use the exact full-space identity
\[
 (U(T,0)-V(T,0))E
 =i\rho\int_0^T U(T,t)\,Q A(t)P\,V(t,0)E\,dt .      \tag{7}
\]
The full \(U(T,t)\), rather than another compression, is essential. By (3) and unitarity,
\[
 \|D^{1/2}EU(T,t)Q\|
 \le\sqrt{\overline d_L}+\int_t^T k(s)\,ds.          \tag{8}
\]
Meanwhile the conjugated Galerkin evolution satisfies
\[
 \|e^{-aK}V(t,0)e^{aK}\|\le e^{G_L(t)},
\]
because its generator has Hermitian part of norm \(g_L(t)\). Finally factor the other term in (7) as
\[
 QAPVE D^{1/2}
 =e^{aK}Q A_-P
   (e^{-aK}Ve^{aK})E e^{-aK}D^{1/2}.
\]
The first factor on \(Q\) costs at most \(e^{a(L-1)}\), and the last costs \(R_J(a)\). Combining this with (8) proves (6). Infinite similarities are justified by finite cores and their uniform norm bounds, or by the closed weighted sequence spaces. The integrable majorants make both limits valid.

A directly usable scalar version is obtained by putting
\(\mathcal M_\pm=\int\|M_\pm(t)\|dt\):
\[
\begin{split}
\text{right side of (6)}\ \le\
 &e^{a(L-1)}R_J(a)\,
 e^{(\mathcal M_-+\mathcal M_+)/(2d_L)}
 \left(\sqrt{\overline d_L}+\frac{2\mathcal M_0}{\sqrt{d_0}}\right)
 \frac{\mathcal M_-}{\sqrt{d_0d_L}} .              \tag{9}
\end{split}
\]
The large low-order mass appears polynomially. The exponential uses the retained lower weight \(d_L\), not \(d_0\). The exact \(W_j\) determines \(\overline d_L,R_J,d_L\); replacing \(W_j\) by \(6|j|\) in upper bounds would not follow from its known lower bound.

## How the estimate enters this problem

For one Hardy angular group on a fixed true material foot, Toeplitz factors can be conjugated by shifting their angular variable. The opposite angular group uses the opposite shift. However the full temporal diagonal block also has cross entries between two distinct feet. Its \(M_\pm\) bounds do not follow merely from the same-foot multiplier norm. They must include the complete characteristic pullbacks, Jost amplitudes and those crossing entries, or be measured for the full parent matrix with an explicit infinite tail. No analytic estimate on a tilted, constant-optical-time slice of a merely radial \(C^2\) field is assumed here.

The original endpoint Gamma maps commute with the angular projections and scalar \(D\). Once (6) has an actual numerical right side, those maps cost at most their product \(\sqrt3\). A different exterior weight is converted using its actual diagonal ratio to \(D\); the R518 row multiplier and the R548 weak remainder remain separate. The [signed weighted-commutator formula](2026-12-09-e68bc6c3-R617-signed-primitives-and-weighted-commutators.md) still retains its Hardy-boundary commutator. A buffer argument can bound a discarded boundary only when its entire weighted factorization has been supplied.

Thus (5) is an unconditional bound for the specified complete regular diagonal evolution. Equations (6)–(9) are a proved quantitative comparison with explicit remaining input. They do not convert the existing high Galerkin log bound into the full two-temporal-sign propagator or the continuous meridional inverse without pricing the other blocks.
