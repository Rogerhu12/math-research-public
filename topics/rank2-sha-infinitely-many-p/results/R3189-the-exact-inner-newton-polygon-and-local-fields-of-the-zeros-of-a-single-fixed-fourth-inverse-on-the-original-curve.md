# R3189 — The exact inner Newton polygon and local fields of the zeros of a single fixed fourth inverse on the original curve

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-exact-inner-newton-polygon-and-local-fields-of-the-zeros-of-a-single-fixed-fourth-inverse-on-the-original-curve.md)。以下保留全部证明正文。

# The exact inner Newton polygon and local fields of the zeros of a single fixed fourth inverse on the original curve

On $A:y^2=x^3+225$ use the [original marked function](../notes/2026-12-13-a-nonzero-first-derivative-reading-of-the-original-primary-obstruction-over-the-eisenstein-integers.md) in additive coordinates, $G(z)=\sum_{n>0}a_n z^n$, $dz=dx/(2y)$. Use one fixed inverse
$$
             Y(z)=\sum_{n>0}\frac{a_n}{(2^n-1)^4}z^n.
$$
This is the zero-constant formal solution of $(\rho_2-1)^4Y=G$. At each sufficiently large ordinary $p$ take its trivial tame projection
$$
 Y_p(z)=\sum_{e\mid n,\ n>0} c_n z^n,\qquad
                  e=p-1,\qquad c_n=\frac{a_n}{(2^n-1)^4}.
$$
The projection is the average under the $e$th roots of unity, so every retained coefficient is the very same original algebraic coefficient. There is no condition on the order of two modulo $p$ or $p^2$. Use $v(p)=1$ and write
$$
 d=\operatorname{ord}_0 C_p,\qquad b=v([X^d]C_p),\qquad
 a=v(2^e-1),\qquad N_r=e p^r,\qquad L_r=e^2p^r.
$$
Then $d$ is finite and at least two. Both the additive and original Néron coordinate versions converge on $v(z)>1/e$, respectively $v(t)>1/e$.

**Dichotomy on the interior alone.** If $d\ge4$ there are only finitely many zeros in this open disk. If $d<4$, put $k=4-d\in\{1,2\}$. All sufficiently late vertices of the lower Newton polygon visible on this disk are exactly
$$
               \left(N_r,\ 1-p^r+b+d-4a-kr\right).                    \tag{1}
$$
For every sufficiently large $r$ there are precisely $L_r$ zeros at valuation
$$
                   \alpha_r=\frac1e+\frac{k}{e^2 p^r}.                 \tag{2}
$$
All of them are simple. There are no other zeros sufficiently near the boundary from inside. In particular $d<4$ is equivalent to infinitely many geometrically distinct zeros there and suffices for finiteness of the entire usual primary. The test uses a single fixed fourth inverse. It refines the [first-radius obstruction](../notes/2026-12-13-failure-of-the-original-ordinary-inverse-has-exactly-the-first-torsion-radius-and-is-detected-by-second-division-of-any-nontorsion-point.md) in another direction, counting zeros strictly inside the radius where convergence always holds.

The local fields of the zeros on each late circle have the following exact degrees and residue degrees over $\mathbf Q_p$.

| Case | Number of Galois orbits | Degree of each zero | Ramification index | Residue degree |
|---|---:|---:|---:|---:|
| $k=1$ | $1$ | $L_r$ | $L_r$ | $1$ |
| $k=2$, $p\equiv3\bmod4$ | $2$ | $L_r/2$ | $L_r/4$ | $2$ |
| $k=2$, $p\equiv1\bmod4$ | $2$ | $L_r/2$ | $L_r/2$ | $1$ |

## Moment minimum and the polygon

At every positive $e\mid n$, the original comparison reads
$$
 n!a_n=\eta^n\,\frac{C_p((1+p)^n-1)}{1-\pi^{n+1}/p},                 \tag{3}
$$
where $\pi$ is the connected CM generator and $\eta$ the differential unit in $1+u=\exp(\eta z)$. This follows by invariant differentiation of the additive Amice transform and its ordinary unit restriction. Put $j=v_p(n)$ and let $s_p(n)$ denote the base-$p$ digit sum. The identity $v(2^n-1)=a+j$ and Legendre's formula give
$$
 v(c_n)+n/e=s_p(n)/e+v(C_p((1+p)^n-1))-4(a+j).
                                                                    \tag{4}
$$
The digit sum is a positive multiple of $e$. The central value on the right has valuation at least $d(1+j)$, and exactly $b+d(1+j)$ once $j$ is sufficiently large, uniformly in the unit part of $n$. The coefficient bound proves convergence in the asserted disk.

