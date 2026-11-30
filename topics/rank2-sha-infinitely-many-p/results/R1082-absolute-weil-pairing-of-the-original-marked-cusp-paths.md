# An absolute Weil pairing of the two specified cusp paths

**会话核验：2026-11-30。** 保留[原Betti判据](R1082-fixed-137-cusps-and-the-third-from-top-betti-test.md)、[全ray真实惯性投影](R1082-one-fixed-handle-and-the-full-ray-cubic-winding-test.md)与两middle proper格的实际包含—商映射。根直接核完整N^(p−3)矩阵、eta商所有尖点阶及Yoo Proposition 3.10/Corollary 3.11的必要整性。原指定路径的p分支保留；有理尖点阶不被当作该Weil值非零。

Let $X=X_0(n)$, $n=32p^3$, $A=\operatorname{Jac}(X)$, on the subray of (42) and (46). Write $w_0,w_\chi$ for (38), with $\chi=(\cdot/137)$. Fix an embedding into $\mathbf C$ and precisely the oriented geodesics in (38). Use the principal polarization on the full $A$.

**Two designated division points.** Put $C=[\infty]-[0]$. Pull the finite étale cover $[p]:A\to A$ back by $x\mapsto[x]-[0]$. Lift $w_0$ starting at the rational point $(0,0)$. Its endpoint determines an algebraic $D_0$ with $pD_0=C$. Each cusp $a/137$ in $w_\chi$ is the cusp $0$ on $X$, since $\gcd(137,n)=1$. Lift each indicated path from $(0,0)$ and call its endpoint $D_a$. Then $D_\chi=\sum_{a=1}^{136}\chi(a)D_a$ belongs to $A[p]$ because the weights sum to zero. These are the branches $p^{-1}\int_{w_0}$ and $p^{-1}\int_{w_\chi}$ modulo the full period lattice. The second path sum is an absolute cycle.

The exact $p$-primary order of $C$ is $p^2$. With $\Delta=\eta^{24}$ set
$$
 A_\infty(z)=\frac{\Delta(nz)^{2p}\Delta(nz/(2p))}
                  {\Delta(nz/2)^p\Delta(nz/p)^2}.
