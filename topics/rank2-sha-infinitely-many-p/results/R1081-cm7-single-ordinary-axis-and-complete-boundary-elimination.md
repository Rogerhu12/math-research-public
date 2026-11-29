# R1081续：Elimination of auxiliary boundaries on one original ordinary axis

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**已证明的是以下完整恒等式及其所明示的后果。** 固定曲线输入见[CM−7原曲线、角色与旧上同调](../notes/2026-11-29-cm7-real-characters-and-old-cohomology-line.md)。坏通常 Sha 到原完整双杯积消失的包含仍未证明，主目标未完成。

本文接续[R1081全迹](R1081-cm7-two-isogeny-full-traces-and-miller-return.md)，所有符号保持其真实定义。

Keep all curves, frames, functions, $c_\kappa$, $T_0$, and the auxiliary $\lambda,C$ from the full physical trace, with $q=\mathrm N\lambda$, $p\parallel q-1$ and $\ell(\pi)\ne0$. Let $H\subset\mathbf F_q^\times$ have order $p$, $H'=\ker\ell$ have order $m=(q-1)/p$, and choose a generator $r$ of $H'$. Choose a degree-one prime ideal $(\eta)$ of $K$, prime to all previous conductors, with
$$
 \eta\equiv r\bmod\lambda,\qquad\eta\equiv1\bmod 8\mathfrak f_B,\qquad
 \eta\bmod(\pi,\beta)=(u,v),\qquad u,v,uv\ne1.
$$
Here $(u,v)$ means the pair of the two separate reductions in $\mathbf F_p^\times$; both components are nonzero. These finitely many prescriptions are compatible by CRT and primes in the indicated ray class have positive density. Degree-one primes suffice by omitting the degree-two primes, which have Dirichlet density zero. The class number one and the congruence defining the chosen generator ensure its physical multiplier really is $\eta$. Its rational norm $l$ is prime and $p\nmid l(l-1)$. On both places above $l$ the twist $\theta$ is trivial, since $\eta\equiv1\bmod8$, and the finite CM character is trivial on $\eta$. The eigenvalues on $d(-1)$ are $v^{-1},u^{-1}$, neither one. The excision map from old integral $H^2(d)$ on adjoining these places is therefore injective. This leaves the Picard part intact; an equality in the generic-field Brauer group alone would be insufficient.

Choose any positive $s_0$ prime to $p$ divisible by $p-1$, $m$ and $(l-1)l^{m-1}$. Put $n_j=\pi^{s_0j}$ for $0\le j<p$. Then $n_j\bmod\lambda$ runs through $H$ without repetition, since $s_0$ is prime to $p$ and $\ell(\pi)\ne0$. Each $n_j$ acts trivially on $B[\eta^i]$ for $0\le i<m$, on the $8\mathfrak f_B$-labels and on $B[\beta]$. At $A\in B[\pi]$ we only need the actual translation invariance of $f$ under this group. The elements $n_j/r^i$ give every nonzero $\lambda$ label exactly once, with $\ell(n_j/r^i)=\ell(n_j)$.

Normalize $\Psi_\alpha$ to have divisor $\sum_{Z\in B[\lambda]}[Z]-q[O]$, choosing any tangent scalar. The following is the full original derived cup, with the only varying point of the right side lying on the research $\pi$ tower:
$$
 \sum_{t\ne0}\ell(t)K(t)=
 -{c_\kappa\over16}
 \sum_{i=0}^{m-1}\sum_{j=0}^{p-1}\ell(n_j)
 \sum_{J\in B[\pi^{s_0j+1}]/G_M}\sum_{a,b\ne0} r_a m_b
 \operatorname{Cor}_{M(J)/M}
 \left\{U\big(\beta(\eta^i J+aA)\big),
        \Psi_\alpha(T_0+4J-4bB_p)\right\}. \tag{Q}
$$
There is no free auxiliary torsion point in either slot. The parameter $\eta$ acts as an actual $\pi$-adic unit on $J$ and none of its kernel points has been deleted.

Indeed over $L=M(C)$ take the ordered triple
$$f([n_j]P),\quad g([\eta]^iP),\quad\psi_C(P),\qquad
 \operatorname{div}\psi_C=q[C]-q[O].$$
Use the same good proper integral model, now also inverting $l$. Distinct supports stay separated by the primitive odd marking and primitive $8$-part. The Fourier labelling is unchanged by $\eta$. At $C$ the transferred cup is $q K(n_j/r^i)$; the $O$ term is independent of $j$ and vanishes after the sum with $\ell(n_j)$. On the entire second divisor a point $v_0$ satisfies $\eta^i v_0=T-h_4-aA+dB_p$. Its components have orders dividing $8\mathfrak f_B$, $p$ and $\eta^i$. Consequently $[n_j]v_0-v_0\in B[\pi]$, even for the new primitive $\eta^i$-subdivisors. At each such closed point $f(n_jv_0)=f(v_0)$, while the $\psi_C(v_0)$ and geometric multiplicity are independent of $j$. Their $j$-weighted contributions vanish before any transfer or division.

On the first divisor the points are $C_8+h_4-bB_p+J$, $J\in B[\pi^{s_0j+1}]$. The first multiplicity is $\kappa(h_4)m_b$. In $g(\eta^i P)$ the $\beta$ kills the term coming from $bB_p$, and the eigenvalue $\kappa(h_4)^{-1}$ cancels the multiplicity. The full $h_4$-sum in the last slot is the $[4]$-norm $\psi_{4C}(T_0+4J-4bB_p)$ up to a constant killed by $\sum_bm_b=0$. Projecting $t_{C_8}Y_\kappa$ gives $c_\kappa U/16$, with its actual inverse weight $r_a$. The extension by any $J$ is unramified at $\lambda$ and $L/M$ is totally ramified there, hence their intersection over $M$ is $M$. The full $C$-norm of $\psi_{4C}$ has divisor $q\sum_{Z\ne O}[Z]-q(q-1)[O]=q\operatorname{div}\Psi_\alpha$. Its scalar again cancels by the $b$-sum. Closed $J$-orbits and their actual transfer remain. The sign in (Q) is the opposite of the $C$ term, since first and third slot have positive tame sign. The factor $q$ cancels on the two sides, as $q$ is a $p$-unit. All arguments occur at disjoint sections: $T_0$ has order two and is nonzero, while $\lambda$ is prime to $2p$.

More generally one may select any finite list of additional helpers $(\delta_t)$ of degree one, each congruent to $1$ modulo $8\mathfrak f_B\lambda$ and satisfying the same nonexceptional $p$-axis requirements. Include their prime-to-$p$ residue-group exponents in $s_0$ for every *finitely specified* power. Replacing $g(\eta^iP)$ by $g(\eta^i\delta_t^hP)$ leaves the left side unchanged and replaces $\eta^iJ$ by $\eta^i\delta_t^hJ$ in (Q). The proof kills all of their new divisor points individually. This gives an actual comparison across ordinary-unit actions on the first slot. It does not assert that an arbitrary norm-coherent divisor of $U$ in Iwasawa $H^1$ is itself an elliptic function with such fixed-support reciprocity. That extension, or another demonstration of orthogonality of the whole right side from the bad Selmer hypothesis, remains open.