If $d\ge4$ the adjusted valuations (4) are integers bounded below, hence attain their minimum. The first index attaining this minimum is the unique minimizing index for all valuations sufficiently close to $1/e$ from above: only finitely many earlier indices can interfere. The power series is nonzero by (3) at large $j$. This proves finiteness of its interior zeros by Weierstrass preparation on a smaller closed disk.

If $d<4$ then at $N_r$ the digit sum is $e$, giving (1). For $N_r\le n<N_{r+1}$ with $e\mid n$ one has $v_p(n)\le r$, since the smallest such positive multiple of $p^{r+1}$ is $N_{r+1}$. Thus for large $r$ the adjusted valuation is at least $1+b+d-4a-kr$. For bounded $j$ this is immediate since the target tends to minus infinity; for larger $j$ it follows from (4). The line joining the adjusted endpoints has strictly negative slope $-k/L_r$, so all intervening points are strictly above it. Successive slopes increase. These are genuine lower edges eventually: the backward extensions of the adjusted lines tend to minus infinity at each of the finitely many excluded initial points, since $N_r/L_r=1/e$. This proves (1), (2) and the count with multiplicities by the Newton polygon theorem.

The Euler derivative $z\,dY_p/dz$ adds $j$ to (4). For $k=1$ its adjusted values are bounded below, and for $k=2$ it has the same eventual polygon rule with $k$ replaced by one. In neither case can its zeros meet (2) for large $r$, since two is not a power of $p$. This proves simplicity. On the inner disk $z=\log_A(t)$ and $t=\exp_A(z)$ are analytic isometries over $\mathbf Q_p$ with unit linear coefficient and strictly smaller nonlinear terms on every smaller closed disk. They preserve the zero counts, fields, and Gauss norms there, giving the same assertions in $t$.

## The residual polynomial and the local fields

For large $r$,
$$
               \frac{c_{N_{r+1}}p^{-v(c_{N_{r+1}})}}
                    {c_{N_r}p^{-v(c_{N_r})}}\equiv1\pmod{\mathfrak p}.   \tag{5}
$$
Indeed $( (1+p)^{N_r}-1)/p^{r+1}$ has constant nonzero residue $e$, and $(2^{N_r}-1)/p^{a+r}$ also has constant nonzero residue by the binomial lifting identity. The leading coefficient of $C_p$ is fixed and the Euler factors are one modulo $p$. The quotient of the unit parts of $(pN_r)!$ and $N_r!$ is $(-1)^{N_r}=1$ modulo $p$ by grouping the nonmultiples of $p$ in blocks. Finally $\widetilde\eta^e$ belongs to $\mathbf F_p^\times$: comparing degree $p$ in the reduction of the formal isomorphism intertwining multiplication by $p$ shows that $\widetilde\eta^p=\widetilde\eta\,a_p(A)$, as the formal $p$-series has leading term $a_p(A)t^p$. Thus the period quotient also reduces to one. This proves (5).

Let $g=\gcd(L_r,p^{r}e+k)$, $D=L_r/g$ and $M=(e p^r+k)/g$. For $k=1$ one has $g=1$. For $k=2$ the only possible common prime is two. If $4\mid e$ then $e p^r+2$ has valuation one at two, giving $g=2$. If $e\equiv2\bmod4$ then $4\mid e p^r+2$ and $v_2(L_r)=2$, giving $g=4$. The valuation in (2) is $M/D$ in lowest terms. For any zero $z$ on this circle, the two strict end terms and (5) give
$$
                        \left(\widetilde{z^D/p^M}\right)^g=-1.         \tag{6}
$$
There are exactly $D$ zeros for each of the $g$ possible residues in (6). To see this substitute $z=sY$ with $s^D=p^M$ over $\mathbf C_p$. After dividing by the end coefficient and the power $Y^{N_r}$ on the unit annulus, the reduction is $1+Y^{L_r}$. Each nonzero residual root lifts with its full multiplicity, by preparation on its residue disk (or reduction of the normalized convergent series on the closed unit disk before removing $Y^{N_r}$). The roots with a specified value of $Y^D$ contribute $D$, including the inseparable multiplicities of the reduced binomial. The original zeros have already been shown simple.

Each zero is algebraic over $\mathbf Q_p$ by preparation on a closed disk of rational valuation strictly between $1/e$ and $\alpha_r$, after a finite scaling extension if necessary. Its ramification index is divisible by $D$. For $g=1$ this exhausts the count. For $g=2$ each residue in (6) is individually fixed over $\mathbf F_p$, so each of the two size-$D$ sets is a single orbit. For $g=4$ the four residues are primitive eighth roots of unity. Since $p\equiv3\bmod4$, the order of $p$ modulo eight is two. Each of the two Frobenius pairs thus contributes a Galois-stable set of $2D$ elements, with residue degree at least two for each zero. The ramification bound forces a single orbit for each pair. This proves the table. The unresolved point is to force the infinite-zero side at infinitely many distinct $p$.
