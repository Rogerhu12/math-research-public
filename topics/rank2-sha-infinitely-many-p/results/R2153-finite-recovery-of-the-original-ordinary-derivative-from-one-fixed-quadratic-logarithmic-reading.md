# R2153 — Finite recovery of the original ordinary derivative from one fixed quadratic logarithmic reading

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-finite-recovery-of-the-original-ordinary-derivative-from-one-fixed-quadratic-logarithmic-reading.md)。以下保留全部证明正文。

# Finite recovery of the original ordinary derivative from one fixed quadratic logarithmic reading

Use the actual ordinary measure $\nu$ of $C=s_{225}$ on $\mathbf Z_p^\times$, its unit root $\alpha$, and $H(j)=\int\log_p(x-j)d\nu(x)$ from [the horizontal lift and shifted readings](../notes/2026-12-11-the-horizontal-lift-of-the-ordinary-etale-tower-and-algebraic-independence-of-the-shifted-physical-logarithms.md). Its mass is zero. The original value is $H(0)=\log_p(1+p)A_p/(p-1)$, which satisfies the [usual-primary equivalence](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md).

Fix positive squarefree $m>1$ such that the field of $\xi=\sqrt m$ is disjoint from the finite normal splitting field prescribing the strong ray. Restrict to the positive-density subset where this quadratic field is inert, excluding primes dividing $2m$ and the fixed bad data. The marker $\xi$ is fixed across all these primes. Its two embeddings give the same reading by evenness. The single number $B_p=H(\xi)$ and its full forward Frobenius orbit are algebraically independent as a family over $\overline{\mathbf Q}_p$, counting $B_p$ once, by the shifted-reading theorem and the Frobenius calculation below. For each $h\ge1$ we give an explicit finite $\mathbf Q_p(\xi)$-linear combination of $O(p^2h)$ of these iterates which gives $(p-1)H(0)/p$ modulo $p^h$.

## A global difference in the unscaled coordinate

On the integral good-reduction affinoid in $\mathbf P^1$ above the complement of the roots of $D(Y,Z)=Y^{p-1}-Z^{p-1}$ set
$$
 \Theta_p(Y:Z)=\frac1p\int
           \log_p\left(\frac{(xZ-Y)^p}{xZ^p-Y^p}\right)d\nu(x).
$$
For each $x\in\mathbf Z_p^\times$ the two homogeneous polynomials agree modulo $p$ and their common reduction vanishes only over removed residue points. Their ratio belongs uniformly to $1+p\mathcal O^\circ$ on this affinoid, giving one integral rigid function over the completed maximal unramified ring. In particular
$$
 \Theta_p(0:1)=(p-1)H(0)/p,\qquad \Theta_p(1:0)=0,\qquad
 \Theta_p(Y:1)=H(Y)-p^{-1}H(Y^p)
$$
at its classical points. Its coefficients in this unscaled coordinate can lie in the unramified ring.

At precision $h$ one has a rational representative
$$
 \Theta_p(Y:Z)\equiv N(Y,Z)/D(Y,Z)^{2ph}\pmod {p^h},\qquad
                        d_h=\deg N=2ph(p-1).                            \tag{1}
$$
The homogeneous numerator is allowed to reduce to zero. For completeness let $P=(xZ-Y)^p$, $Q=xZ^p-Y^p$. On each residue class of $x$ choose an integral homogeneous lift $A$ of $\bar D^p/\bar Q$. Write $D^p=QA+pB$. In the logarithm expansion of $p^{-1}\log(1+p((P-Q)/p)/Q)$ substitute $Q^{-1}=(A/D^p)(1-pB/D^p)^{-1}$. The term of logarithmic index $k\ge1$ and subsequent binomial index $l\ge0$ has denominator $D^{p(k+l)}$ and coefficient divisible by $p^{k+l-1-v_p(k)}$. Terms with $k+l\ge2h$ vanish modulo $p^h$ for $p\ge5$. Integrating the finitely many remaining numerators under the common denominator gives (1). Compare [the integral Frobenius difference in the period-scaled coordinate](../notes/2026-12-11-one-integral-frobenius-difference-on-the-projective-line-and-all-principal-parts-of-the-original-ordinary-logarithm.md).

## Finite Taylor recovery on the quadratic disk

Put $A(t)=H(\xi t)$ and $c=-m^{(p-1)/2}\in1+p\mathbf Z_p$, where the congruence follows by inertness. Write $a_n=[T^n]A(1+T)$. Every $x-\xi$ is a unit in the unramified quadratic extension, so the expansion on $|t-1|_p<1$ gives
$$
 a_0=B_p,\qquad a_n=-\frac1n\int
          \left(\frac{\xi}{x-\xi}\right)^n d\nu(x),\qquad
                 v_p(a_n)\ge-v_p(n)\quad(n\ge1).                       \tag{2}
