# R3147 — All deep translates of the inverse-weight kernel in one usual Sha tower stabilize at rank-zero central components

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-all-deep-translates-of-the-inverse-weight-kernel-in-one-usual-sha-tower-stabilize-at-rank-zero-central-components.md)。以下保留全部证明正文。

# All deep translates of the inverse-weight kernel in one usual Sha tower stabilize at rank-zero central components

Use the split strong-ray prime $p$, $K=\mathbf Q(\sqrt{-3})$, $A=E_{225}$, its genuine tame inverse-weight point character $\Phi$, and the degree $p^n$ anticyclotomic layer $K_n$. Write $\rho=\Phi/\bar\psi_A$, $\rho(\tau)=\gamma=1+p$ as in [the full single-weight computation](../notes/2026-12-13-the-entire-inverse-weight-kernel-in-usual-sha-and-a-linear-local-divisibility-law-for-every-global-point.md). For $j\ge1$ put $e=\varphi(p^j)$, fix a primitive character $\chi(\tau)=\zeta$ of order $p^j$, and set
$$
  O=\mathbf Z_p[\zeta],\qquad
  f_j(U)=\gamma^e\Phi_{p^j}(U/\gamma)\in\mathbf Z_p[U],\qquad
  \Psi_\chi=\bar\psi_A\chi^{-1}.
$$
In $f_j$, $\Phi_{p^j}$ denotes the cyclotomic polynomial. Let $S_{\chi,m}$ be the usual $p^m$-Selmer group for the indicated full-order $O$-component of $\Psi_\chi/K$; its finite condition at $\bar\pi$ is active. For $n\ge j$, $m=n+1$, the actual single $\mathbf Z_p$-coefficient group of $\Phi/K_n$ satisfies
$$
 \left|\Sha(\Phi/K_n)[f_j(\tau)]\right|
       =\frac{|S_{\chi,m}|}{|\operatorname{loc}_{\bar\pi}S_{\chi,m}|^2}.
                                                                          \tag{1}
$$
There is no rational character projector in (1). For every $j\ge3$, at every sufficiently large study prime on the ray, $\Psi_\chi$ has analytic and algebraic coefficient rank zero. The numerator and local image on the right of (1) stabilize with $n$, and the stable numerator is the order of its full usual coefficient-primary group. In particular the true infinite-layer usual Sha has finite $f_j(\tau)$-kernel for every $j\ge3$.

## Integral removal of the primitive character orbit

Write $z=\gamma\zeta$, so $O=\mathbf Z_p[z]$ has basis $1,z,\ldots,z^{e-1}$, with monic relation $f_j(z)=0$. For any $\mathbf Z_p$-module $H$ with endomorphism $\tau$, taking the coefficient of $z^{e-1}$ induces an isomorphism
$$
          (H\otimes_{\mathbf Z_p}O)[\tau-z]\ \simeq\ H[f_j(\tau)] .
                                                                         \tag{2}
$$
Indeed writing $f_j(U)=U^e+\sum_{i<e}a_i U^i$, the equations for the coefficients of an element $\sum h_i z^i$ read $h_{i-1}=\tau h_i+a_i h_{e-1}$ from $i=e-1$ down to $1$, and $0=\tau h_0+a_0 h_{e-1}$ at the end. The last equation is exactly $f_j(\tau)h_{e-1}=0$ and all previous ones determine the remaining coefficients uniquely. This works for arbitrary $p$-torsion without a discriminant denominator.

At level $n\ge j$, $z^{p^n}=\gamma^{p^n}$, so $\tau-z$ kills only $p^m$-torsion in any discrete module for $\operatorname{Gal}(K_n/K)$. On $G_{K_n}$ the $O/p^m$ character of $\Phi$ coincides with that of $\Psi_\chi=\Phi/(\rho\chi)$; the change in the quotient-group action is exactly $\tau\mapsto z$. The integral restriction, old unramified conditions, and full/zero dichotomy at the two $p$-places carry over from the single-weight calculation: both residual characters and their duals have no local invariants, and restriction to the tower detects the old unramified conditions and both strict conditions. Hence the $\tau-z$ kernel in $S_n(\Phi)\otimes O$ identifies with the exchanged Selmer group over $K$ for $\Psi_\chi$ modulo $p^mO$.

