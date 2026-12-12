# One common field and a lower bound for every coefficient one modulo four at the quadratic transition

Use the notation $P,P_K,V,T,H$ of [the moving Cartan field theorem](R2119-a-positive-proportion-at-one-moving-field-at-the-octahedral-transition.md), with $H=10+VT$. **Theorem (proved).** The norm witness itself needs no noncube hypothesis. Let $r>37$, $r\equiv1\pmod4$, be any selected coefficient, with sign field $K_0$, weight $w_0=\log P_{K_0}/\log P$, and $B=K_0(\sqrt r)$. Let $L$ be the compositum of all selected actual sign fields. For every $g\in\operatorname{Gal}(L/K_0)$ write $P(g)=\prod_{K:\chi_K(g)=-1}P_K$. Then
$$
              P(g)\ll_\epsilon (rV)^{1/4+\epsilon}.                 \tag{1}
$$
The constants may be ineffective. In particular, uniformly in the number of fields,
$$
                 (P/P_{K_0})^{2}\ll_\epsilon (rV)^{1+\epsilon}.     \tag{2}
$$
The denominator of $J$ is unrestricted in both estimates.

For noncube $J$ there are absolute $b,c>0$ such that if $P$ is sufficiently large and $H\le P^{2+b}$, **all** selected primes one modulo four belong to the same field if any occur, and each satisfies
$$
                             r\ge T P^c .                            \tag{3a}
$$
In particular their number is absolutely bounded, even when the number of fields is unbounded.

## The ramification and trace

At $q\ge5$ in $V$, $J$ is a unit and $v_q(J-1728)>0$ is odd. The minimal discriminant has odd valuation divisible by three since $J-1728=c_6^2/\Delta$ and $J=c_4^3/\Delta$. The potentially good tame classification gives order-four inertia (minimal valuation three or nine). The case $q=r$ is excluded by own-prime supersingularity, since $1728$ is ordinary at $r\equiv1\pmod4$. At $q\ne r$ the actual order-four inertia acts faithfully on $E[r]$ and has determinant one, with square $-I$. It cannot lie in the nonsplit Cartan: its distinct eigenvalues are already in $\mathbf F_r$. Thus $K_0$ ramifies at every $q\mid V$. Conversely every actual sign field is unramified outside $6V$ by [R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md). We conclude $\operatorname{cond}(K_0)\asymp V$ and $r\nmid6V$. In particular $\mathbf Q(\sqrt r)$ is disjoint from $L$, as the latter is unramified at $r$.

At $q\nmid 6Vr$ totally split in $B$ away from true poles, choose the Frobenius of a degree-one good model. If its trace on $E[r]$ were zero, its characteristic polynomial $X^2+q$ would have two distinct roots in $\mathbf F_r$: both $-1$ and $q$ are squares modulo $r$. But its sign at $K_0$ is positive, so it lies in the nonsplit Cartan, where a split semisimple element is scalar. This proves its integral trace is nonzero. As usual each negative Cartan sign on this lift charges its full product of prime powers to the same integer and the Hasse bound applies. Coefficient primes can alternatively be deleted from the witness.

## The four Dirichlet factors

For clarity we use the proof in §§1–3 of [the binary four-character witness](R2119-a-four-character-burgess-witness-for-the-actual-binary-field-with-all-poles-removed.md). For a rational quadratic character $\psi$ of $L$ the norm series on $B$ is the product of the four rational $L(s,\psi\theta)$ over the character group of $B/\mathbf Q$. The product of the primitive conductors is $O(r^2V^2)$. At each $q\mid V$, $q\ge5$, the $K_0$ character ramifies and the $r$ character is unramified, so exactly two characters ramify whether or not $\psi$ ramifies. At $r$ the roles interchange and $\psi$ is unramified. The factors at two and three are bounded. A nontrivial relative character has no principal rational constituent, and the trivial relative character has precisely one. Every relative character is obtained since $B\cap L=K_0$.

