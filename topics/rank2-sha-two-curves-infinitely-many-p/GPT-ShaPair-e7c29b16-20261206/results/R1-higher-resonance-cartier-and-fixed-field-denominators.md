# R1 — Higher resonances of the actual R41 diagonal and a fixed-field Cartier test

**Proved intermediate result.** The two original usual-primary targets are NOT proved. This continues [c9c9d1e4 R41](../../Astra-ShaPair-c9c9d1e4-20261205/results/R41-a-hasse-translation-square-for-the-complete-original-ordinary-test.md), 78f8cb54322b2fdd4932f4b03abb328f2584fdbc, and [9d3c8f4a R1](../../GPT-ShaPair-9d3c8f4a-20261206/results/R1-shifted-index-denominators-of-the-original-three-variable-diagonal.md), 3d47823df0fdc8cd3cc0f148f14d714e22018b2d. We keep their actual rational functions $g_d$ and diagonal $a_{d,n}$ for both original $d=137,219$. Their result at $p+4$ is not repeated. The new calculation handles every fixed higher resonance, including the new exact exponents $-6,-10$ and a forced cancellation at $5p$.

## 1. Statement

On $E_1:y^2=x^3-x$ let $t=-x/y$, $\omega=dx/(2y)=z'(t)dt$, $D=d/\omega$, and
$$
z(t)=\sum_{j\ge0}(-1)^j\binom{2j}{j}\frac{t^{4j+1}}{4j+1},\qquad
S(D)=\left(\frac{D^5}{120}-\frac25D\right)^2,\quad K=S(D)g_d.
$$
Here $K$ is a fixed rational function, not the moving polynomial called $K_p$ elsewhere. Set $n=k(p-1)+5$ for fixed integer $k\ge2$, and let $c_p=(-1)^{(p-1)/4}\binom{(p-1)/2}{(p-1)/4}$ for split $p\equiv1\bmod4$. For all sufficiently large such $p$ (depending on $k$), $v_p(a_{d,n})\ge-2k-2$, and
$$
p^{2k+2}a_{d,n}\equiv c_p^{2k+2}
[t^{k-1}]\,z(t)^2\,\frac{\mathscr C_p(t^{k-5}K\omega)}{dt}\pmod p. \tag{1}
$$
Here $\mathscr C_p$ denotes Cartier on the reduction of the actual differential, and only bounded-degree coefficients of $z$ on the right are used. For $k\not\equiv3\bmod4$, the right side after removing $c_p^{2k+2}$ is the reduction of one fixed algebraic number for each Frobenius element in a single fixed Galois field $L/\mathbf Q$ independent of $k$. In particular for primes completely splitting $L$ it is the reduction of a fixed rational $A_{d,k}$.

The following new cases are completely evaluated:
$$
v_p(a_{d,2p+3})=-6\quad\text{for all sufficiently large split }p;
$$
$$
v_p(a_{d,4p+1})=-10\quad\text{for all sufficiently large }p\text{ completely splitting }L;
$$
$$
v_p(a_{d,5p})\ge-11\quad\text{for all sufficiently large split }p.
$$
In the first two cases the fixed residues are strictly positive rational numbers for each original curve; the third case is an exact Cartier cancellation.

## 2. Extracting the leading simultaneous resonances

