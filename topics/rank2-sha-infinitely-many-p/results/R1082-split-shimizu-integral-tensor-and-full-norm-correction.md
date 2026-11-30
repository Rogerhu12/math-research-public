# R1082：真split-ray Shimizu整张量与全群环norm修正

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**原局部两shell、普适整张量及附录中的完整R修正已证明；全局原始性和主目标未完成。** 先在普适球面箭模验证，再特化；没有倒置1−c、1−x²或旧Gram行列式。正文为nontrivial角色式，根附录直接在完整R上保留mN_C项，不从primitive特征值反推整式。

Let $q\ne p$ be split in the CM field, $q\equiv1\bmod p$, $p$ odd. Use the two single-prime binary variables ramified at the same physical factor of $K_q=\mathbf Q_q\times\mathbf Q_q$, with opposite nontrivial $p$-power characters $\gamma,\gamma^{-1}$ of $\mathbf F_q^\times$. Write $z=x+yj$ in the split model as the matrix with rows $(x_1,y_1),(y_2,x_2)$. For the first binary function take the indicator $x_1\in\mathbf Z_q^\times$, $x_2\in\mathbf Z_q$, weighted by $\gamma(x_1)$; for the other use the opposite character at $y_1$ and $y_2\in\mathbf Z_q$. Their auxiliary scale variable $u$ is a unit. On norm-one evaluation the binary norm fibre has both coordinates units, and character cancellation with the inducing character gives the common spherical Whittaker normalization. The opposite norm in the second variable is obtained by the unit $(-1,1)$; its character is $1$. The first-coordinate unit condition deletes precisely ideals divisible at the first prime; the second coordinate remains unrestricted and retains its entire unramified Euler factor. The functions are $K_1(q)$ at the respective ray slots: upper translations preserve their integral norms, the lower $q$ translations preserve their Fourier dual norm in $q^{-1}\mathbf Z_q$, and the diagonal units act by the prescribed character and its inverse. Their product gives $K_0(q)$ in the common modular variable. For a nontrivial character these are the native conductor-one vectors, with the same convention throughout for the reciprocals of all characters.

Normalize the maximal compact $K_0=\operatorname{GL}_2(\mathbf Z_q)$ to volume one. In the usual linear Shimizu unfolding restrict $u\det z=1$. Its diagonal Whittaker coefficient at valuation $d$ is $q^{-d}$ times the multiplicative Haar kernel of integral $z$ with $v_q\det z=d$, top row $(a,b)$ both units, weighted by $\gamma(a/b)$. This is the Jacquet-quotient calculation of R1083 with the split lattice: restriction to this hypersurface kills precisely the subspace of the wrong additive character; the diagonal change of variables supplies $q^{-d}$. The reference at $d=0$ with the spherical lattice gives the normalization above. This describes the linear tensor, including its angular phase, before squaring a period.

Use the Bruhat--Tits tree with central vertex $o$, neighbors $n_u$ indexed by $\mathbf P^1(\mathbf F_q)$, and $e$ the second coordinate line. Use $L_u=\langle(1,-u)\rangle$ for finite $u$, so that the kernel of the top row has coordinate $a/b$. Write $\gamma_u=\gamma(u)$ for $u\in\mathbf F_q^\times$ and zero on the two coordinate axes. In particular $\sum_u\gamma_u=0$. Denote the center vector also by $n_o$. Work first with an indeterminate unnormalized adjacency eigenvalue $T$. Put
$$
 x=\frac{T}{q+1},\qquad c=\frac{T^2-q-1}{q(q+1)},\qquad
 w_\gamma=\sum_u\gamma_u n_u .
$$
The last sum runs over all $q-1$ descending neighbors. In the second, contragredient, spherical leg use the corresponding vectors labelled by the same unoriented vertex. Conventions where the character is applied to a pulled-back function invert all $\gamma_u$ together.

Let $T_0,T_1$ be the two determinant shells, without their diagonal factor. The spherical tree relation is $\sum_{w\sim v}n_w=Tn_v$. On $T_0$ the line $L=g^{-1}e$ has mass $1/(q+1)$ for each $L$. For $u=L$ the output is $n_e$. For $u\ne L$ the other images are the remaining $q$ neighbors, of mean $(Tn_o-n_e)/q$. Hence
$$
 T_0 n_u=\frac{\gamma_u}{q}(n_e-x n_o),\qquad T_0 n_o=0.
