# R3291 — Two inert residue tables recover the projective elliptic logarithm of the original rational basis with a common Frobenius marking

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-two-inert-residue-tables-recover-the-projective-elliptic-logarithm-of-the-original-rational-basis-with-a-common-frobenius-marking.md)。以下保留全部证明正文。

# Two inert residue tables recover the projective elliptic logarithm of the original rational basis with a common Frobenius marking

Let $p=\pi\bar\pi$, $E=E_1$, $A=E_{225}$ and $P_1,P_2\in A(\mathbf Q)$ be as in the [one-prime selection theorem](../notes/2026-12-13-preselecting-one-inert-prime-from-two-original-rational-points-detects-the-exact-order-of-every-genuine-heegner-digit.md). At every precision $m$ one can preselect **two** inert rational primes using just the finite-group reductions of $P_1,P_2$, with no prior elliptic logarithm computation. At the selected primes one obtains two genuine Heegner readings in the same coordinates as these rational reductions. Inverting the resulting two-by-two matrix gives the actual order of the unshifted strict specialization and, when this digit is nonzero, its primitive projective coordinates through all remaining digits. For a successful study prime these coordinates are those of the true local logarithm relation between $P_1,P_2$.

## Matching the CM torsion without a prime-dependent phase

Fix complex conjugation $c$ and the old isomorphism $\iota:E\to A$ that scales coordinates by $(u^2,u^3)$ for $u=\sqrt[3]{15}$. Enlarge the fixed old ray $H_0=K_{(M)}$ to contain its field of definition and the fixed old data, with $6\mid M$. For $m\ge1$ use good $q\equiv-1\bmod Mp^m$, imposing in addition that Frobenius on $H_0/\mathbf Q$ is conjugate to $c$. These conditions have positive density: complex conjugation itself restricts to the prescribed automorphism on the cyclotomic field. They allow a marking of the prime above $q$ on $K_{(Mp^m)}$ for which Frobenius is **literally** $c$. In fact first arrange this on $H_0$. Frobenius squared acts trivially on the full ray field because $(q)$ has generator $-q\equiv1\bmod Mp^m$. The remaining kernel over $H_0$ is $G\times G$, $G=(\mathbf Z/p^m)^\times$, with the two factors interchanged by $c$. Every lift $a c$ with square one has $a=(t,t^{-1})$, hence is conjugate to $c$ by an element of that kernel. This includes the $p^m$-division fields of the curves, by CM reciprocity and the old choice of $M$.

For the chosen prime the map $\iota\circ c:E[\pi^m]\to A[\bar\pi^m]$ on torsion reduces to $\iota\circ\operatorname{Frob}_q$. Globally over the anti-ray $F_m$ it is an equivariant identification: the two study scalars coincide there modulo $p^m$, and the old twist is trivial there. These identifications come from one isomorphism of free rank-one underlying $\mathbf Z_p$ Tate modules, conjugating the CM coefficient embedding. At the original arithmetic specialization use the integral identification $T_\Phi=T_{\bar\pi}A\otimes\kappa$ from the [strict class calculation](../notes/2026-12-13-the-characteristic-zero-strict-class-on-the-original-curve-and-an-inert-finite-field-criterion-for-finiteness-of-the-entire-usual-primary.md). Trivializing the old tame twist in the realization of $T_\Phi$ on $E$ identifies the two underlying Tate modules once, up to a fixed unit. Thus the comparison with $\iota c$ introduces only one scalar unit independent of $q,m$. Equivalently make this comparison on the $[p]$-transition Tate modules: the two Kummer maps are projections of $[p^m]$-Kummer to the two indicated factors, and conjugation interchanges their complementary CM units. This avoids introducing separate scalings from the transition maps $[\pi]$ and $[\bar\pi]$.

There is an isomorphism
$$
       A(\mathbf F_q)/p^m \ \xrightarrow{\ \sim\ }\
                         A(\mathbf F_{q^2})/\bar\pi^m                    \tag{1}
$$
given by restriction and projection. It is injective by the rational Frobenius interchange of the two CM components and by restriction and corestriction with degree two. The source is cyclic of order $p^m$ because $q$ is inert, $p^m\mid q+1$, and Frobenius has distinct residual eigenvalues $1,-1$. The target is also cyclic of this order since $A[\bar\pi^\infty]$ has $\mathbf Z_p$-corank one and its $p^m$-torsion is rational over $\mathbf F_{q^2}$. This proves (1).