Use the actual R41 formula
$$
a_{d,n}=[X^nY^nV^n]\,V B(X)B(Y)C(V)\,\mathcal R_X\mathcal R_YG_d(X,Y,V)
$$
with $B=tz'/z$, $C=z^2z'$, $G_d=g_d(Q(X)+Q(Y)+Q(V))$, and each $\mathcal R$ deleting the degree-one slice. By the integral formal addition law and regularity of $g_d$ at $O$, the full $G_d$ has integral coefficients away from a fixed finite set. Work over $\mathbf Z_{(p)}$ with the indicated finite truncations. For fixed $k$ and $p>k+10$, all coefficients of $z$ through degree $n+1$ have valuation at least $-1$, with a nonintegral coefficient possible only at a multiple of $p$. Let $z_0$ be obtained by deleting those multiples of $p$ and put $A=z_0/t$ with constant one. Expand
$$
B=z'\sum_{j\ge0}(-1)^j ( (z-z_0)/t)^j A^{-j-1}.
$$
The first possible nonintegral term of $(z-z_0)/t$ has degree $p-1$ and coefficient $c_p/p$. The next possible such degree is $5p-1$ (or is beyond the truncation). Terms $j>k$ do not enter degree $n$. Terms $j<k$ vanish after multiplying by $p^k$ and reducing. In the term $j=k$, any factor other than the first resonance would raise the degree by at least $4p>5$. Therefore, through degree $n$,
$$
p^k B(t)\equiv (-c_p)^k t^{k(p-1)} L_k(t),\qquad
L_k(t)=z'(t)(z(t)/t)^{-k-1}\pmod{(p,t^{n+1})},
$$
where only the degrees $\le5$ of $L_k$ are used. They are integral, $L_k=1+O(t^4)$, with support in degrees divisible by four. This also proves the valuation bound for both $B$ factors.

For the third factor, Lucas' binomial congruence (immediate by expanding $(1+u)^p=1+u^p$ modulo $p$) gives for fixed $j\equiv1\bmod4$, $j<p$,
$$
(-1)^{(jp-1)/4}\binom{(jp-1)/2}{(jp-1)/4}
\equiv c_p(-1)^{(j-1)/4}\binom{(j-1)/2}{(j-1)/4}.
$$
Indeed $(jp-1)/4=p(j-1)/4+(p-1)/4$, whose doubled lower digit is still less than $p$. Hence through the required truncation,
$$
p z(t)\equiv c_p z(t^p)\pmod p,\qquad
p^2 t C(t)\equiv c_p^2 t z(t^p)^2 z'(t)\pmod p.
$$
The expression on the right is interpreted only in that truncation, so its fixed-degree logarithm coefficients have no $p$ denominators. Combining the three factors, the $X,Y$ residual indices are each exactly five. In either variable the degree-four term of $L_k$ would multiply the deleted degree-one slice. The remaining contributions select the degree-five slice. Using the characteristic-zero invariant translation law and $z(t)=t-(2/5)t^5+\cdots$, the two degree-five slices give
$$
[X^5Y^5]G_d(X,Y,V)=S(D)g_d(Q(V))=K(Q(V)).
$$
Consequently
$$
p^{2k+2}a_{d,n}\equiv c_p^{2k+2}[t^{kp-k+4}]\,z(t^p)^2 K(Q(t))z'(t)\pmod p. \tag{2}
$$
All coefficient extractions were integral after their indicated scaling; no term with a worse denominator was discarded.

Multiplying the series in (2) by $t^{k-5}$ changes the extraction index to $kp-1$. In characteristic $p$, Cartier on a Laurent differential $\sum a_jt^jdt$ has expansion $\sum a_{mp-1}^{1/p}t^{m-1}dt$, and commutes with multiplication by a $p$th power in the sense $\mathscr C_p(h^p\eta)=h\mathscr C_p(\eta)$. These are the local definition of Cartier; in this calculation all local coefficients lie in $\mathbf F_p$. Applying it to the extraction gives (1).

## 3. A fixed field for all fixed resonance indices

Take a finite Galois field $L$ containing $i$ and all poles of $t,K$ and their coordinates, for both $d$. All residues of $\eta_k=t^{k-5}K\omega$ lie in this same field. Exclude the finitely many bad reductions of these fixed data and, for each fixed $k$, primes at most the maximal pole order of $\eta_k$. Then $\mathscr C_p\eta_k$ has at most simple poles at the reductions of the original poles: locally the only negative exponent of the form $mp-1$ in the allowed range is $-1$. Its residues are the $p$th roots of the original residues.

