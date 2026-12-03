# R25 — The first two original binomial moments at one auxiliary prime

**Proved intermediate result. All classes, torsion points and local jets below are the original marked ones. The infinite-prime usual Sha assertion remains open.**

Keep $K=\mathbf Q(i)$, $F=K(\sqrt{137},\sqrt{219})$, $E=E_1$, the separately marked functions $f_d=(d\log R_d)/\omega$, $S_q\in E[q]$, $r$, $m=q^2-1$ and $H=F(E[q])$ of the [single-derivative note](R25-supplement-original-projection-and-integral-budget.md). Here $q\equiv3\bmod4$ is a sufficiently large rational prime. Define the **same characteristic-zero numbers for every study prime**
\[
 B_{d,q,k}=\sum_{j=0}^{m-1}\binom jk f_d([r^j]S_q)\quad(k\ge0).
 \tag{1}
\]
Thus $B_0=0$ and $B_1$ is the first derivative from that note. All the $C B_k$ are algebraic integers for its same fixed integer $C$.

Let $p$ be a sufficiently large ordinary prime dividing $q+1$. Choose either prime $\mathfrak p$ of $K$ above $p$. Write $B=K(E_d[\mathfrak p])$, $\Delta=\operatorname{Gal}(B/K)$, $\xi:\Delta\to\mathbf F_p^\times$ for the action on the line, $\psi=[\xi]$ for its Teichmüller lift, and
\[
 r_0=\dim_{\mathbf F_p}(\operatorname{Cl}(B)\otimes\mathbf F_p)^\psi.
\]
The two choices of $\mathfrak p$ give the same $r_0$ by complex conjugation on the two marked CM axes of the rational curve. Then
\[
             C B_{d,q,k}\in p\mathcal O_H
       \qquad(0\le k<\min\{r_0,p\}).
 \tag{2}
\]
In particular $\dim\operatorname{Sel}_p(E_d/\mathbf Q)\ge4$ forces (2) for $k=1,2$, by the ordinary class-group comparison $r_0\ge\dim\operatorname{Sel}_p-1$. This includes ordinary primes with $v_p(q+1)=1$. The $k=2$ assertion uses the finite group ring in the *same* auxiliary prime. No auxiliary square of a prime is invoked as a squarefree Kolyvagin index.

### The finite group-ring calculation

Put $n=p^{v_p(m)}$ and let $K_q/K$ be the degree $n$ subfield of the Gaussian ray field at $(q)$. The group is the $p$-quotient of $(\mathcal O_K/q)^\times/\mathcal O_K^\times$, canonically identified with its $p$-Sylow. It is totally ramified at $(q)$, whereas $B$ is unramified there. For $L=BK_q$ the group over $K$ is $\Delta\times P$ with $P=\operatorname{Gal}(K_q/K)$. Write $\mathscr R=\mathbf Z_p[P]$, $\mathfrak m=(p,\sigma-1)$ and $I=(\sigma-1)$ in $\mathbf F_p[P]$. In these rings $\sigma$ denotes a generator of $P$.

Use the finite set $\Sigma$ of all places ramified in $L/K$ together with the infinite place. For comparison with the full-conductor version one can add $\bar{\mathfrak p}$: its Frobenius is nontrivial in $\xi$ and the extra Euler factor is a unit after taking the $\psi$ component and passage to $\mathscr R$. Use $T=\{\mathfrak a\}$ with $\mathfrak a=(2+i)$ and $V=\{\infty\}$. This $T$ makes the group of marked $\Sigma$-units torsion-free: an element of finite order equal to one modulo a place at 5 has 5-power order, and $L/K$ is unramified there. No nontrivial 5-power root of unity belongs to that unramified local field. The actual smoothing at $\mathfrak a$ is the one in the single-derivative note.

