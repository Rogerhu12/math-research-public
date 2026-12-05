# R30. Every fixed depth of the original ordinary quadratic Mellin coefficient from bounded-order connected traces

**Proved intermediate result.** Fix $H\ge3$. For either $d=137$ or $219$ and every sufficiently large split study prime, a sum of $H-2$ normalized traces on the original connected group of order $p$ reads the coefficient of $s^2$ in the actual trivial-Teichmüller Mellin function modulo $\pi^H$. All kernels are fixed when $H$ is fixed. The largest derivative of the original Robert function has order $H-2$, independently of $p$. In particular nonzero output at any such depth proves finiteness of the usual $p$-primary group, including when the fixed critical value $c_p(d)$ has fourth divisibility. No infinite set of nonzero outputs has been established.

Use the original objects of [053b R6 (1)–(5)](../../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md), commit 1c4c43efba5ba369a493347f953430250ea39acb: $E:y^2=x^3-x$, $I=\mathbf Q(i)$, $\omega_E=dx/(2y)$, $D=d/\omega_E$, $w=-x/y$, $f_d=D\log R_d$, $p=\pi\alpha$, $\pi$ the connected prime, $m=p-1$, $\zeta$ a primitive $p$th root, $T=\iota(\zeta-1)$ for the actual ordinary isomorphism $z_E(\iota(X))=\Omega\log(1+X)$, $\mu_d$ the integral measure with Amice transform $f_d(\iota(X))$, and $\omega$ the Teichmüller character. All local comparisons use the same selected place. We take $p>H+2$ and exclude the fixed exceptional primes of these inputs and kernels.

Define
$$
 F_d(s)=\int_{\mathbf Z_p^\times}\exp(s\ell(x))\,d\mu_d,\qquad
 \ell(x)=\log_p x,\qquad
 a_{2,d}=[s^2]F_d(s)=\frac12\int_{\mathbf Z_p^\times}\ell(x)^2\,d\mu_d .
$$
These are the original ordinary moments. In particular the all-depth trace of [421b R68](../../Astra-TwoSha-421b40c0-20261203/results/R68-all-depth-original-ordinary-trace-from-fixed-tame-residues.md) uses a different functional; its all-depth conclusions are used only for that functional. R6 (5) gives $F_d(0)=F'_d(0)=0$ for the actual usual rank-two input, without a finiteness assumption. The coefficient $a_{2,d}$ already contains its two powers of $p$.

## Fixed kernels and their common calibration

Put $J=H-2$. For $1\le j\le J$ take
$$
 u_j(Z)=\prod_{k=0}^{j-1}2^{-k} w([2^k]Z),\quad
 \mathcal G_j=\sum_{a\ne0}\omega(a)^{-j}\zeta^{-a},\quad
 W_j(Z)=\frac1m\sum_{a\ne0}\omega(a)^{-j}u_j([a]Z)
       \quad (Z\in E[\pi]).
$$
Each $u_j$ is regular at $O$ with leading term $w^j$. The poles of the $k$th factor are simple since multiplication by $2^k$ is étale in characteristic zero; their images on multiplication by $2^k$ are the two two-torsion points with $x=\pm1$. Thus a possible pole of this factor is a point of exact order $2^{k+1}$. The sets from different factors are disjoint. In fact at a pole from level $k<j-1$, the factor at level $k+1$ is zero since $w(O)=0$ and the point maps to $O$ by $[2^{k+1}]$. Lower-level poles therefore cancel, and the remaining possible poles are simple, of exact order $2^j$. These assertions use only a finite dyadic set for each fixed $H$.

For $j<m$ the finite additive Fourier identity of R6 (2) holds without change:
$$
 M_{j,d}:=F_d(j)
   =\frac{\Omega^j\mathcal G_j}{p}\sum_{t\ne0}\omega(t)^jD^jf_d([t]T).
                                                                            \tag{1}
$$
Indeed on each residue disk $a+p\mathbf Z_p$, the $j$th usual moment is obtained by weighting evaluations of the $j$th differentiated Amice transform at $\zeta^t-1$ by $\zeta^{-at}/p$. Multiplication by $\omega(a)^{-j}$ and summation over $a\ne0$ kills the trivial frequency and leaves exactly (1). As in [R28](R28-two-fixed-kernels-for-the-full-original-ordinary-fourth-digit.md), commit 7fc40e2c32c3b7c262827522e3985ff0ec7d6403, writing $\varpi=\zeta-1$ gives $W_j(T)/\varpi^j\equiv\Omega^j$ and $\mathcal G_j/\varpi^j\equiv m(-1)^j/j!\pmod\varpi$. For the first identity use $u_j([a]T)=(a\Omega\varpi)^j+O(\varpi^{j+1})$; for the second expand $(1+\varpi)^{-a}$ to degree $j$, where every lower-degree polynomial moment vanishes modulo $p$ and $j<m$.