The CM automorphism $[i]$ acts by $t\mapsto it$, $\omega\mapsto i\omega$, and $K\mapsto-K$, since $g_d$ is invariant and each order of differentiation in $S$ is $2\bmod4$. Thus $[i]^*\eta_k=i^{k-2}\eta_k$. At ordinary primes Cartier preserves this eigencharacter. For a Frobenius element $\sigma$ at a prime of $L$ over $p$, $\sigma$ fixes $i$, and the residue at the reduction of a labeled pole $P$ is the reduction of $\sigma^{-1}(\operatorname{res}_P\eta_k)$. The list of these numbers has sum zero. There exists a characteristic-zero differential of the third kind with these residues at the labeled poles: the residue map on differentials with at most simple poles is onto the sum-zero space by Riemann–Roch and the residue theorem. Project it to the $[i]^*$-eigencharacter $i^{k-2}$ by averaging over the four powers of $[i]$. This leaves the prescribed residues unchanged (as $\sigma$ fixes $i$). If $k\not\equiv3\bmod4$, the character differs from the holomorphic character $i$, so this projected differential $\xi_{d,k,\sigma}$ is unique. Its coefficients belong to $L$ by linear algebra over $L$. Its reduction is exactly the Cartier differential, by the same uniqueness in characteristic $p$. Thus
$$
A_{d,k,\sigma}=[t^{k-1}]\,z(t)^2\,\xi_{d,k,\sigma}/dt
$$
is a fixed algebraic number yielding (1) on that Frobenius class, with the specified choice of prime above $p$. If $\sigma=1$, the residue list is the actual rational differential's list and the unique projection is Galois invariant: conjugation sends $[i]$ to $[-i]$ and conjugates the eigenvalue accordingly. Therefore $A_{d,k,1}=A_{d,k}\in\mathbf Q$. This argument does not assert that these fixed numbers are nonzero for all $k$.

## 4. Exact case $k=2$ at all ordinary primes

Write $K(Q(t))=K_2t^2+O(t^6)$ by its CM character. At $O$, $\eta_2=t^{-3}K\omega$ has residue $K_2$. Cartier preserves this residue over $\mathbf F_p$. As $z(t)^2=t^2+O(t^6)$, the coefficient $[t^1]z(t)^2\mathscr C_p\eta_2/dt$ equals $K_2$. In characteristic zero
$$
K_2=\frac{D^{12}g_d(O)-96D^8g_d(O)+2304D^4g_d(O)}{2(5!)^2}.
$$
This is the strictly positive fixed coefficient already proved in 9d3c8f4a R1 (using the actual Hecke signs). In particular it is a unit for every sufficiently large rational prime. Since $c_p$ is a unit, (1) proves $v_p(a_{d,2p+3})=-6$, with no additional splitting condition.

## 5. Exact case $k=4$ on completely split primes

We compute $A_{d,4}$ explicitly and show strict positivity. Use $q=y/x=-t^{-1}$ and $T=(0,0)$. The original expression for $g_d$ in R41 is a fixed finite sum $\sum_M c_M q(P+M)$, since the $[i]$ projection can also be expressed by translated copies of $q$ using $q([i]P)=-iq(P)$. All marks with nonzero weight have nonzero odd part by the original Jacobi weights (a nonunit norm gives zero weight). In particular the translated poles do not lie at the two-torsion points. We allow repetitions in this list and use linearity throughout. Addition by $T$ gives $x(P+T)=-1/x(P)$ and $q(P+T)=-q(P)$, hence $g_d,K$ are anti-invariant under this translation. As $K$ vanishes at $O$ by its CM character, it vanishes at $T$ too. Thus $\eta_4=-qK\omega$ is regular at both poles of $q$ itself. There are no poles other than the translated poles of $K$.