$$
On $T_1$ the matrix modulo $q$ has rank one. Each pair of kernel $L$ and image $I$ has mass $1/(q+1)$, since the full determinant-one-valuation double coset has mass $q+1$ and its two projective labels vary transitively and independently. Keep $I\ne e$ and all nonaxis $L$. The old center goes to $n_I$, and the true child $L$ goes back to $n_o$. Each of the remaining rays goes uniformly to one of the $q$ other children at $I$, giving $(Tn_I-n_o)/q$. This includes the full higher lifts above the rank-one reduction. Thus
$$
 T_1 n_u=\gamma_u\left(\left(1-\frac{T^2}{q(q+1)}\right)n_o+
                  \frac{T}{q(q+1)}n_e\right),\qquad T_1n_o=0 .
$$
These mass formulas are integral in $\mathbf Z_p[\gamma][T]$: the only geometric divisors are $q$ and $q+1$.

In the actual two-dimensional spherical oldspace at level $q$ the two coefficient operators are $T_0$ and $C_1=(T_1-TT_0)/q$. This follows by matching the first two diagonal coefficients with the old expansions $f(z),qf(qz)$ and the stated diagonal normalization. In particular $C_1n_u=\gamma_u(n_o-xn_e)/q$. Evaluation against the two physical old vectors uses $T_0+xC_1$ and $xT_0+C_1$, because their diagonal Gram entries in the spherical normalization are one and their mutual value is $x$.

There is a direct integral tensor comparison. Use the spherical vertex module generated from a maximal-compact vector and its contragredient by the genuine vertex arrows, or its universal model over $\mathcal R=\mathbf Z_p[\gamma][T]$. The $1+qM_2(\mathbf Z_q)$ invariants on the universal compact induction are generated over $\mathcal R$ by $n_o$ and the $q+1$ neighbors, subject to $\sum n_u=Tn_o$. Indeed beyond the first edge the pro-$q$ group acts transitively on each forward sphere in that direction (use fractional-linear coordinates on the corresponding residue ball). Their sums are obtained successively by adjacency, subtracting the full predecessor multiplicity at each step. The sole relation follows by comparing the coefficients on the furthest forward shell in any proposed polynomial relation, equivalently eliminating one neighbor using the displayed relation and then comparing the two outermost shells. The module is free and the same holds for the dual vertex module. On pairs of translates the spherical pairing is the Hecke shell divided by the number of vertices at the fixed distance, $1$ for distance zero and $(q+1)q^{d-1}$ for distance $d\ge1$. This is the true double-vertex stabilizer index and is a $p$-unit. Its adjacent and distance-two values are $x,c$. It is therefore an integral pairing on the actual spherical arrow modules; no division by the order of the full $q$-basis group is involved.

Write down the two *integral* tensors $n_e\otimes w_\gamma/(q+1)$ and $n_o\otimes w_\gamma/(q+1)$ in these modules. Their scalar evaluations on the center vanish, and on $n_u$ the second-leg pairing is $\gamma_u(1-c)$. Comparing with the just computed shell operators on every generator uses solely the polynomial identity
$$
 (q+1)(1-x^2)=q(1-c).
$$
This proves the operator identities without inverting $1-c$, $1-x^2$ or any Gram determinant. To identify the tensor in the universal module, its pairing on the $K(1)$ block over the fraction field is nondegenerate: on the distinct-neighbor zero-sum space it has eigenvalue $1-c$, and the center has square one and is orthogonal to that space. The explicitly exhibited integral tensors already realize every shell evaluation. Torsion-freeness then identifies them with the full universal spherical tensors, before any specialization of $T$. Specializing this integral identity along the actual two spherical Hecke-arrow maps gives the corresponding local tensors even when $a_q(E)\equiv\pm(q+1)\bmod p$. It neither projects other global eigenpackets integrally nor divides their congruence modules. The endpoints in the chosen order are exactly
$$
 \frac{n_e\otimes w_\gamma}{q+1},
 \qquad
 \frac{n_o\otimes w_\gamma}{q+1}.
$$
Thus the active angular read uses the complete split-descending torus orbit. The inactive read uses the indicated horizontal vertex or the unchanged center. The normalized coefficient $1/(q+1)$ is a research-prime unit. The images of these vectors under a global toric period, their primitive coordinates in a saturated global quotient, and the fixed reference period may still have $p$-adic valuation; the local tensor identity does not assign them a unit.

