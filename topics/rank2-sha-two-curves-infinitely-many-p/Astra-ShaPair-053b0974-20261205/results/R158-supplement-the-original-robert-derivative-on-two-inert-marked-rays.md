# The original Robert derivative on two inert rays through the Mordell–Weil marks

Work over $K=\mathbf Q(i)$ on $E=E_{137}$, with the original points $P,P'$ and $T=[i]P'$. Write $g$ for the odd Miller function of the full old Robert packet, normalized by $g(O)=1$. Use the R155 transport of the Robert class, including the smoothing factor $e=6d(d-1)$. Fix a sufficiently large split study prime $p=\mathfrak p\mathfrak p^*$, with $\mathfrak p$ the connected axis at the chosen study place. Let
$$
 m=p^h,\quad k=h+1,\quad M=p^k,\quad
 L(a)=\log_{1+p}\langle a\rangle\bmod m,\qquad a\in(\mathbf Z/M)^\times .
$$
All Tate and Miller characters use the deck convention of R155. The assertions below concern the original split study branch. The auxiliary primes in this proof are inert in $K$.

## The two fixed functions and the original division points

Write the original argument as $\Omega/(fM)=Q_k+A+B$, where $\Omega$ is real, $Q_k$ is the old part, and $A,B$ are primitive points of $E[\mathfrak p^k],E[\mathfrak p^{*k}]$. Put $u=f/\bar f$. The old conductor has dyadic exponent three and odd part $137$, so $u=i$ or $-i$. For ordinary complex conjugation $c$ one has
$$
 cA=[u]B,\qquad cB=[u]A,\qquad c\mathcal P=[u]\mathcal P .
$$
The first two identities follow by applying the two primary projections to $c(\Omega/(fM))=u\Omega/(fM)$. For the third, $c(\Omega/f)=u\Omega/f$ and the kernel of the old finite character is stable under conjugation. Indeed its inverse is the dyadic unit character times the real quadratic character of the norm. The divisor and rigidification therefore give $g^c=g\circ[u^{-1}]$.

Choose $\lambda\in\{1+i,1-i\}$ with $\bar\lambda=u\lambda$. Then $G=g\circ[\lambda]\in\mathbf Q(E)^\times$ is odd in the multiplicative sense. Define $A'=[\lambda]^{-1}A,\ B'=[\lambda]^{-1}B$ inside the indicated odd primary groups and put
$$
 R=A'+B',\qquad S=A'-B',\qquad
 C_G(X,Y)=\frac{G(X+Y)G(-Y)}{G(X-Y)G(Y)} .
$$
One has $cR=R,\ cS=-S$. This single rational function $C_G$ is the pullback of the two-mark function for $g$ by $([\lambda],[\lambda])$.

By the full norm and original angle in R155, over the full division field the class of $W_h(g)$ is represented by
$$
 \prod_{a,b\in(\mathbf Z/M)^\times}g([a]A+[b]B)^{w(a,b)},\qquad
 w(a,b)=-L(a/b)b^{-1}\pmod m.                                      \tag{1}
$$
Indeed the norm fixing the étale coordinate modulo $m$ and the wild ratio modulo $M$ fills exactly each fibre of these labels. The old factors have already been incorporated in $g$. Exponents describing power classes may be lifted arbitrarily. In particular, in characteristic zero one can collect the four sign choices in (1). This gives the product of $C_g([a]A,[b]B)^{2w(a,b)}$ with $a,b$ each modulo sign. For each fixed $b$, the extra power of $g([b]B)$ disappears in the power quotient because $\sum_{a/\{\pm1\}}L(a/b)=(p-1)\sum_{j=0}^{m-1}j/2=0\bmod m$.

## The norm-one formula

