# One fixed Selmer layer for density one of the ordinary study primes at every fixed split auxiliary prime by a finite translate test on a power of the CM curve

Let $E/\mathbf Q$ have complex multiplication by the full ring $\mathcal O$ of an imaginary quadratic field $K$ of class number one, and let $\ell>3$ be a fixed good rational prime split in $K$. Write $K_n^v$ for the degree $\ell^n$ layer of the one-sided $\mathbf Z_\ell$-extension unramified outside $v\mid\ell$. There is an integer $n_*=n_*(E,\ell)$ such that, on a set of relative natural density one among the rational primes $p$ split in $K$, restriction gives
$$
 \operatorname{Sel}_{p^\infty}(E/K^v_{n_*})\ \simeq\
 \operatorname{Sel}_{p^\infty}(E/K^v_n)
 \qquad(n\ge n_*,\quad v\mid\ell).
$$
Any fixed finite collection of curves and auxiliary primes over the same $K$ may be tested simultaneously. This applies to the two fixed Gaussian rank-two curves in the project as well as to $y^2=x^3+225$ over the Eisenstein field. The bound is uniform in $p$. The argument with an explicit numerical depth for the special auxiliary prime 7 used the fact that every tame scalar was an actual CM endomorphism. Here the substitute is a finite list of translates on a fixed power of $E$. [The auxiliary prime seven](2026-12-13-one-fixed-layer-supports-the-entire-usual-selmer-group-in-two-one-sided-seven-adic-towers-for-density-one-of-the-ordinary-study-primes.md).

## The finite translate test

Fix $v$ and identify $\mathcal O_v$ with $\mathbf Z_\ell$. Let $M\subset K_v$ be the $\mathcal O$-module spanned by the finite set $\mu_{\ell-1}$ in this completion. It is a finite free $\mathcal O$-module, since $\mathcal O$ is principal. Choose a basis $b_1,\ldots,b_h$, all in $\mathcal O_v$, and define
$$
 \delta:E[v^\infty]\longrightarrow E^h,\qquad
                T\longmapsto([b_1]T,\ldots,[b_h]T).
$$
The image $\Gamma$ is Zariski dense in characteristic zero. Its closure is an algebraic subgroup, connected since the divisible group $\Gamma$ has trivial image in any finite group. A proper abelian subvariety of $E^h$ would be killed by a nonzero homomorphism to $E$, by complete reducibility up to isogeny. Its entries belong to $\mathcal O$, so vanishing on $\Gamma$ would give a nontrivial $\mathcal O$-linear relation between the $b_i$ in $K_v$. Also $\delta$ is injective because $1\in M$.

Use the fixed old modulus $\mathfrak g$ divisible by the CM conductor, coprime to $\ell$, and a fixed smoothing element $u$ prime to $6\ell\mathfrak g$, congruent to one modulo the old conductor and of norm greater than one. For each primitive $\mathfrak g$-division point $V$ use a choice giving the fixed old orbit in Lamplugh's Lemma 6.4. Put
$$
 R(Z)=\sum_{\epsilon\in\mu_K}\sum_{\sigma\in\operatorname{Gal}(K(E[\mathfrak g])/K)}
                  (\partial\log\gamma_u)([\epsilon]Z+V^\sigma).
$$
This rational function on $E/K$ has nonempty polar support in fixed prime-to-$\ell$ torsion. The split section of the CM ray quotient gives distinct old coordinates $[\epsilon^{-1}]V^\sigma$ as $(\epsilon,\sigma)$ varies. At a nonzero $u$-torsion translate of one such coordinate the simple pole survives. The finite Fourier table for the full tame trace is
$$
 B_b(\phi)=\sum_{j\in D_b}\phi^{-1}(j)
                  \sum_{a\in\mu_{\ell-1}/\mu_K}R([a j]T),\qquad
 D_b=(1+\ell\mathbf Z_\ell)/(1+\ell^b\mathbf Z_\ell).