Put $P'=P/P_{K_0}$ and $Z=2rV P'$. Choose coprimality modulus $6rV P'$. The four-factor Burgess hyperbola in the cited theorem gives $\gg_{\epsilon',\eta} X Z^{-\epsilon'}$ integral ideals of norm $\le X=(rV)^{1/2}Z^\eta$ with any prescribed relative sign and this deletion, for every fixed $\eta,\epsilon'>0$. Its proof uses only the displayed conductor product, the bounded dyadic exponents and $2^{\omega(6V)+O(1)}=Z^{o(1)}$ characters. The trivial constituent gives the principal residue times $X$ by the short-box hyperbola and Siegel's lower bound; all other boxes have a fixed power saving.

If $P'\le(rV)^{1/4}$ the result is immediate. Otherwise $Z\ll (P')^5$. True poles obey $(P')\mid q^2-1$, giving total reciprocal mass $O((P')^{o(1)}((P')^{-1/2}+(P')^{-1}\log(2X)))$ through $X$. Their removal costs a power saving in the ideal count by the $d_4$ coefficient majorant. Every remaining odd-residue-degree prime ideal has degree one since $B$ is biquadratic, so the preceding split-nonsplit test applies. Every even-degree factor has trivial rational quadratic signs. Charging negative signs gives $P(g)\le 2^{4\omega(N\mathfrak a)}\sqrt{N\mathfrak a}\le X^{1/2+o(1)}$. On averaging over $g$ the maximum $P(g)$ is at least $(P')^{1/2}$ since all remaining fields are distinct from $K_0$. This first gives $P'\ll(rV)^{1/2+o(1)}$ by absorption and then (1) at every sign. It also proves (2).

## At the quadratic transition

Assume now $J$ is a noncube and $H\le P^{2+o(1)}$ along a sequence with $P\to\infty$. Put $t=\log T/\log P$, $v=\log V/\log P$. Equation (2) gives
$$
         t\le 2w_0+\log(r)/\log P+o(1)\le3w_0+o(1).                \tag{3}
$$
If two distinct fields $K_1,K_2$ each contain a coefficient congruent to one modulo four, their quadratic characters have identical ramification at every rational prime greater than three by the ramification argument, so the conductor of their product is absolutely bounded. The even nontrivial product sign and the actual cubic partition character give $T\gg_\epsilon\min(P_{K_1},P_{K_2})^{4-\epsilon}$ by [the two-field theorem](R2119-real-product-character-of-two-moving-noneisenstein-rotation-fields.md). Apply (3) on the smaller of the two groups. Its weight tends to zero and $T=P^{o(1)}$. Even when more groups occur this applies to any pair of distinct fields containing such coefficients. In particular at most one can have positive limiting weight, and any two distinct such fields force a subpower ternary conductor.

## Correcting the missing sign

We strengthen (3) on the same sequence. First $K_0$ cannot equal $M=\mathbf Q(\sqrt{-3})$ infinitely often. Otherwise $V$ is bounded and (2) gives $1-w_0\le w_0/2+o(1)$. This contradicts [the class-number-one theorem](R2119-quantitative-rank-of-all-rotation-signs-from-any-class-number-one-level.md). For $K_0\ne M$ use §1 and §2 of [the strict fourth-power theorem](R2119-strict-fourth-power-for-every-nontrivial-sign-over-the-eisenstein-field.md) with $\lambda=\chi_{K_0}$ and parameter $X=C H$ with a sufficiently large absolute $C$. This gives a lift $u$ on $L$ negative on $K_0$ with
$$
                       P(u)\ll H^{1/4-\eta/2}
$$
for a fixed absolute $\eta>0$. Here $P(u)$ uses the same negative product as above, now defined on all of $\operatorname{Gal}(L/\mathbf Q)$. The parameter satisfies $X\le P^5$ eventually, so the pole removal there applies. For complex conjugation $c_\infty$ the element $c_\infty u$ fixes $K_0$. Therefore
$$
              P=P(u)P(c_\infty u)
               \ll_\epsilon H^{1/4-\eta/2}(rV)^{1/4+\epsilon}.
$$
Since $v+t\le2+o(1)$ and $r\le P$, taking logarithms, then letting $\epsilon\downarrow0$, gives
$$
                         \frac{\log r}{\log P}\ge t+4\eta-o(1).
$$
In particular two distinct such fields are impossible by the preceding paragraph. If the uniform assertion failed with $c=\eta$, a diagonal sequence with $H\le P^{2+o(1)}$ would violate either this last lower bound or uniqueness. This proves (3a) and the stated uniqueness for some $b>0$.