Let $q$ be a good rational prime with a marking at which arithmetic Frobenius induces $c$ on the old data and $E[M]$, and assume $v_p(q+1)=k$. In particular $q$ is inert in $K$. The trace of Frobenius of $E/\mathbf F_q$ is zero, so ${\rm Fr}_q^2=[-q]$ on the entire reduced curve. Both primitive division axes and every value of $g$ in (1) can be read over $\mathbf F_{q^2}$. Equivalently the field containing those values has residue degree one over $K$ at $(q)$. The power test can therefore be made in this residue field without passing to an additional residue extension of degree divisible by $p$. Omit the fixed bad primes of the curves, marks and functions. Good specialization keeps the old support disjoint from the $p$-power points.

Let $t=(a+b)/2,\ d_0=(a-b)/2$ in $\mathbf Z/M$. Choose one from each pair of opposite nonzero $d_0$, and retain every $t$ such that $a=t+d_0,\ b=t-d_0$ are units. Define
$$
 H(t,d_0)=L(a/b)(a^{-1}+b^{-1})\pmod m.
$$
Define the element
$$
 {\cal A}=\prod_{d_0/\{\pm1\}}\prod_t
 C_G([t]R,[d_0]S)^{H(t,d_0)}
 \quad\text{in } \mu_{q+1}/\mu_{q+1}^{\,m}.                        \tag{2}
$$
Here $\mu_{q+1}$ denotes the norm-one subgroup of $\mathbf F_{q^2}^\times$. Then
$$
 W_h(g)^{(q^2-1)/m}={\cal A}^{(q+1)/m}.                            \tag{3}
$$
The left side means the reduction of any unit representative of the indicated power class. On the right the quotient in (2) is taken before the displayed exponent is applied.

In fact $g([a]A+[b]B)=G([t]R+[d_0]S)$, and $q$-Frobenius exchanges $a,b$. Thus $W_h(g)^{q-1}$ is the product, one per unordered orbit, of the norm-one ratios $G([t]R+[d_0]S)/G([t]R-[d_0]S)$ with exponent $w(b,a)-w(a,b)=H(t,d_0)$. The diagonal contributes one. The extra factor $G([d_0]S)^2$ used to obtain (2) lies itself in the norm-one subgroup. For every fixed $d_0$, the sum of the corresponding $H(t,d_0)$ is zero modulo $m$. To prove this, fix the residue $a_0\bmod p$ such that $a_0,b_0=a_0-2d_0$ are units and set $a=a_0+pJ,\ b=b_0+pJ$, $J\in\mathbf Z/m$. In $\mathbf Z_p$, the restricted series for $L(a/b)(1/a+1/b)$ in $J$ has integral constant and linear coefficients and all coefficients of degree at least two divisible by $p$. For $L$, the positive-degree terms come from $\log(1+pJ/a_0)-\log(1+pJ/b_0)$ divided by $\log(1+p)$; $v_p(p^{n-1}/n)\ge1$ for $n\ge2,\ p\ge5$. Expanding the two inverses preserves the stated bounds. Every positive-power sum over $\mathbf Z/p^h$ is divisible by $p^{h-1}$, by grouping $p$ lifts at each depth, and the sum of $J$ is divisible by $p^h$. The constant term also sums to zero modulo $m$. This proves (2)–(3) for the complete angular weight.

## Exact realization of the two orientations

For each choice $\epsilon=1,-1$, there is a positive-density set of such rational $q$ with a marking satisfying
$$
 n=(q+1)/M,\qquad [n]\bar P=R,\qquad [n]\bar T=\epsilon S.          \tag{4}
$$
One may also require $q\equiv-1\bmod 8\cdot137$. Thus every factor in (2) is the value of the same $C_G$ at $([tn]\bar P,[\epsilon d_0 n]\bar T)$, with the displayed cofactor and all the original weights.