For clarity the finite ring here is $R=O/p^mO=O/\varpi^{em}$, with residue field $\mathbf F_p$. The Weil pairing on the two original conjugate components extends to the $\chi^{-1}$ twist by using the reciprocal character on its dual. Conjugating the ideals of $K$ interchanges these characters and leaves the coefficient scalars fixed. Thus one again has a symmetric hyperbolic form on the two rank-one local components over $R$. To implement ordinary Tate duality over $\mathbf Z_p$, identify the $\mathbf Z/p^m$-dual of $R$ with $R$ via a generator of the inverse different of $O/\mathbf Z_p$. Since the global image is $R$-stable, orthogonality for the resulting scalar functional on all multiples of an element is equivalent to vanishing of its $R$-valued pairing. Poitou–Tate makes the image self-annihilating for this perfect form. The coordinate-rectangle proof over the principal ring $R$ is unchanged: if the usual local image has size $l$, the opposite axis image has size $|R|/l$. The exchanged group thus has order $|S_{\chi,m}|\,|R|/l^2$.

On the global point lattice tensored with $O$, the determinant of $\tau-z$ has $p$-adic valuation $m$, because the rational point representation is regular. On its divisible group this operator is surjective with kernel of cardinality $|O/p^mO|$. It follows that every annihilated Sha class lifts to the annihilated full Selmer group and that the point contribution to remove has this cardinality. Apply (2) to the original Sha component to obtain (1).

## The stable rank-zero formula for every deep primitive orbit

The conjugate character of $\Psi_\chi$ is an actual purely wild anticyclotomic twist of $\psi_A$, with the same central $L$-value up to conjugation. Its angular conductor is $p^{j+1}$, and its angular kernel has order $p-1$. The sign stays positive: at the split $p$-pair the reciprocal local twist contributes the value at $-1$, which is one for a pure wild character; at the old nonsplit places the anticyclotomic $p$-power character is trivial, and the infinity type is fixed. The [minimal-rank theorem for angular characters](../notes/2026-12-11-minimal-analytic-rank-beyond-bounded-index-by-an-exact-squarefree-angular-inverse.md) applies uniformly for $j\ge3$, since $p-1\le(p^{j+1})^\delta$ for any fixed $1/4<\delta<1/3$. The nonzero critical value implies coefficient rank zero and finite usual Tate–Shafarevich group by the rank-zero CM theorem. The same conclusion holds over $K$ by the CM decomposition, or directly by [Burungale–Flach](https://arxiv.org/abs/2206.09874).

Write $S_{\chi,\infty}$ for this finite discrete Selmer group. Since the rank is zero it maps isomorphically onto the usual coefficient-primary Tate–Shafarevich group. Its local image is taken in the local divisible Kummer line. The finite Selmer groups are precisely $S_{\chi,\infty}[p^m]$ with their compatible local injections: there are no local or global $p$-torsion invariants at the two $p$-places. Thus for all $n$ sufficiently large for this pair $(p,j)$,
$$
 \left|\Sha(\Phi/K_n)[f_j(\tau)]\right|
       =\frac{|\Sha(\Psi_\chi/K)[\varpi^\infty]|}
                    {|\operatorname{loc}_{\bar\pi} S_{\chi,\infty}|^2}. \tag{3}
$$
Filtered direct limits commute with the kernel of the single operator $f_j(\tau)$, so the corresponding infinite-layer kernel is finite as well. For its Pontryagin dual this excludes a characteristic factor generated by the reciprocal polynomial, up to a unit. The fixed three shallow labels $j=0,1,2$ fall outside this uniform rank-zero argument. The exact unshifted formula singles out $j=0$, where the rational points of the original curve can contribute two or more Selmer dimensions.