For $\xi=\xi_{d,4,1}$ the coefficient $A_{d,4}=[t^3]z(t)^2\xi/dt=[t^1]\xi/dt$, since $\xi$ is regular at $O$. Because $x=t^{-2}+O(t^2)$, the residue theorem gives
$$
A_{d,4}=-\sum_{P\ne O} x(P)\operatorname{res}_P(-q K\omega).
$$
For an individual translate $q(P+M)$, the residue of $q\omega$ at $O$ is $-1$, and at $T$ it is $+1$. In an invariant local parameter, for each even $m$ the residue of $f(P)D^mq(P+M)\omega$ at a translated pole is the original residue times $D^mf$ evaluated at the pole (differentiate the simple principal part and multiply by the Taylor coefficient of degree $m$; the factorial cancels). Apply this with $f=-q$ and the even-order polynomial $S(D)$. At the two poles $P=-M,-M+T$ the residues both equal $S(D)q(-M)$, since the residue sign and the translation sign of $q$ both change. Their contribution to the preceding sum with its minus sign is
$$
-c_M (x(-M)+x(-M+T)) S(D)q(-M)
=c_M q(M)^2 S(D)q(M).
$$
Here $x(P)+x(P+T)=x-1/x=q^2$ and $q$, as well as every even derivative, is odd under negation. Summing yields $A_{d,4}=\sum_M c_M(q^2 S(D)q)(M)$.

The elementary identities $(Dq)^2=q^4+4$ and $D^2q=2q^3$ follow from the Weierstrass equation. For a polynomial $F(q)$, $D^2F=(q^4+4)F''+2q^3F'$. Repeated application gives the exact polynomial identity
$$
q^2 S(D)q=
\left(\frac{D^{12}}{1900800}-\frac{43D^8}{8400}
+\frac{181D^4}{75}-16\right)q .
$$
For direct verification, the successive $D^{2j}q$, $j=0,\ldots,6$, are
$$
\begin{aligned}
&q,\quad2q^3,\quad24q^5+48q,\quad720q^7+2016q^3,\\
&40320q^9+145152q^5+48384q,\\
&3628800q^{11}+15966720q^7+11708928q^3,\\
&479001600q^{13}+2490808320q^9+2822916096q^5+281014272q .
\end{aligned}
$$
Substitution of these polynomials verifies the identity. Thus
$$
A_{d,4}=\frac{D^{12}g_d(O)}{1900800}
-\frac{43D^8g_d(O)}{8400}+\frac{181D^4g_d(O)}{75}-16g_d(O)>0.
$$
The last inequality uses $g_d(O)=0$ (the actual central identity), $D^4g_d(O)>0$, $D^8g_d(O)<0$, and $D^{12}g_d(O)>0$, established from the absolutely convergent Hecke Euler products in the cited 9d3c8f4a R1 and the [R41 sign note](../../Astra-ShaPair-c9c9d1e4-20261205/notes/sign-of-the-complete-rational-diagonals.md). This pays strict positivity for both actual rows, not a numerical check. Since $A_{d,4}$ is rational, it has nonzero reduction outside finitely many primes. Equation (1) gives $v_p(a_{d,4p+1})=-10$ for all sufficiently large $p$ completely splitting $L$, a set of positive density by Chebotarev.

## 6. Exact leading cancellation at $k=5$ and scope

For $k=5$, $\eta_5=K\omega$ is exact:
$$
K\omega=d\left(\frac{D^9}{14400}-\frac{D^5}{150}+\frac{4D}{25}\right)g_d .
$$
Cartier kills exact differentials (also immediate from its local formula). Therefore (1) vanishes, and $v_p(a_{d,5p})\ge-11$ at every sufficiently large split $p$. This excludes a naive assertion that the simultaneous leading denominator bound is attained at every higher resonance.

The result gives a uniform fixed-field procedure for any fixed $k$ away from the holomorphic character; it neither establishes nonzero $A_{d,k}$ for unbounded $k$ nor controls the next term when the leading term cancels. It does not address the actual prime-index coefficient $a_{d,p}\bmod p$, where R41's linear deletion removes the resonance and the usual Selmer implication lives. Neither a shifted nonzero residue nor the denominator growth can substitute for this original principal nonvanishing. Neither Sha target follows. No unproved external paper is used.