By Bley's Theorem 4.2 and Corollary 4.3 the $p$-part of the equivariant Tamagawa number conjecture holds for $L/K$: $p$ splits and $h_K=1$. Therefore BKS's determinant description of the rank-one Rubin–Stark element holds over $\mathscr R$. More explicitly, let $\mathcal P\xrightarrow{A}\mathcal P'$ be the $\psi$ part of the two-term finite Weil–étale complex in degrees zero and one. The modules are finite free $\mathscr R$-modules of equal rank $D$. The first cohomology in degree zero is $U=(\mathcal O_{L,\Sigma,T}^\times\otimes\mathbf Z_p)^\psi$, a saturated $\mathbf Z_p$-submodule of $\mathcal P$ because $\mathcal P/U$ embeds in $\mathcal P'$. The transpose Selmer group in degree one is the cokernel of $A$. Its canonical quotient at the chosen infinite place is free of rank one over $\mathscr R$. Choose the standard BKS basis with this as first coordinate: $A$ has zero first row. With the zero row deleted, the coordinates of $\epsilon=(\epsilon^V_{L/K,\Sigma,T})^\psi$ in $\mathcal P$ are the signed $(D-1)$-minors of the remaining matrix, times a common unit. These are exactly (24), Theorem 5.14, Lemma 5.20, and the displayed cofactor computation in the proof of Theorem 7.5 in the published 2016 BKS paper (the numbering in earlier preprints differs). [Bley, Doc. Math. 11 (2006), Theorem 4.2](https://doi.org/10.4171/dm/205) · [Burns–Kurihara–Sano, Doc. Math. 21 (2016), §§5.4–5.7 and 7.3](https://doi.org/10.4171/dm/540).

To compute the corank of the residual matrix, take the derived $P$-coinvariants of this very complex. It gives the complex for $B/K$ with the *same* $\Sigma,T$. Since the terms are free and degree one is the top, the cokernel after reduction modulo $\mathfrak m$ is the mod $p$ reduction of the $\psi$ component of the transpose Selmer group of $B$. Over $\mathbf Z_p$ the latter fits in the exact sequence
\[
 0\longrightarrow (\operatorname{Cl}^T_\Sigma(B)\otimes\mathbf Z_p)^\psi
 \longrightarrow \operatorname{Sel}^{\rm tr}_{B,\Sigma,T}{}^\psi
 \longrightarrow (X_{B,\Sigma}\otimes\mathbf Z_p)^\psi\longrightarrow0.
\]
The rightmost group is free over $\mathbf Z_p$. Its $\psi$ rank is at least two: the unique complex place and $(q)$ both split completely in $B/K$, since $\xi(\operatorname{Fr}_{(q)})=-q=1\bmod p$. A nontrivial $\psi$ removes the single global augmentation relation. Each old ramified place of $B/K$ has nontrivial inertia in $\xi$, which is faithful on $\Delta$. A place at $\bar{\mathfrak p}$ if included has nontrivial Frobenius. Hence these old prime divisors have zero $\psi$ component. The ordinary class group modulo all $\Sigma$-prime classes therefore loses at most the *one* generator from primes at $(q)$, and the ray class group surjects onto the ordinary $\Sigma$-class group. Consequently the leftmost group has residual generator rank at least $r_0-1$. The full residual cokernel has dimension at least $r_0+1$. After deletion of the infinite zero row, it has dimension at least $r_0$. This is a calculation after descent, without a capitulation or a control assumption on the class group upstairs. [Bullach–Macías Castillo, Lemma 2.3(i)–(iii)](https://doi.org/10.1017/S0305004125000283).

Row and column elimination of unit entries over the local ring now leaves at least $r_0$ rows all of whose entries lie in $\mathfrak m$. Each maximal minor lies in $\mathfrak m^{r_0}$. We have proved $\epsilon\in\mathfrak m^{r_0}\mathcal P$. We use this inclusion in the projective ambient module only.

### The original marked first jet over the residue field

The $\psi$-projection of the semilocal group at $\mathfrak p$ consists of units, since inertia on the valuations is trivial and $\xi$ is nontrivial there. In $B$ the prime at $\mathfrak p$ is totally tamely ramified of degree $p-1$ (the formal CM line), with residue $\mathbf F_p$. In $L/B$ the primes above it are unramified. Choose a uniformizer $t$ in $B_{\mathfrak p}$ and use its images at all these places. For a local unit $u$, the map
\[
 j(u)=\big((u/[\bar u]-1)/t\bmod t\big)_{w\mid\mathfrak p}
\]
is an additive first-jet homomorphism, where $[\bar u]$ is the Teichmüller lift. It factors through $U/pU$. The target $\mathcal J=\bigoplus_{w\mid\mathfrak p}k_w$ is a free $\mathbf F_p[P]$-module by the finite-field normal basis theorem for the decomposition group followed by induction to $P$. The map is $P$-equivariant. The group algebra of a finite group over a field is Frobenius; its regular module is injective. Indeed $\mathbf F_p[P]\simeq\operatorname{Hom}_{\mathbf F_p}(\mathbf F_p[P],\mathbf F_p)$ via the coefficient of the identity, and a vector-space functional extends from any vector subspace. Thus $j$ extends from the embedded $U/pU\subset\mathcal P/p\mathcal P$ to the latter as an $\mathbf F_p[P]$-linear map. The previous inclusion gives
\[
                     j(\epsilon)\in I^{r_0}\mathcal J.           \tag{3}
\]
Only an actual first jet modulo $p$ is used. There is no assertion that $j$ lifts to a $\mathbf Z/p^k$ map with the same rational function $f_d$.

For clarity, identify the original argument of (3). Bullach–Hofer Example 2.3(c), by Kronecker's second limit formula, gives $\epsilon=\delta_T\delta_{\mathfrak a}^{-1}N(\psi_{\mathfrak f\mathfrak m_L,\mathfrak a})$ for Robert's true smoothed unit, where $\mathfrak m_L$ is the conductor and the auxiliary modulus $\mathfrak f$ injects the four scalar units. Take $\mathfrak f=(1+i)^3$; the added dyadic exponents disappear by the same-prime Robert norm relation, and $\delta_T=\delta_{\mathfrak a}$. Thus one may use the single-derivative note's fully labelled Gaussian marks on the product of the CRT factors $G_d$, $\mathbf F_p^\times$, $(\mathcal O_K/q)^\times$. Norm on the last factor down to $P$, with its prime-to-$p$ kernel $D'$, gives the function on $P$ whose values are the conjugates of
\[
                      u_d=\sum_{v\in D'} f_d([v]S_q).
\]
More precisely the vector of these conjugates represents $j(\epsilon)$ up to an invertible element of $\mathbf F_p[P]$ and a nonzero scalar in the enlarged residue field: the $G_d$ weight is the quadratic character, the formal $\mathfrak p$ weight is $w^{-1}$, and in the jet $t([w]P_0)/t(P_0)=w$ for the chosen formal $\mathfrak p$-torsion $P_0$. For $t$ as chosen in $B$ the ratio with this formal parameter is a fixed nonzero scalar in the fully marked unramified enlargement, independent of $P$. The unit group factor is explicit. Simultaneous negation of the formal and auxiliary indices changes sign only in the formal weight; $-1\in D'$. The R28 identity (5) therefore replaces the theta sum by its $R_d$ version with multiplier $5-\chi_d(5)\alpha[\alpha]_P^{\pm1}$, $\alpha=-1+2i$, up to CRT translations, fixed differential and prime-to-$p$ scalar factors. The augmentation is $5-\chi_d(5)\alpha$; its Gaussian norm is 20 or 40, making it a unit in $\mathbf F_p[P]$ for the primes considered. This treats the carry caused by multiplying the auxiliary index by $\alpha$ in the entire group ring. No identification of the primitive $S_q$ modulo sign or units replaces its true labelled conjugates. The detailed divisor identity, projection and localization are in the [single-derivative note](R25-supplement-original-projection-and-integral-budget.md). [Bullach–Hofer, Doc. Math. 28 (2023), Example 2.3(c)](https://doi.org/10.4171/dm/907).

Consequently $u_d$ in the enlarged residue algebra lies in $I^{r_0}$. Write $m=m'n$ with $(p,m')=1$, and take $\sigma=[r^{m'}]$. For $0\le k<\min(r_0,p)$, write $j=m't+nh$ via the CRT decomposition, where $t\bmod n$ is the $P$ coordinate and $h\bmod m'$ indexes $D'$. Because $k<p$, $\binom jk\bmod p$ is a polynomial in $t$ of degree at most $k$. The operator $\sum_{t=0}^{n-1}\binom t\ell\sigma^t$ belongs to $I^{n-1-\ell}$ for $0\le\ell\le k$; apply the $\ell$th Hasse derivative to $\sum_{t=0}^{n-1}X^t=(X-1)^{n-1}$ in $\mathbf F_p[X]$, then multiply by $X^\ell$. These operators annihilate $I^{r_0}$ because $I^n=0$. This gives (2) at the chosen embedding. All embeddings and either Gaussian axis give the same argument; $H$ is unramified at $p$. Thus the asserted divisibility is by the rational $p$ throughout $\mathcal O_H$.

### Size and sharp valuation of the second moment

For each complex embedding, the $q$-torsion grid has separation $\gg 1/q$ on the fixed torus, and the fixed tame simple poles are at distance $\gg 1/q$ from the grid (their orders have a fixed common multiple coprime to $q$). Summing the reciprocal distances in annuli gives $\sum_{v\ne0}|f_d([v]S_q)|\ll q^2$. Thus $|CB_{d,q,k}|\ll_k m^{k+1}$; $k=2$ yields $O(m^3)$. The larger exponent comes from the weight $\binom j2$, while the pole order stays one.

Write $B_1,B_2,f$ for that row, and $\delta=\sigma_q-1$ with $\sigma_q$ the *full* multiplier $r$ over $F$ on $H$. Shifting indices in (1), including the wrap at $j=0$, gives
\[
       \delta B_1=m f(S_q),\qquad
       \delta B_2=-B_1+\frac{m(m-3)}2 f(S_q),\qquad
       \delta^2 B_2=m\left(\frac{m-3}2(\sigma_q-1)-1\right)f(S_q).
 \tag{4}
\]
For all large $q$, $f(S_q)\ne0$. If $B_2=0$, the last equality would make $f(S_q)$ an eigenvector of finite-order $\sigma_q$ with eigenvalue $(m-1)/(m-3)>1$. Hence $CB_2$ has nonzero absolute norm.

There is also a uniform valuation ceiling. Suppose $p^{v_p(m)+1}$ divides $CB_2$ at all places of $H$. By (4), reduction at any such place yields $3f([r]Z)=f(Z)$ for **every** nonzero $Z\in E[q]$, by conjugating (4) by the full multiplier group and using $p>3$. At some such $Z$ the reduced $f$ is nonzero, by its fixed degree. Write $2=r^t\bmod q$ in the Gaussian residue field. Iteration gives $f([2]Z)=3^{-t}f(Z)$ on the whole punctured $q$-torsion grid. The reductions are away from the fixed bad primes and all these grid points are distinct, away from the poles. For $m>5\deg f$, the rational function $f\circ[2]-3^{-t}f$ must vanish identically, since the sum of the pole degrees is at most $5\deg f$. This is impossible: the degree of the nonconstant $f\circ[2]$ is four times that of $f$. Thus the full rational integral content of $C B_2$ has valuation at most $v_p(m)$. If $p\parallel m$ and $r_0\ge3$, the contents of **each** $C B_1$ and $C B_2$ have exact $p$-valuation one. In particular, the second moment is an additional residue constraint, not a second power of $p$ in either integer.

Every tested bad $p$ contributes $[H:\mathbf Q]$ powers to the rational norm of $CB_2$, but $\prod_{p\mid q+1}p\le q+1$ is permitted by its $O(m^3)$ normalized archimedean bound. A possible correlation between the two twists or between different auxiliary levels that makes these tests fail infinitely often remains unproved.


### Verification and remaining quantifier

The session lead opened the published Bley theorem and corollary, the published BKS cofactor theorem and computation, Bullach–Macías Castillo Lemma 2.3, and Bullach–Hofer Example 2.3(c). The global audit independently checked the same complex, the loss of one class-group generator at the auxiliary prime, the two divisor rows, saturation over Z_p, and extension of the residue jet to the projective ambient module. The lead also rederived all three cyclic identities in (4), including the wrap term, and the content ceiling. The first-jet identification and the independent N=1 finite–singular proof are given in the supplement. The two simultaneous residue constraints are not two powers of p in either moment, and no infinite supply of their failure is asserted.