$$
Since $\xi^p=-c\xi$ and the measure is even, we have, on the same disk,
$$
                      \Theta_p(\xi t:1)=A(t)-p^{-1}A(c\,t^p).           \tag{3}
$$
Furthermore $\phi\xi=-\xi$ and $\phi\nu=[\alpha^{-1}]_*\nu$. The extra additive logarithm of $\alpha$ multiplies the mass zero. Thus $\phi^kB_p=A(\alpha^k)$ for all $k\ge0$. The $\alpha^k\xi$ have pairwise distinct sixth powers; all remain off the support.

Define
$$
 n_h=2(d_h+h+1),\qquad M=h+\lceil\log_p(n_h+1)\rceil+2,\qquad
 \gamma=\alpha^{(p-1)p^M},\qquad
 z_i=\gamma^i-1,\quad b_i=\phi^{(p-1)p^M i}B_p,\quad 0\le i\le n_h .
$$
The logarithm in the integer bound for $M$ is real. The nodes are distinct because $\alpha$ has infinite order, and $v_p(z_i)\ge M+1$. Set
$$
 \widetilde a_k=\sum_{i=0}^k
     \frac{b_i}{\prod_{0\le l\le k,\ l\ne i}(z_i-z_l)},\qquad
       \widetilde A(1+T)=\sum_{k=0}^{n_h}\widetilde a_kT^k .           \tag{4}
$$
The empty product is one. The divided difference on $T^n$ is zero for $n<k$, one for $n=k$, and the complete homogeneous symmetric polynomial of degree $n-k$ in the nodes for $n>k$, by the divided-difference recursion. By (2) these latter contributions have valuation at least $(M+1)(n-k)-v_p(n)\ge h+1$. Indeed for $r=n-k\ge1$ one has $\log_p(k+r)\le\log_p(n_h+1)+r-1$. Thus (4) gives $\widetilde a_k\equiv a_k\bmod p^{h+1}$ simultaneously through $n_h$. Applying the finite differences term by term is legitimate because the nodes lie in the disk of convergence and there are only finitely many fixed denominators.

Then the single finite expression
$$
 T_{p,h}=\sum_{k=0}^{d_h}(-1)^k[T^k]\,
 \big((\xi(1+T))^{p-1}-1\big)^{2ph}
 \left\{\widetilde A(1+T)-p^{-1}\widetilde A(c(1+T)^p)\right\}         \tag{5}
$$
satisfies
$$
                        T_{p,h}\equiv (p-1)H(0)/p\pmod {p^h}.           \tag{6}
$$
In fact the coefficients of $(c(1+T)^p-1)^n$ through degree $d_h$ have at least $n-d_h$ factors of $c-1$ whenever $n>d_h$. After division by $p$, terms omitted for $n>n_h$ have valuation at least $n-d_h-v_p(n)-1\ge h$, using $v_p(n)\le n/2$. The precision of the retained coefficients in (4) likewise survives this division. Multiplying by the integral polynomial outside the braces, (1) identifies the resulting coefficients through degree $d_h$ with those of $N(\xi(1+T),1)$ modulo $p^h$. Evaluating this polynomial at $T=-1$ gives $N(0,1)$, with $D(0,1)^{2ph}=1$. This proves the result without evaluating the series for $A$ at the boundary of the disk.

If the conjugates are supplied only to finite precision, a sufficient input precision for each is
$$
                  h+1+n_hv_p(\gamma-1)+v_p(n_h!) .
$$
Indeed $v_p(z_i-z_l)=v_p(\gamma-1)+v_p(i-l)$ for $i\ne l$. The denominator of the term indexed by $i$ in (4) has exact valuation $k v_p(\gamma-1)+v_p(i!)+v_p((k-i)!)$, giving the bound. The same $n_h+1=O(p^2h)$ observations serve every coefficient.

The sum of the linear-form coefficients in (5) is $1-1/p$. To see this, replace every $b_i$ by one: the interpolated constant is exactly one, and the remaining polynomial outside the braces has degree $d_h$ and value one at $T=-1$. Thus every finite form $T_{p,h}$ is itself transcendental and nonzero by independence of the orbit. Its valuation can nevertheless grow with $h$. The native value vanishes precisely when all the congruences in (6) have zero right side, and one failure suffices for finiteness of the usual primary at that prime. Infinitely many primes with such a failure have not been obtained.