Write $Y_{q,m}$ for the actual reduction of $N_{\gamma,m}v_{B,m}$ in $E(\mathbf F_{q^2})/\pi^m$ with its original coefficient extension. Define $D_{q,m}$ by applying $\iota\operatorname{Frob}_q$ to its finite-group entries and then the inverse of (1). Thus $D_{q,m}$ is in the same finite cyclic group, after scalar extension, as rational point reductions.

## A single scalar at every marked prime and every precision

Recall $\operatorname{Tr}v_{B,b+1}=\alpha v_{B,b}$ with $\alpha=\bar\pi/\omega(\bar\pi)$, and let $z_b=z_{B,b}$ be the integral trace-compatible point generator from the [normalized-tensor theorem](../notes/2026-12-13-no-global-denominators-for-the-normalized-heegner-tensors-and-an-integral-trace-compatible-pair-over-the-original-coefficient-integers.md). Both $\alpha^{1-b}v_{B,b}$ and $z_b$ generate the same orbit over the integral coefficient group ring and the orbit is free of rank one over that ring. Hence there is a unique group-ring unit $u_b$ carrying the second generator to the first. Trace compatibility makes the $u_b$ compatible under quotient, giving one Iwasawa unit $U$. At precision $m$ the weighted norm evaluates it at $s=\gamma$. It follows from finite induced Kummer specialization and (1) that
$$
       \alpha^{1-m}D_{q,m}=u_p\,\operatorname{red}_q(Z_{A,p})
                              \pmod {p^m} ,                             \tag{2}
$$
where $u_p$ is the same coefficient unit for all the marked primes and depths. It is $U|_{s=\gamma}$ times the constant comparison of the two integral Tate markings. On the right we use the representation of $Z_{A,p}$ by original rational point coordinates: it is zero on the infinite-primary side and it is a strict Mordell–Weil class on the finite side. The equality of Kummer classes is an equality in the finite group by injectivity of finite-field Kummer. The marked Frobenius condition matters for the actual scalar in (2).

## Selection without a study-place logarithm

Choose two of the allowed marked primes $q_1,q_2$. In each cyclic group $A(\mathbf F_{q_i})/p^m$ choose any generator and let $B$ be the matrix whose $i$th row gives the two coordinates of $P_1,P_2$ at $q_i$. Require $\det B\not\equiv0\bmod p$, a condition on the reductions alone and independent of the two generator choices. Such pairs have relative density
$$
                    (1-p^{-2})(1-p^{-1})                              \tag{3}
$$
among ordered independent pairs from the prescribed old and cyclotomic conditions, in the product natural-density sense.

Indeed modulo $p$ the two rational Mordell–Weil classes are independent on $G_{K^{\rm ab}}$ by injective restriction for their nontrivial residual CM character. Both conjugate functionals are independent in the distinct opposite CM character. As in the one-prime density proof, on every allowed conjugation coset the Kummer evaluations at the square of Frobenius are uniformly distributed in $\mathbf F_p^2$. One may do the count over Frobenius elements marked to be $c$ on the finite ray field and then pass to conjugacy classes: a change of such marking induces a common nonzero multiple on both entries of the row, since they come from rational points in the same one-dimensional residual component. Thus the zero-vector and row-independence probabilities agree with those of two uniformly distributed vectors in $\mathbf F_p^2$. This gives (3).

In the same two cyclic generators read the column $(\alpha^{1-m}D_{q_i,m})_i$. Multiplication by $B^{-1}$ modulo $p^m$ returns the coordinate column of $u_p Z_{A,p}$ in the rational basis. In particular write $\nu=v_p(c_p)$ for its original primitive-line content, allowing infinity. If $m>\nu$, dividing the column by $p^\nu$ and taking projective coordinates gives modulo $p^{m-\nu}$ exactly
$$
                  [\, l_2/a : -l_1/a \,],
$$
where the $l_i$ are the two connected local elliptic logarithms and $a$ generates their fractional $\mathbf Z_p$-ideal. Projection removes $u_p$ and the remaining scalar unit. If $m\le\nu$ the column is zero. Thus these two finite residue groups give both the nonvanishing test and its actual projective direction without using the local logarithms in the selection or as input to the reconstruction. It remains to force a nonzero column for infinitely many study primes.