Set $B_j=\Omega^j\mathcal G_j/W_j(T)$ and $B=B_1$. These are unramified units: inertia changes both Gauss and torsion factors by $\omega(t)^j$, and $\Omega$ is unramified. In particular $B\equiv1\bmod\pi$. With $H_\pi=p^{-1}\sum_{Z\in E[\pi]}$ on the characteristic-zero kernel, (1) gives $M_{j,d}=B_j H_\pi(W_jD^jf_d)$. Define
$$
 \rho_j=\frac{B^j}{B_j}
       =\frac{\mathcal G_1^j}{\mathcal G_j}\frac{W_j(T)}{W_1(T)^j}.
$$
These are units in the designated completion of $I(\mu_m)$, equal to $\mathbf Q_p$. Indeed $\mathcal G_1^j/\mathcal G_j$ is fixed under the cyclotomic $p$-phase action and is a product of ordinary Jacobi sums by grouping successive Gauss products; the partial powers $1,\ldots,j$ are strictly less than $m$. Also $W_j(T)/W_1(T)^j$ is independent of the nonzero generator, hence fixed by automorphisms fixing $I(\mu_m)$. The order-$j$ zero of $u_j$ shows that Teichmüller coefficients correct modulo $\pi^{H-2}$ compute $W_j(T)$ with error in $\pi^{H-2}\varpi^j\mathcal O$. Thus this precision suffices to compute the ratio by its known leading terms. The Jacobi factors only require the same precision. No $\Omega$ or old row is needed in any $\rho_j$.

Choose any $r_j\in\mathbf Z_p$ congruent to $\rho_j^{-1}$ modulo $\pi^{H-2}$. Independently for each nonzero $a\bmod p$, choose a Gaussian integer $\lambda_{a,j}$ representing $r_jm^{-1}\omega(a)^{-j}\bmod\pi^H$ in the centered Gaussian square for $(\pi^H)$. Its archimedean size is at most $p^{H/2}/\sqrt2$. Put
$$
 N_{j,H,d}=\frac1p\sum_{Z\in E[\pi]}
      \left(\sum_{a\ne0}\lambda_{a,j}u_j([a]Z)\right)D^j f_d(Z).
$$
At the chosen place the entire normalized average preserves congruences. Its kernel is finite flat of multiplicative type since its Cartier dual $E[\alpha]$ is étale; after unramified faithfully flat splitting the uniform average is the integral projection of the group algebra onto the trivial character. The rational functions in the average are regular at the identity, the reduction of the connected kernel, with all old poles away from it. Consequently the argument of R28 gives
$$
                  N_{j,H,d}\equiv B^{-j}M_{j,d}\pmod{\pi^H}.              \tag{2}
$$
For the precision of $r_j$ here, the two exact vanishing moments imply $M_{j,d}\in\pi^2$ for every $j$ in use. The usual-prime hypothesis is needed only for the later implication from infinitude of that group.

## Interpolation at zero

The function $G_d(s)=B^{-s}F_d(s)$ has the same first two zero moments and $[s^2]G_d(s)=a_{2,d}$. In fact
$$
 G_d(s)=\int_{\mathbf Z_p^\times}\exp\big(s(\ell(x)-\log B)\big)\,d\mu_d .
$$
Its degree-$r$ coefficient has valuation at least $r-v_p(r!)$. For every $r\ge H$ this is at least $H$ when $p>H+2$: it is immediate below $p$, and for $r\ge p$ the bound $r-r/(p-1)$ already exceeds $H$. Thus, for integral $s$, the analytic series $G_d(s)/s^2$ reduced modulo $\pi^H$ is evaluated by a polynomial of degree at most $H-3$, including its continuous value at zero. Interpolating this polynomial at the $J=H-2$ distinct unit points $1,\ldots,J$ gives
$$
 \boxed{\quad a_{2,d}\equiv
    \sum_{j=1}^{H-2}(-1)^{j-1}\binom{H-2}{j}\frac{N_{j,H,d}}{j^2}
       \pmod{\pi^H}.\quad}                                                \tag{3}
