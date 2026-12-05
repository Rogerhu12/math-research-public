# The fixed augmentation corner in the actual ordinary Mahler minor

**Proved intermediate comparison, 2026-12-05. The original infinitude problem remains open.**

Fix $d=137,219$ individually and use the embedding of #53 over $\bar\pi$. Write $c=\epsilon/\pi$, $\epsilon=\chi_d(p)$. The local image of $\pi$ is a unit. The $Q_r$ are the original primitive compatible generators of $E[\pi^r]$, with $[\pi]Q_{r+1}=Q_r$. Write $f=\partial\log R_d$ for the original minimal Robert derivative and $\iota$ for the formal Igusa isomorphism. The assertions concern every sufficiently large split $p$.

The cylinder source is [#16 R46, just before (3)](../../Astra-2Sha-a091f83b-20261203/results/R46-one-fixed-rational-function-and-the-ordinary-etale-fourier-test.md) and [#14 R68 full-grid supplement, (1)–(6)](../../Astra-TwoSha-421b40c0-20261203/results/R68-supplement-original-two-euler-factors-and-full-divisibility-grid.md). The undepleted raw measure is [#52 R2, (2)](../../Astra-ShaPair-94578025-20261204/results/R2-ordinary-valuation-of-the-same-nonzero-minor.md). The determinant normalization uses [#53 R1, projected falling factorials on the real pivots](../../Astra-ShaPair-371d49f5-20261204/results/R1-full-factorial-divisibility-on-the-actual-pivot-indices.md). These registered results are inputs, not reproved conclusions.

## The actual cylinder and initial Mahler window

For $b$ a unit class modulo $p^m$, the entire Amice transform of the corresponding second-axis measure is
$c^m f([b]Q_m+[\pi^{-m}]\iota(T))$, before restriction of that axis to units. Its fiber compatibility is the genuine $[\pi]$-norm of $f$, with multiplier $\epsilon\pi$.

The raw measure $\nu$ sums the weighted pushforwards by
$(v,x)\mapsto(\bar\pi^jv,\pi^{-j}x)$ with weight $c^j$ and subtraction at first coordinate zero. If $a\ne0\bmod p^r$, only $j=v_p(a)$ contributes. The unit class is
$b=a/\bar\pi^j\bmod p^{r-j}$ and
$[b]Q_{r-j}=[a]Q_r$, since $[\pi]$ acts on the étale line by the conjugate scalar $\bar\pi$. The second pushforward acts on the formal coordinate by $[\pi^{-j}]$. Thus the entire cylinder transform is exactly
$$
 c^r f([a]Q_r+[\pi^{-r}]\iota(T)).                 \tag{1}
$$

Let $N=p^r$, $n=(N-1)/4$. The functions
$$
 P_i(z)=\tfrac14\sum_{\eta\in\mu_4}\binom{\eta z}{4i},
 \qquad 0\le i\le n,
$$
form a basis modulo $p$ of all functions on $(\mathbb Z/N)/\mu_4$.
The unsymmetrized binomial functions of indices $<N$ are periodic modulo $N$ after reduction, and their evaluation matrix on $0,\ldots,N-1$ is lower unitriangular. Substitution $z\mapsto\eta z$ preserves the binomial degree filtration, with integral coefficients by integer-valuedness and diagonal $\eta^k$ in degree $k$. Averaging retains exactly the pivots $4i$. The positive $i$ span the functions vanishing at zero.

#53 R1 applies this binomial change on the full prefix through the last original pivot and removes the factorials on those actual indices. On the initial column window $0\le j\le n$, (1) identifies the resulting pairing, up to invertible basis changes, with the node-by-jet array of the fixed rational function
$$
 {\cal R}_d(A,B)=\tfrac1{16}\sum_{\eta,\zeta\in\mu_4}
       f([\eta]W+[\zeta]Z),\qquad
 A=x(W)^2,\quad B=x(Z)^{-2}.
$$
The new rows are the nonzero orbit indicators. Each row transform is
$4c^r{\cal R}_d$ at its node $W$, with $Z=[\pi^{-r}]\iota(T)$.
The coefficients $[T^{4j}]$ of the averaged series change unit triangularly to $[B^j]$, since $B$ starts with a unit times $T^4$.

The original pivot set can include indices $>n$. If their number is $u$, total displacement above $j_s=s-1$ is at least $u(u+1)$: the last $u$ selected entries are at least $n+1,\ldots,n+u$, while the corresponding initial entries are $n-u,\ldots,n-1$. [#52 R4 supplement, (1)](../../Astra-ShaPair-94578025-20261204/results/R4-supplement-fourth-power-pivots-and-excess-budget.md) bounds total displacement by $O_d(n)$, giving $u=O_d(\sqrt n)$. Consequently the full-window and selected-column ranks differ by at most $O_d(\sqrt n+1)$. This does **not** identify their determinants.

## The positive-corank corner does not replicate at higher layers

Suppose the usual primary group has positive corank $\delta_d$. Its evenness and the integral augmentation argument in #14 R68 supplement (6) give at least $I^4$ on the distinguished two-variable branch. Put
$$
 e_i(v)=1_{\mathbb Z_p^\times}(v)\binom{\ell(v)}i,
 \qquad \ell(v)=\log\langle v\rangle/\log(1+p)
$$
on units. Their pairings give the coefficients on this full tame, doubly primitive branch. Replacing the first $\ell$ by $-\ell$ for the opposite action changes the binomials unit triangularly by degree and preserves the whole corner. The change from $I^2$ to $I^4$ forces seven additional pairings of total degree two or three to vanish. This uses the **positive-corank assumption**; the individual CLS inequality $v_p(c_p)\ge4$ alone does not imply that containment.

For $p\ge5$, all $e_i\bmod p$, $i\le3$, factor through $p^2$. These rows in the original pairing satisfy an equality of entire residual formal series. Write
$f^0=\tfrac14\sum_{\eta\in\mu_4}f\circ[\eta]$. For $r\ge2$ and $Z=\iota(T)$,
$$
 c^r\sum_{a\in(\mathbb Z/p^r)^\times}e_i(a)
   f^0([a]Q_r+[\pi^{-r}]Z)
 =
 c^2\sum_{b\in(\mathbb Z/p^2)^\times}e_i(b)
   f^0([b]Q_2+[\pi^{-2}]Z)\pmod p .               \tag{2}
$$
Averaging the second coordinate reindexes the full unit sum by each fourth root. On a fixed fiber $a\equiv b\bmod p^2$ the weight is constant, and the true $[\pi]$-norm applies $r-2$ times. Its coefficient is
$c^r(\epsilon\pi)^{r-2}=c^2$, proving (2). The low-degree tests $e_j$ on the second coordinate also factor through $p^2$.

These particular residual rows are nonzero. First $f^0$ is nonconstant in characteristic zero. Otherwise (1) and both fourth-root averages would give a constant formal transform on each nonzero row orbit at every depth. Approximation of first-coordinate invariant continuous functions vanishing at zero by such step functions would give rank at most one for the actual characteristic-zero Mahler moment matrices, contradicting the nonzero large minors in #52 R1. Thus $f^0$ has a fixed simple tame pole surviving outside finitely many primes.

In the rational function on the right of (2), with variable $[\pi^{-2}]Z$, a pole $T-[b]Q_2$ for a coefficient $e_i(b)\ne0$ cannot coincide with a pole for a different $b$: a nonzero difference of étale $p$-power torsion cannot equal a tame difference of the old pole points after reduction. The nonzero $e_i$ have such a $b$; for $i\le3<p$, $\ell(b)\bmod p$ ranges through $\mathbb F_p$ on units modulo $p^2$. Hence some formal jet survives in each row.

At precision one the seven corner evaluations at all higher $r$ pull back **the same seven evaluations**. This calculation gives neither new independent zero rows at every layer nor an excess of order $n^2/p$ in the actual determinant. Higher-precision or different tests are not excluded, but require their own proof on the same selected nonzero minor.
