# R2564 — A rectangular CM division quotient produces fully split primes with bounded excess at every depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-rectangular-cm-division-quotient-produces-fully-split-primes-with-bounded-excess-at-every-depth.md)。以下保留全部证明正文。

# A rectangular CM division quotient produces fully split primes with bounded excess at every depth

Let $E$ be $G_{137}$ or $G_{219}$, with $G_d:y^2=x^3-d^2x$, or let $E:y^2=x^3+225$. Fix a nontorsion $P\in E(\mathbf Q)$ and let $K$ be the CM field. For good large $p$, write $w_p=v_p(\log_E([N_p]P))$, with $N_p=\#E(\mathbf F_p)$ and the integral formal parameter as in [R2560](../notes/2026-12-12-prescribed-cm-torsion-reductions-of-indivisible-formal-depth-at-split-primitive-divisors.md). All three curves have fixed nonzero rational torsion, so $p\nmid N_p$ for large $p$.

There is a fixed positive-density set of ordinary primes $p$, specified by complete splitting in a fixed torsion field and removal of finitely many primes, with the following property. For **every** $k\ge1$, put $j=k+w_p$, and write $p=\pi\bar\pi$ with $\pi$ the Frobenius generator at the chosen prime of $K$. There are a good ordinary rational prime $q\ne p$ and a place $v\mid q$ of $K$ such that:

* The CM components of $\bar P$ at $v$ have exact orders $p^j,p^k$ in the $\pi,\bar\pi$ directions, respectively. The prime-to-$p$ part is killed by $2$ in the Gaussian case or $3$ in the Eisenstein case.
* The whole group $E[p^k]$ is rational over $\mathbf F_q$. For $b=v_p(q-1)$ one has
$$
 v_p(a_q-2)=b,\qquad k\le b,\qquad
 (b-k)+v_p(w_q)\le w_p-1,
$$
where $a_q=q+1-\#E(\mathbf F_q)$ and $w_q=v_q(\log_E([N_q]P))$.
* In $E(\mathbf F_q)/p^kE(\mathbf F_q)$, the order of the image of $P$ is at least $p^{\max(0,k-w_p+1)}$. More precisely its weaker CM slot already gives order $p^{\max(0,\,2k-b)}$. For non-Wieferich $p$ of the indicated splitting type one gets $p^k\parallel q-1$, $p^k\parallel a_q-2$, full Kummer order $p^k$, and $p\nmid w_q$.

Distinct depths give distinct $q$. No horizontal supposition on the first digit of $P$ is needed. The loss $w_p-1$ is independent of depth.

## Global principal identities and primitive support

Use the CM character $\psi$ normalized so that $\psi(v)$ is the Frobenius endomorphism and $(\psi(v))=v$ at good degree-one places of $K$, and $\psi((x))=x$ when $x\equiv1$ modulo its fixed conductor. These are the usual CM reciprocity properties for these class-number-one curves, with the action on the tangent space indexed by the identity embedding. Use the fixed rational functions
$$
 F_i=x-e_i\quad(e_i=0,d,-d), \qquad\text{or}\qquad F_\pm=y\pm15
$$
respectively. Their zeros and poles lie on $E[2]$ or $E[3]$. Their nonzero divisor multiplicities are prime to every large $p$. Fix a finite set of places above the bad, ramified, conductor, small and denominator primes, including those at which these horizontal divisor descriptions do not extend to the smooth model or their distinct sections collide. Also exclude from witnesses all rational $q$ where $[6]P$ reduces to zero. This is a finite set. At all such finite places an integer $A$ can be chosen so that $U\in P+[A]E(K_v)$ makes every $F_i(U)/F_i(P)$ a unit, and congruent to $1$ to the conductor precision where required. Indeed all $F_i(P)$ are nonzero and finite and compactness of $E(K_v)$ gives arbitrarily small open finite-index subgroups containing $[A]E(K_v)$ for suitable $A$. Include $6$ and $5$ as factors of $A$. Restrict the study primes to complete splitting in $K(E[A])/\mathbf Q$, of positive density. Then $\pi=\psi(\mathfrak p)$ and $\bar\pi$ are both $1\bmod A\mathcal O_K$. Every point formed below stays in the indicated neighborhoods at the fixed places.

Write $P_{j,k}=[\pi^j\bar\pi^k]P$ and, for each $F=F_i$ and $j,k\ge1$, put
$$
 B_{j,k}(F)=\frac{F(P_{j,k})F(P_{j-1,k-1})}
 {F(P_{j-1,k})F(P_{j,k-1})}.
$$
All terms lie in $K^\times$. The character law gives the **exact** identity
$$
 B_{j,k}(F)=\prod_{v}\psi(v)^{v(B_{j,k}(F))}.
$$
Here valuations are normalized prime-ideal exponents; the fixed bad places contribute zero. The places above the varying $p$ also contribute zero. In fact $P_{a,b}$ can specialize to $E[6]$ there only if $[6p^{a+b}]P$ reduces to zero in $E(\mathbf F_p)$, which gives $[6]P=0$ in the residue group since $p\nmid N_p$.