$$
Indeed the $J$th forward difference at zero is zero for a polynomial of degree $<J$. This proves the indicated formula for its constant value, with all $j^2$ units. Exact vanishing of $a_{2,d}$ under infinitude of the usual primary group is the already proved order-four conclusion in the final section of [R24](R24-uniform-complex-sizes-and-degree-of-the-original-centered-trace.md), commit 3dfe7453029daacabecfe654ec01a5408ced9197. Its source is the original interpolation argument in [Coates–Liang–Sujatha, (28),(31),(32),(37)](https://arxiv.org/pdf/0901.3832) and the matched measure of R6. More explicitly the verified usual corank and parity give $s_{\mathfrak p}\ge4$ in this case. At $n_k=1+m p^k$ the values on units $F_d(m p^k)$ have valuation at least $4(k+1)$ up to the harmless nonunit contribution of valuation $\ge m p^k$ for all sufficiently large $k$. A nonzero coefficient of initial degree less than four contradicts these bounds as $k$ tends to infinity. Hence $a_{2,d}=0$. In particular nonvanishing of (3) detects finiteness. The converse from vanishing to infinitude is not claimed.

For example, at $H=4$ the common calibration gives $a_{2,d}\equiv2N_{1,4,d}-N_{2,4,d}/4\pmod{\pi^4}$. This expression extracts the quadratic coefficient itself. R28 instead combines the same calibrated values to read the specified critical value, which also includes the cubic contribution. The two tests must therefore retain their stated targets. The field descent and the precision of the outer coefficients below do not turn either sufficient test into a proof of infinitely many successful study primes.

## Cost of the fixed traces

For fixed $H$ there is $c_H>0$ integral and independent of $p,d$ such that $c_H\alpha N_{j,H,d}/\sqrt d\in\mathbf Z[i]$ for each $j$ used. The primary Frobenius permutation of the original row gives precisely the quadratic character of $\sqrt d$ over $I$, while $u_j,[a]$, the $\pi$-kernel and all Gaussian coefficients are defined over $I$. This descends the normalized full trace to $\sqrt d\,I$ by the same Frobenius argument as R28. At $\pi$ the finite-flat argument pays the average. At the opposite prime $\alpha$ the kernel is étale and its points miss all nonidentity tame poles, giving at worst the single denominator $\alpha$. At all other good places the nonzero $p$-torsion points retain order $p$ and avoid the tame pole closures, even if some of the latter meet $O$. Evaluation at $O$ is regular. At the finitely many bad places use fixed potential-good models and clear vertical denominators of the finite list of rational functions, as in R28. One may enlarge $c_H$ to clear the $j^2$ in (3).

At the complex place a nonidentity point of any fixed tame pole set has distance $\gg_H p^{-1/2}$ from the Gaussian $\pi$-division grid, whose spacing is comparable to $p^{-1/2}$. Rings of dyadic radii with $O(1+ps^2)$ points up to radius $s$ give an $O_H(1)$ average for the simple poles of $u_j$. Since $[a]Z$ covers the full nonzero grid for every $Z\ne O$, the inner weighted sum is $O_H(p^{1+H/2})$. The old $D^j f_d$ has poles of order at most $j+1$, so the sampled average of its absolute value is $O_H(1+\log p)$ for $j=1$, and $O_H(p^{(j-1)/2})$ for $j\ge2$. Thus
$$
 \left|c_H\alpha N_{j,H,d}/\sqrt d\right|\ll_H
  \begin{cases}
    p^{H/2+3/2}(1+\log p),& j=1,\\
    p^{H/2+(j+2)/2},&2\le j\le H-2.
  \end{cases}
$$
For $H\ge4$ the combined prescribed integer in (3) is $O_H(p^H)$. These are bounds for the specified rational traces. They do not force a nonzero value at the selected prime, and the constants and the list of functions are asserted uniform only for fixed $H$.
## Prior results and the remaining horizontal input

R6 supplies the exact original unit-disk transform and its two zero moments. R24 supplies the necessary order-four zero under usual infinitude. R28 supplies the two-kernel finite-flat normalization; the construction here extends it to each fixed finite list of derivative orders and extracts the genuine quadratic coefficient by interpolation. The original-topic four-sampling identity at ac5f00c01fc548056665850b8150aad677a269f2 concerns another fixed germ on $y^2=x^3+17$ and a single critical value with higher-moment contamination; no comparison between that germ and the two Gaussian original rows is assumed. For either construction, a vanishing scalar gives its stated scalar relation, not independent vanishing of every sampled coefficient.

The constants and pole sets here depend on $H$. Letting $H$ grow with $p$ requires new uniform bounds, and the height $O_H(p^H)$ does not exclude divisibility by $\pi^H$. The next required input is an actual original-row nonvanishing statement on infinitely many study primes, or a proven comparison producing one; changing a tame character or choosing a different marked row is not such an input.
