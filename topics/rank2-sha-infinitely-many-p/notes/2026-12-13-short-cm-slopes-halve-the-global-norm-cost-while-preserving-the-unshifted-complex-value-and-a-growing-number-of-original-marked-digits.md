# Short CM slopes halve the global norm cost while preserving the unshifted complex value and a growing number of original marked digits

For $E:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$, set $L_p=\partial^{p-1}G(O)/(p-1)!$ at a sufficiently large split $p=\varpi\bar\varpi$. Fix any $A\ge0$ and any integer precision $1\le r_p=o(p)$. There are explicit positive rational integers $K_p$ and algebraic integers $J_p\in K$, built from genuine CM correspondences, with
$$
 \begin{gathered}
      J_p\equiv L_p\pmod{\varpi^{r_p}},\qquad v_{\bar\varpi}(J_p)=0,\\
      J_p/(K_pL_p)=1+o(p^{-A}) \quad\text{in both complex embeddings},\\
      \log |N_{K/\mathbf Q}J_p|=(1/2+o(1))p\log p .                  \tag{1}
 \end{gathered}
$$
The congruence weights do not use $L_p$. They realize evaluation at zero on a whole polynomial space. The [single dyadic correspondence](2026-12-13-a-dyadic-cm-correspondence-preserves-the-unshifted-critical-value-in-every-complex-embedding-and-its-marked-digits-in-a-single-positive-norm.md) gives the complex approximation. A set of short CM slopes supplies the correction at the marked place. For $r_p\ge4$ a norm valuation below four gives the [original sufficient condition for the whole usual primary](2026-12-13-one-fixed-power-series-and-its-prime-index-cubic-divisibility-test-for-the-whole-usual-primary-on-the-original-rank-two-curve.md).

## A polynomial space with integral evaluations after short corrections

Fix $h>4(A+1)$, $h\ge6$, and use the parameter $t_h$ of the dyadic correspondence. Put $n=p-7$, $m=(p-1)/6$. The polynomial
$$
 H_p(\alpha)=[z^{p-1}]G(z)\left(\frac{\alpha z}{t_h(\alpha z)}\right)^p
                         =Q_p(\alpha^6)
$$
has $\deg Q_p\le m-1$, $Q_p(0)=L_p$, by order-six symmetry and the order-six zero of $G$. All coefficients are integral at both study places. Further, $H_p(\alpha)\equiv L_p\equiv0$ at either place when $\alpha$ is integral there, by the positive-degree coefficient divisibility from the dyadic correspondence.

For any $u\in\mathbf F_p^\times$ take a nonzero $(a,d)\in\mathcal O_K^2$ with
$$
                   a\equiv ud\bmod\varpi,\qquad
                   |a|,|d|\le C p^{1/4}.
$$
Indeed the lattice of this congruence has real rank four and index $p$, so Minkowski's theorem gives the stated bound. Neither coordinate can vanish, as a nonzero multiple of $\varpi$ has modulus at least $\sqrt p$. The coordinates are units at both study places for the same reason. Pick such a pair for one representative of each of the $m$ cosets modulo $\mu_6$.

There is a fixed integer $D_h$, divisible by $2$ if necessary, such that the following actual samples are integral:
$$
 X_{a,d}=D_h^p B_{a,d}\,d^n H_p(a/d),\qquad
 B_{a,d}=\prod_{\substack{\ell\mid |N(ad)|\\\ell\nmid D_h}}
                  \ell^{\lceil(p-1)/(\ell-1)\rceil}.
$$
At primes away from the fixed old set and $ad$, $[d]^{-1}[a]$ is an integral formal map with unit linear term. The rational residue defining $H_p(a/d)$ is integral there. At each remaining good prime the coefficients of $G(z)$ satisfy $v_\ell([z^i]G)\ge-i/(\ell-1)$ by the invariant derivative formula. The coefficient of $z^i$ in $t_h(z)/z$ has the same lower bound, since $v_\ell((i+1)!)\le i/(\ell-1)$. Its reciprocal and positive powers preserve the bound. Thus every coefficient of $H_p$ in its scalar variable has valuation at least $-(p-1)/(\ell-1)$; multiplying by $d^n$ clears any negative valuation of the scalar itself. At the fixed primes an $O_h(p)$ coefficient-valuation loss follows from the fixed formal disks of convergence, and is absorbed by $D_h^p$. Enlarge the fixed excluded set to include all of these primes.

Uniformly in the chosen pairs,
$$
       \log B_{a,d}=O(p\log\log p),\qquad
       \log^+|X_{a,d}|\le\tfrac14p\log p+O_h(p\log\log p) .           \tag{2}
$$
Indeed $|N(ad)|\ll p$, and $\sum_{\ell\mid N(ad)}\log\ell/(\ell-1)\ll\log\log p$, by separating at $\log p$ and using the usual Mertens sum below it. The ceiling losses total $O(\log p)$. For the complex bound all scalar coefficients of $H_p$ are $O_h(C_h^p)$ by Cauchy's formula on a fixed circle on which $G$ and $z/t_h(z)$ are holomorphic. Use $|d^{n-i}a^i|\le(Cp^{1/4})^n$. Conjugation gives the same bound.

## Simultaneous interpolation and complex approximation

Take the least dyadic $T\ge p^{(A+1)/h}\log p$. Let $K_p=D_h^p T^n 2^j$ with the smallest $j\ge0$ such that
$$
    \log K_p\ge\tfrac14p\log p+\tfrac{r_p}{2}\log p
                                      +p(\log\log p)^2.
$$
By the choice of $h$, $j>0$ for all large $p$. The anchor $K_pH_p(1/T)$ is integral: away from the fixed primes use the integral unit-slope formal map, and at fixed primes use the polynomial and clear $T^nD_h^p$. Also $K_p$ is a study unit.

Write $x_{a,d}=(a/d)^6$, $x_0=T^{-6}$ and $U_{a,d}=D_h^p B_{a,d}d^n$, units at $\varpi$. Solve for $w_{a,d}$ the $m$ linear equations modulo $\varpi^{r_p}$
$$
   \sum_{a,d} w_{a,d}U_{a,d} x_{a,d}^{\,j}
       ={\bf1}_{j=0}-K_p x_0^j,\qquad 0\le j<m .
$$
The $x_{a,d}$ have pairwise distinct residues at $\varpi$, hence the matrix is invertible there. Lift each solution to $\mathcal O_K$ with complex modulus $O(p^{r_p/2})$ by the fundamental parallelogram of the principal ideal $(\varpi^{r_p})$. Now put
$$
           J_p=K_p H_p(1/T)+\sum_{a,d}w_{a,d}X_{a,d}+\varpi^{r_p}.
$$
Applying the universal equations to $Q_p$ proves the congruence. Every residue sample, including the anchor, vanishes modulo $\bar\varpi$ by the rank-two bound and the positive-degree coefficient divisibility. The last summand is a unit there.

The six-nearest-pole estimate from the dyadic correspondence gives $H_p(1/T)/L_p=1+o(p^{-A})$ at both complex embeddings, as $p/T^h\le p^{-A}(\log p)^{-h}$. Moreover $|\log|L_p||=O(p)$ there. Estimate (2) and the weight lift bound show that all other summands divided by $K_p L_p$ have total modulus at most $\exp(-p(\log\log p)^2+O_h(p\log\log p))$. This proves the relative estimate and the norm asymptotic in (1). For example $r_p=\lfloor p/\log\log p\rfloor$ retains an increasing number of digits at the same leading norm cost. The estimate concerns an integral test; it does not bound its $p$-valuation by three at infinitely many primes.