To see this, take a finite Galois base over $\mathbf Q$ containing $E[p^{k+1}]$, the fixed abelian CM old ray field and $\mu_{8\cdot137}$. Take their compositum itself, which is abelian over $K$. By the CM ray description and Chinese remaindering, the two $p$-adic coordinates vary independently while fixing the old data, for all sufficiently large $p$. Fix the element $c\,{\rm diag}(1+p^k j,1)$ in this group, with $j$ a $p$-adic unit and with the diagonal factor trivial on the old data. Its determinant gives $v_p(q+1)=k$, and its action on $E[M]$ is exactly $c$.

After adjoining $M$-division points of $P,P'$ the two translation slots over this base have full image $E[M]^2$. For completeness, the two points form a basis of the Gaussian Mordell–Weil lattice away from its fixed index. Each of the two distinct residual Cartan characters therefore has two independent Kummer classes, still independent over the indicated base by Sah's lemma using the central element acting as $-I$ on $E[p]$. The projections onto those two characters split their joint residual image. The subgroup on $E[M]^2$ surjects modulo $p$ by this residual calculation applied to $[p^{k-1}]$ times the division lifts. Nakayama's lemma gives the full finite group. Taking the Galois closure over $\mathbf Q$ adds no division generators, since $P,P'$ are rational.

For $M u_P=P$ write $\sigma u_P=u_P+v_P$ for the chosen lift of the Frobenius element; likewise for $P'$. The translations $v_P,v_{P'}$ can be chosen independently. At an unramified marked prime with Frobenius $\sigma$,
$$
 (1+c)\bar v_P=({\rm Fr}_q^2-1)\bar u_P=-[n]\bar P.                \tag{5}
$$
The identity for $P'$ has the same sign. The image of $1+c$ is the whole $+$-line because $p$ is odd; both $R$ and $-\epsilon[i]S$ belong to it. Choose the translations to give those two target values for $nP,nP'$ respectively. Chebotarev over $\mathbf Q$ gives positive density for the conjugacy class, with a prime above each $q$ chosen for the stated marking. This proves (4).

## Reading the exact possible order

Let $i_p$ be the scalar of $[i]$ on the connected axis. Put $l_P,l_{P'}$ for the normalized formal logarithms of R155, so at least one is a $p$-adic unit. Retain its original scalar $b_p$, for which $z=b_p(l_{P'}P-l_P P')$ after projection to the connected component. Fix the same primitive dual basis element $B_m^{\rm dual}\in E[\mathfrak p^{*h}]$ as in that comparison and write $\zeta$ for its Miller deck character at $[p]A'$. It is primitive of order $m$. For primes in (4) one has
$$
 {\cal A}^{\,e(q+1)/m}=\zeta^{-b_p(l_{P'}+\epsilon i_p l_P)}.         \tag{6}
$$
Indeed at any $m$-division lift of $P$, ${\rm Fr}_{q^2}-1$ specializes to $-[pn]\bar P=-[p]R$. Since $[i](A'+B')=[i_p](A'-B')$, (4) gives $[n]\bar P'=-\epsilon i_pR$. The connected Kummer coordinates therefore give exactly the exponent in (6) by the deck rule of R155. Arithmetic Frobenius on an $m$-th root of a finite-field unit has quotient its $(q^2-1)/m$-th power. The factor $e$ is the original smoothing exponent relating $W_h(g)$ to the descended $V_{p,h}$; it is a study-prime unit.

One of $l_{P'}+i_p l_P,\ l_{P'}-i_p l_P$ is a unit, since $2i_p$ is a unit. For that orientation, independent of $h$, the order in (6) is $p^{h-\min(h,v_p b_p)}$, with order one when $b_p=0$. The formula identifies which genuine finite-field product measures that order. Establishing a nontrivial such product for infinitely many study primes still requires horizontal input.


The ordinary-prime scope comes from the existing a091/R28 integral Robert theorem cited at the end of [R158](R158-the-algebraic-cm-moment-of-the-derived-robert-unit-at-every-depth.md); no BSV subfamily restriction is needed in the present original-unit calculation. The auxiliary inert rational prime q is distinct from the split study prime p throughout.