At any remaining place, reduce $P$ and decompose it into its prime-to-$p$ part and its two primary CM slots of exact orders $p^u,p^t$, allowing either exponent to be zero. To meet a divisor section after multiplying by $\pi^a\bar\pi^b$ requires $a\ge u$, $b\ge t$, and the prime-to-$p$ part to be a divisor section. Indeed the multiplier is invertible on the prime-to-$p$ torsion and fixes $E[6]$. The divisor section then stays the same. The depth there is $w_q$ whenever $q$ is split: multiply by $6$, use the formal logarithm and the fact that $6\pi^a\bar\pi^b$ and $N_q$ are units at $q$. More generally the depth at a fixed place is constant for all $a\ge u,b\ge t$, since further factors act étale and fix the section. Thus the local valuation is a fixed signed multiple of the indicator of $a\ge u,b\ge t$, or is identically zero. The rectangular difference is supported **precisely at the two simultaneous primitive thresholds**, with nonzero value requiring $(u,t)=(j,k)$. At an inert rational $q$, residue Frobenius interchanges the two slots while fixing $\bar P$, so $u=t$. Choosing $j>k$ forces every contributing $q$ to split in $K$. Its $\mathcal O_K$-linear Frobenius fixes the two primitive components and hence is the identity on $E[p^k]$. In particular, at any such place,
$$
 v_\pi(\psi(v)-1)\ge j,\qquad v_{\bar\pi}(\psi(v)-1)\ge k,\qquad
 |v(B_{j,k}(F))|=c\, w_q
$$
with $c$ the fixed divisor multiplicity and $p\nmid c$ for large $p$.

## The measured original-place coefficient

Work at the completion at $\bar\pi$, canonically $\mathbf Q_p$. The endomorphism $[\bar\pi]$ is Frobenius on the special fiber, hence fixes the reduction of every rational local point. Write $P=H+\exp(z)$, where $H$ is the unique prime-to-$p$ torsion lift of $\bar P$. Existence and uniqueness follow since $p\nmid N_p$. We have $[\bar\pi]H=H$, $v_p(z)=w_p$. Put $H_a=[\pi^a]H$. On the residue points $[\pi]$ acts as $[p]$, because $[\pi\bar\pi]=[p]$ and $[\bar\pi]$ acts as Frobenius there. Thus all $H_a$ reduce to points of the same exact order, away from $E[6]$ for the large primes under consideration.

Let $D$ denote invariant differentiation for the chosen Néron differential and $G_i=D F_i/F_i$. Expanding $\log B_{j,k}(F_i)$ in the disk of $H_j$ and the disk of $H_{j-1}$ gives first term
$$
 \bar\pi^{k-1}(\bar\pi-1)\pi^{j-1}z
 \left(\pi G_i(H_j)-G_i(H_{j-1})\right).
$$
To see this directly, write $P_{a,b}=H_a+\exp(\pi^a\bar\pi^b z)$ and take the logarithmic difference at $b=k,k-1$ for each $a=j,j-1$. The four constant terms cancel. Each input has valuation at least $k-1+w_p\ge1$. The remainder in the logarithmic first-order evaluation has valuation at least $k+w_p$. Indeed in an integral formal parameter $t$ the unit ratio before logarithm is $1+G_i(H_a)t+O(t^2)$, formal logarithm and its inverse agree with the parameter to the next $p$-adic digit on $p\mathbf Z_p$ for $p\ge5$, and $\log(1+t)$ has the same property. All the functions are units with regular reductions at these points. Therefore, when the bracket is a unit,
$$
 v_{\bar\pi}\bigl(B_{j,k}(F_i)-1\bigr)=k-1+w_p.
$$

At least one bracket is a unit for every $j$. In the Gaussian case $G_i=2y/(x-e_i)$ up to one common fixed nonzero scalar. The projective vector of these functions separates the $x$-coordinates off its branch locus. If all brackets vanished modulo $\bar\pi$, the reductions of $H_j,H_{j-1}$ would have the same $x$, and differ by sign. The required scalar $\pi\bmod\bar\pi$ would then be in $\{\pm1\}$. In the Eisenstein case $G_\pm=3x^2/(y\pm15)$, up to the same harmless choice of differential. Their ratio separates the $y$-coordinate. Equal $y$ off the branch locus makes the two points differ by $(x,y)\mapsto(\zeta x,y)$, $\zeta^3=1$, so the scalar would be a cube root of unity. For these possibilities let $u$ be the corresponding CM unit. If $\pi\equiv u\bmod\bar\pi$ then $p\mid N(\pi-u)=p+1-\operatorname{Tr}(\pi\bar u)$. For large $p$ the trace bound forces $\operatorname{Tr}(\pi\bar u)=1$. But $\pi\equiv1\bmod5$, whereas the traces of the permitted units are $\pm2$ in the Gaussian case and $2,-1$ in the Eisenstein case. This excludes the coincidence in both cases.

In the global product all factors are $1\bmod\bar\pi^k$. For an integer exponent $d\ne0$, the usual odd-prime lifting identity gives
$$
 v_{\bar\pi}(\psi(v)^d-1)=v_{\bar\pi}(\psi(v)-1)+v_p(d).
$$
The computed valuation of the whole product therefore supplies at least one $v$ for which $v_{\bar\pi}(\psi(v)-1)+v_p(w_q)\le k-1+w_p$. At that place put $b=v_{\bar\pi}(\psi(v)-1)$. With $j=k+w_p$ the other slot has strictly greater valuation. In $\mathbf Q_p$ the factors of the Frobenius polynomial consequently have the form $1+X,1+Y$ with $v_p(X)>b=v_p(Y)$. Since $q-1=X+Y+XY$ and $a_q-2=X+Y$, their valuations both equal $b$. The weaker primary component of $E(\mathbf F_q)$ is cyclic of order $p^b$; the projection of $P$ has order $p^k$. Quotienting by $p^k$ leaves order $p^{\max(0,2k-b)}$. This proves the claims including disjointness across $k$, since the unordered pair of component orders is determined by $q$ and $P$.

The constructed primes have two-dimensional residual torsion. The calculation supplies a true-point entry and both rational auxiliary congruences at arbitrary depth. An independent upper bound for the extra usual Selmer directions at infinitely many study primes is still required.