Primary normalizations are Cai--Fan--Jiang, *Ichino periods for CM forms*, Section 2.1 and Theorem 3.2, and Yuan--Zhang--Zhang, *Triple product L-series and Gross--Kudla--Schoen cycles*, Sections 2.1.2, 3.3--3.4. The determinant-shell normalization is the same as R1083, *Signed full angular comparison and integral derivative*.

## Full group ring, including the true trivial-character old vector

Let \(C=C_p\), \(R=\mathcal O[C]\), \(m=(q-1)/p\), and put
\[
 w_u=[u]\quad(u\in\mathbf F_q^\times),\qquad
 w_0=w_\infty=0,\qquad
 S=\sum_u w_u=mN_C,\qquad w=\sum_u w_u n_u.
\]
Use these coefficients directly in the same Schwartz function; no character projector or inverse Fourier denominator is used. At the trivial character the first-coordinate unit condition is still present. Its actual CM form is the old vector \(g-\psi(\mathfrak q)V_qg\), with that Euler factor removed, rather than the untouched spherical \(g\). The norm-one fiber has the same unit condition and normalization at every specialization.

The mass calculations in the body, without setting \(S=0\), give
\[
\begin{aligned}
 T_0n_o&=\frac S{q+1}n_o,&
 T_1n_o&=\frac S{q+1}(Tn_o-n_e),\\
 T_0n_u&=\frac{w_u}{q}(n_e-xn_o)
       +\frac S{q(q+1)}(Tn_o-n_e),\\
 T_1n_u&=w_u\left(\left(1-\frac{T^2}{q(q+1)}\right)n_o
                    +\frac T{q(q+1)}n_e\right)
       +\frac S{q(q+1)}\left((T^2-q)n_o-Tn_e\right).
\end{aligned}
\]
Here \(u\) may be either axis as well. Subtracting \(TT_0\) and dividing by the unit \(q\) yields
\[
 C_1n_o=-\frac S{q(q+1)}n_e,\qquad
 C_1n_u=\frac{w_u}{q}(n_o-xn_e)-\frac S{q(q+1)}n_o.
\]
For the two physical old-vector evaluations
\(A_e=T_0+xC_1\), \(A_o=xT_0+C_1\), the exact **full** tensors are
\[
 \boxed{\displaystyle
 A_e=\frac{n_e\otimes w+
       S\left(n_o-\frac Tq n_e\right)\otimes n_o}{q+1},
 \qquad
 A_o=\frac{n_o\otimes w-\frac Sq\,n_e\otimes n_o}{q+1}.}
\]
To check them, pair their second legs with \(n_o\) and every \(n_u\). Use
\(\langle w,n_o\rangle=xS\) and
\(\langle w,n_u\rangle=(1-c)w_u+cS\).
The identities
\(c-xT/q=-1/q\), \((T-x)/q=x\), and
\((q+1)(1-x^2)=q(1-c)\)
give the displayed shell operators on all generators. The same universal torsion-free argument proves the full tensors before specialization. Every denominator is a research-prime unit.

This calculation, not agreement at primitive characters, proves that the omitted terms are integral multiples of the full norm. In \(R/pR\), \(N_C=X^{p-1}\). Hence for \(p\ge5\) its coefficients of degrees zero, one and two vanish modulo \(p\). At precision \(p^2\) the integral norm terms above must still be retained; no uniform division by \(p\) is justified.

## Normalization sources and remaining global input

The local Weil and linear theta conventions are those of Cai–Fan–Jiang, [*Ichino periods for CM forms*](https://arxiv.org/pdf/2310.02801), §2.1; their Theorem 3.2 identifies a global seesaw only under its stated toric hypotheses. The geometric correspondence normalization is Yuan–Zhang–Zhang, [*Triple product L-series and Gross–Kudla–Schoen cycles*](https://web.math.princeton.edu/~shouwu/publications/triple2023.pdf), §2.1 and §§3.3–3.4, particularly (3.4.1). These normalizations are used for the tensor computation; no unconditional global nonvanishing is extracted from them.

The original signed angular comparison is [R1083](R1083-signed-full-angular-comparison-and-integral-derivative.md). The active factor here is all \(q-1\) descending neighbors, and the other factor is its actual indicated old or horizontal endpoint. Saturation of the global quotient, the fixed reference period, and a nonzero evaluation of the original full source remain separate tasks.