$$
At a cusp of denominator $d\mid n$ the order of $\Delta(tz)$ is $n\gcd(d,t)^2/(dt\gcd(d,n/d))$. If the $2$- or $p$-part of $d$ is short of its full exponent, the corresponding pair of terms cancels. At $\infty$ the order is $\kappa=48p^2(p^2-1)$. The quotient of the form by its Fricke transform of the same weight has divisor $\kappa C$. The four Fricke eta indices $1,2,p,2p$ are disjoint from the original four. At index $n/(2p)$ the normalized eta exponent for $C$ is $24/\kappa$. The inverse eta-order matrix is unique. Yoo, *The rational cuspidal divisor class group of $X_0(N)$*, Proposition 3.10 and Corollary 3.11, [arXiv:1908.06411](https://arxiv.org/pdf/1908.06411), show that the exponents for a principal rational cuspidal divisor must be integral. This proves the matching lower bound. Thus $D_0$ has $p$-primary order $p^3$. For $\ell\nmid n$ the end cusps give $T_\ell C=(\ell+1)C$. Non-Eisenstein localization kills $C$; it still retains information from the specified lift of its path.

**The full quadratic matrix.** Write $N=N_0$ for (20). In a reciprocal-slope frame above one oriented middle edge let $\tau_{a,b}$ translate the two endpoint coordinates by $(a,b)$. Sums weighted only by $ab$ are frame independent and define flag correspondences over $\mathbf Q$. In the characteristic-$p$ group algebra let $L_1=\log\tau_{1,0}$ and $L_2=\log\tau_{0,1}$, truncated below degree $p$. By the one-variable identities in each factor, $\tau_{a,b}=\exp(aL_1)\exp(bL_2)$. In $N=\sum_{u\ne0}\tau_{u,u^{-1}}-(p-1)$ only equal positive exponents and the two pairs $(p-1,0),(0,p-1)$ survive. With $Z=L_1L_2$ one gets
$$
 N=-\sum_{j=1}^{p-1}Z^j/(j!)^2-(L_1^{p-1}+L_2^{p-1})/(p-1)! .
$$
The pure terms drop out of powers greater than two. The power $p-3$ is $Z^{p-3}(1-3Z/4+7Z^2/24)$. Since $L^{p-3}=\sum a^2\tau_a/2$, $L^{p-2}=-\sum a\tau_a$, $L^{p-1}=\sum\tau_a$ by the exponential sums, its complete matrix is
$$
 V=N^{p-3}=\sum_{a,b\in\mathbf F_p}
       \left((ab)^2/4-3ab/4+7/24\right)\tau_{a,b}. \tag{47}
$$
Translating this quadratic kernel shows that its output has degree at most two in each endpoint. Taking adjoints negates both increments and preserves the weights. Moreover $N$ sends any function of one endpoint to its constant sum. A row sum of $NF$ is the constant total mass of $F$, and likewise for columns. Thus $N^2$ kills both endpoint-old subspaces and factors from their joint quotient to the zero-traces kernel. This factorization survives the exact localized cohomology functor of (25). Homology uses the same symmetric correspondence.

**A finite Galois operation.** Enlarge the finite image in (46) to include the étale realizations of the paths modulo $p$ and the division fiber of $C$. Fix $J$ in inertia with fundamental character $u$ of order $p+1$ and trivial residue determinant. A sufficiently high $p^{2h}$ power retains $u$ and kills the $p$-part of the element in the whole finite image. Put $t_j=u^j+u^{-j}$ and
$$
 \mathcal P(Y)=\frac{(Y-2)(Y-t_3)(Y-t_5)}
                    {(t_1-2)(t_1-t_3)(t_1-t_5)} .
$$
Its denominators are residue units for large $p$. On (47) the operator $\mathcal P(J+J^{-1})$ is exactly the good non-Eisenstein projector of (44), (46), also on the dual or its Tate twist. Since $C$ is rational, $J D_0-J^{-1}D_0$ belongs to $A[p]$. Functoriality of finite étale path lifting identifies it with the absolute homology class of $(J-J^{-1})w_0$ modulo $p$. The two paths have the same boundary and their difference lifts to translation by the difference of their endpoints. Here the original geodesic specifies an étale path via the fixed embedding.

**The pairing test.** In the principal Jacobian one has
$$
 B_{p-4}\ne0\bmod p\quad\Longleftrightarrow\quad
 e_p\left(D_\chi,\,
        \mathcal P(J+J^{-1})\,V\,(J D_0-J^{-1}D_0)\right)\ne1 . \tag{48}
$$
Indeed the Weil pairing of two points represented by integral loops divided by $p$ is the exponential of $2\pi i/p$ times the oriented intersection number of the loops, up to inversion under the opposite intersection convention.

Use Poincaré duality with the same twist for $M,Q$ of (28). The dual to $w_0$ after good localization and positive path reversal generates its Betti line in $Q/p$. It pairs nontrivially with the true old bottom of $M/p$ by (39), giving the claim modulo $N$ and then by Nakayama. Its cohomological Betti sign is negative, as conjugation reverses orientation. On $Q/NQ$ the Gaussian CM action on the old realization gives multiplication by $u$ or $u^{-1}$, interchanged under conjugation. The residue determinant is one. Thus $J-J^{-1}$ takes this negative line isomorphically to the positive line. Only the old quotient is used in this sign argument. On the full module project the resulting class to positive Betti sign and denote its image in $Q/p$ by $q_0$. It is a generator, by its reduction modulo $N$. The full good Hecke projector commutes with Galois, and on the rectangle it can be applied last by the polynomial displayed above. The localized boundary vanishes.

By (28) the inclusion-quotient map $j:M/p\to Q/p$ on each Betti sign is $N$ times a unit over $\mathbf F_p[N]/N^{p-1}$. The factorization above puts $N^2q_0$ in $M/p$, with image $N^2q_0$ in $Q/p$. It is $N$ times a generator of $M/p$ up to a term in $N^{p-2}M/p$. Multiplication by $N^{p-5}$ gives $N^{p-4}$ times a generator. Winding $w_\chi$ kills the two lower layers by (40), and its evaluation is a unit times $B_{p-4}$. The discarded Betti sign already pairs to zero. The opposite reversal sign can also be dropped because $W_nw_\chi=-w_\chi$ and $W_{32}=-1$ on the full localized rectangle by (46). This proves (48), with both middle arrows and all 136 paths. No inverse of the restricted new polarization occurs.

The order of the rational cusp divisor alone does not determine (48). Different lifts of its path differ by actual $A[p]$. The statement retains exactly the one lifted oriented path and its weighted companions. Nontriviality of (48) for infinitely many study primes would give the usual Selmer conclusion of (41) and remains open.