$$
Here $T$ is primitive of order $v^b$, $b=n+1$, and $\phi$ has order $\ell^{b-1}$. The chosen representatives in the tame sum have the same trace for any choice because $R$ is $\mu_K$-invariant. This is the smoothed algebraic central value up to units at the good split study primes, by Theorem 6.5 of [J. Lamplugh, JLMS 91 (2015), 609–642](https://doi.org/10.1112/jlms/jdv004).

For each chosen $a$ write $a=\sum_i a_i b_i$ and let $A_a:E^h\to E$ have entries $a_i\in\mathcal O$. Thus $A_a\delta(T)=[a]T$. Distinct $A_a,A_{a'}$ are linearly independent over $K$, since proportionality would imply $a/a'\in K\cap\mu_{\ell-1}=\mu_K$. The simultaneous map to $E^2$ is surjective, so inverse images under these two maps of finite sets have no common divisor.

For fixed $c\ge1$, a primitive $S\in E[v^c]$, and a primitive $\ell^c$-th root $\xi$, form the rational function on $E^h$
$$
 H_{S,\xi}(Z)=\sum_a\sum_{t\bmod\ell^c}
           \xi^t R(A_aZ+[ta]S).
$$
It has a pole. For fixed $a$ the translates have pairwise disjoint poles by coprimality of the torsion orders, and the divisors for two different $a$ have no common component. Let $D$ be its zero divisor. The translates $D-\delta(W)$, $W\in E[v^\infty]$, have empty intersection. A common point would put an entire translate of the dense subgroup $\Gamma$ inside the proper closed set $D$. By quasi-compactness the intersection is empty already for $W\in E[v^N]$ with $N$ finite. Spreading out these finitely many translated divisors and then using properness of $E^h$ shows that their intersection stays empty in every residue characteristic outside a finite set. After increasing that set the rational function and its zero and pole divisors specialize correctly. For bounded $c$ all the data $S,\xi$ are finite, so one $N=N(C)$ and one exceptional set suffice for $c\le C$.

Suppose $c=v_\ell(p^{\ell-1}-1)\le C$. Frobenius at either marked prime of $K$ above $p$ acts by a scalar on $E[v^b]$, fixes $R$, and permutes the primitive Fourier values up to roots of unity by $\phi\mapsto\phi^p$. Its powers include every exponent congruent to one modulo $\ell^c$. If one primitive value vanishes modulo $p$, Fourier inversion on $D_b$ gives zero throughout the projection to the corresponding primitive character on its order-$\ell^c$ subgroup. For $b>2c$, that subgroup is $1+\ell^{b-c}t$, with addition on $t\bmod\ell^c$. Evaluating the projection at every $j\equiv1\bmod\ell^c$ gives
$$
                 H_{S,\xi}(\delta([j]T))=0,\qquad S=[\ell^{b-c}]T.
$$
The points $\delta([j]T)$ fill a translate of $\delta(E[v^{b-c}])$. Evaluations are regular since the $v$-primitive arguments cannot meet the old poles at good reduction. For $b-c\ge N(C)$ the empty intersection just proved gives a contradiction. This proves simultaneous nonvanishing above a depth depending only on $C$, for every permitted $p$ with $c\le C$.

## Extraction of a single layer

The fixed characteristic-zero set of nontrivial zeros of these tables is finite. For example use the preceding bound at one permissible $p$ with $c=1$, of which there are infinitely many. At each fixed depth all nonzero entries are nonzero algebraic numbers, so each fails to be a unit only at finitely many rational primes. On $c\le C$, after finitely many further exclusions, every characteristic-zero nonzero table entry at every depth is a unit. The union of the zero depths for both $v$ and the conjugate CM choice defines $n_*$.

For completeness the nonanomaly requirement in Lamplugh §7 costs density zero on each $c\le C$. The residue degrees in all finite auxiliary layers are powers of $\ell$. The order of the ordinary unit root modulo $p$ could be an $\ell$-power only if $p\mid a_p(E)^{\ell^C}-1$. For $\sqrt X<p\le X$, every nonzero integer $t^{\ell^C}-1$ with $|t|\le2\sqrt X$ has $O_C(1)$ such prime divisors. The case $t=1$ occurs at $O_E(\sqrt X)$ split primes since $4p=t^2+|\operatorname{disc} K|b^2$ for an integer $b$. Together with the Hasse bound this discards $O_{E,C}(\sqrt X)$ primes up to $X$.

At each finite auxiliary layer choose the second smoother congruent to one modulo the full old and auxiliary modulus, with $N(u')-u'$ a unit at the specified study place, by imposing separately the two split study residue coordinates. Lamplugh's Theorems 6.5 and 7.7 then convert a unit table into vanishing of the corresponding local-unit quotient in the $\phi\theta_{\mathfrak p}$ component. Theorem 7.1 and the absence of finite submodules as used in Theorem 7.8 give zero for the whole corresponding ramified class module. The Hom description in Theorem 7.11 eliminates the original usual $\mathfrak p^\infty$-Selmer component at these characters. Apply this at both study places as in the proof at auxiliary seven. Old components descend through prime-to-$p$ degrees. Finally $K$ and $\mathbf Q(\mu_{\ell^\infty})$ are disjoint since $\ell$ splits in $K$. Thus $c>C$ has relative density $\ell^{-C}$ among split $p$. The same fixed $n_*$ works on a set of lower density at least $1-\ell^{-C}$ for every $C$, giving the assertion.
