# Inert prime divisors of a fixed elliptic division sequence and the full $E_{24}$ unit residue

Let $K=\mathbb Q(\sqrt{-3})$, $\mathcal O=\mathbb Z[\omega]$ and $E'=E_{-648}:y^2=x^3-648$, rationally three-isogenous to $E_{24}$. Fix the rational point
$$
 R=[6](22,100)\in E'(\mathbb Q).
$$
The $x$-coordinate of $[2](22,100)$ is $21769/2500$, so Nagell–Lutz gives infinite order. The same coordinate places the double in the formal group at $2$. At $3$ the point $(22,100)$ reduces to the smooth point $(1,1)$ on the cuspidal cubic, whose nonsingular group over $\mathbb F_3$ has order three. Thus $R$ is in the formal group at both bad primes.

We establish the following statements for any fixed $k\ge2$.

* For a subset of relative natural density at least $1/2$ in **every fixed reduced progression of inert primes** $p$, an inert rational prime $\ell$ satisfies $\operatorname{ord}_\ell R=p^k$. For a relative-density-one subset one has $\operatorname{ord}_\ell R=p^j$ for some $j\ge k$; one may impose $j\le k+H(p)$ for any prescribed function $H(p)\to\infty$.
* For **every sufficiently large inert** $p$ there are an inert $\ell$ and $e\ge0$ such that $\operatorname{ord}_\ell R=2^e p^k$.
* At such an $\ell$ all $p^k$-division points are defined over $\mathbb F_{\ell^2}$. For $k\ge3$ the original global three-digit unit can be read there, at a rational reduction of a multiple of $R$, by one explicit scalar modulo $p^3$ including its entire tame character. Nonvanishing of this scalar implies $\Sha(E_{24}/\mathbb Q)[p^\infty]=0$ for sufficiently large $p$. The supply of inert primes $\ell$ proved here does not establish that the scalar is nonzero.

## Division polynomials and the inert divisor

Write $S=(A/B^2,C/B^3)$ in lowest terms with $B>0$, where $S$ is $R$ or a positive doubling of $R$. Then $6\mid B$, and $A\equiv1\bmod3$ by $C^2=A^3-648 B^6$. For odd $n$ put $W_n(S)=B^{n^2-1}\psi_n(S)$ with the usual division polynomial of leading coefficient $n$. It is integral; its leading term gives
$$
 W_n(S)\equiv n A^{(n^2-1)/2}\equiv n\bmod3.                      \tag{1}
$$
In fact at any prime dividing $B$, if that prime does not divide $n$, the leading term gives a unit. At a good prime not dividing $B$, the denominator of $x([n]S)$ in lowest terms has square root of valuation $v_\ell(W_n)$. This follows from the multiplication formula $\phi_n/\psi_n^2$: as homogeneous coordinates of the multiplication map on the smooth quotient $E'/\{\pm1\}$ the numerator and denominator have no common zero in good reduction. In particular $v_\ell(W_n)>0$ exactly when $[n]S$ reduces to $O$. At a good prime dividing $B$, the same identity is $v_\ell(W_n)=v_\ell(B([n]S))-v_\ell(B)$. Indeed the numerator of the homogeneous formula has unit leading coefficient at $O$. Here $B(P)$ always denotes the positive square-root denominator of $x(P)$.

Take $p>3$ inert. The ratio $W_{p^k}/W_{p^{k-1}}$ is an integer, for example by the composition formula for division polynomials or the preceding local valuation calculation. Away from $p,2,3$, every prime divisor $\ell$ of this ratio satisfies $\operatorname{ord}_\ell S=p^k$. If the order already divides $p^{k-1}$, then $[p^{k-1}]S$ lies in the formal group and multiplication by the unit $p$ preserves its parameter valuation. The two bad primes do not divide the ratio by the leading-term test. The elliptic curve has $\#E'(\mathbb F_p)=p+1$ (cubing is a bijection at inert $p$). Thus $p$ does not divide the ratio if $S$ has nonzero reduction at $p$. If $S$ lies in the formal group at $p$, then $p$ divides the ratio exactly once: multiplication by $p$ increases the parameter valuation by one, since the formal logarithm is an isometry on $p\mathbb Z_p$ for $p>3$.

Consequently, with $\epsilon_p(S)=1$ in this last case and zero otherwise, all prime factors of
$$
 M_{p,k}(S)=p^{-\epsilon_p(S)}
      \left| W_{p^k}(S)/W_{p^{k-1}}(S)\right|
$$
have exact order $p^k$ for $S$ in their reduction. When its residue modulo $3$ is $-1$, at least one inert prime occurs to odd multiplicity. From (1) and $p\equiv-1\bmod3$, this is the case precisely when the sign of the signed ratio is $(-1)^{\epsilon_p(S)}$.

For the sign take the positive real primitive period $\Omega_{\mathbb R}$ and write $R=P(u\Omega_{\mathbb R})$ with $0<u<1$. The real curve is connected and $u$ is irrational. For odd $n$,
$$
 \operatorname{sgn}W_n(R)=(-1)^{\lfloor nu\rfloor}.
$$
Indeed $\psi_n=\sigma(nz)/\sigma(z)^{n^2}$ for odd $n$, with $\sigma$ the real Weierstrass sigma function. It is positive between $0$ and $\Omega_{\mathbb R}$ and alternates its sign on successive translates by real quasiperiodicity. This also shows that when one uses $2^i R$, replacing its real angle by $2^iu$ changes the two signs for odd indices by the same factor. See also [Silverman–Stephens](https://arxiv.org/abs/math/0402415).

Take first $S=R$ and omit the finitely many prime divisors of its denominator. The vectors $(p^j u/2\bmod1)_{k-1\le j\le k+m-1}$ are equidistributed on their full real torus in every fixed reduced progression of inert primes. By the Weyl criterion every nontrivial integer combination is a polynomial having a nonconstant irrational coefficient. Detect the fixed progression by a finite Fourier sum in $p$; its rational linear frequency cannot remove that coefficient. Apply [Rhin's polynomial equidistribution theorem on the primes](https://doi.org/10.4064/aa-23-3-217-248) and normalize by the prime number theorem in progressions. The first binary digits give the signs. For one adjacent pair the desired equal signs have relative density $1/2$. For $m$ successive pairs the density of no equality is $2^{-m}$, since all $m+1$ bits must alternate. Letting $m$ increase proves the density-one assertion with the indicated cap on $j$.

For an individual fixed $p$ use $S_i=[2^i]R$. If the order of $R\bmod p$ has an odd factor, all $\epsilon_p(S_i)$ are zero. Failure at all $i$ requires the bits of $p^k u/2$ and $p^{k-1}u/2$ to be opposite at every position; their fractional parts then sum to $1$, contradicting the irrationality of $u$. If the order is $2^r$, all $\epsilon_p(S_i)$ are one for $i\ge r$. Failure throughout this tail requires the two binary tails to agree, giving $2^r(p^k-p^{k-1})u/2\in\mathbb Z$, again impossible. The expansions are never dyadic. We obtain an inert $\ell$ where $S_i$ has order $p^k$. Therefore $R$ has order $2^e p^k$ with $0\le e\le i$. In every case the auxiliary $\ell$ is good, differs from $p$, and satisfies $p^k\mid\ell+1$ since $\#E'(\mathbb F_\ell)=\ell+1$. Arithmetic Frobenius satisfies $\operatorname{Fr}_\ell^2=[-\ell]$ by its trace-zero characteristic polynomial, so $E'[p^k]$ is rational over the residue field of the inert $K$-prime, $\mathbb F_{\ell^2}$. Its multiplicative group contains $\mu_{p^k}$.

## The full native reduction, with the external Teichmüller coefficients

Use the [original rational distribution $U$](2026-12-07-one-rational-elliptic-unit-for-both-e24-tame-angles.md) on $E'$ and $L=K(E'[p])$. Let $q=p^2$, $\Delta=\operatorname{Gal}(L/K)=\mathbb F_q^\times$. The native angle is the Teichmüller character $t:\Delta\to\mathcal O_{K,p}^\times$. For a generator $P$ of the $\mathcal O/p$-line $E'[p]$ write $V=U(P)$ and $e_t=(q-1)^{-1}\sum_{a\in\Delta}t(a)^{-1}[a]$. This notation uses additive tensor notation for the multiplicative group. The kernel norm of $u_0={}_{(5)}z_{72p}$ down to $L$ is normalized by the prime-to-$p$ degree as in [the full comparison, (1)–(3)](2026-12-07-the-complete-rational-e24-coupling-on-all-inert-primes.md).

Here the full global $e_t$ of that norm and $e_t V$ differ by a scalar unit. To see why the local formula suffices for this assertion, choose the generator at the unique $p$-place of $L$ as in the full comparison. The first coordinate there is $p/\pi$ times the logarithm in the complete $e_t$-angle. Cancel $p/\pi$ on both sides. The remaining factor is the algebraic unit at $p$
$$
 -\frac{25+t(5)}{2592}\,t(\bar a_0)^{-1}
$$
up to the Teichmüller factor of the primitive generator, where $\bar a_0$ denotes reduction of the actual local sixth-root scaling $a_0=\sqrt{-3}\,24^{1/6}$. Here the bar denotes residue, not complex conjugation. This equality is at the division point, where this Teichmüller factor is exact. Changing to any other generator acts by a Teichmüller unit on $e_t V$.

The resulting linear relation involves logarithms of algebraic numbers, with algebraic coefficients. The inputs have absolute value $1$ at the chosen $p$-place: the global elliptic units do, and $U(P)$ is a local unit since $P$ reduces to $O$ and $U(O)=1$ on the good integral model outside a fixed finite set. In the finitely generated multiplicative subgroup generated by these inputs and their conjugates, kill roots of unity and take a free integer basis. At the chosen place its logarithms are $\mathbb Q$-linearly independent, since a local unit of a finite $p$-adic field has logarithm zero exactly when it is a root of unity. Raising all basis elements to one common power puts them inside the usual exponential convergence disk. The [$p$-adic Baker–Brumer theorem](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-units-of-algebraic-number-fields/8390DA0413F8229C2961A35604480784) gives their independence over the embedded $\overline{\mathbb Q}$. Hence the complete $e_t$ identity of global multiplicative tensors follows. Equivalently, if working first with global units allowed denominators at $p$, their valuation at the unique $p$-place is a trivial $\Delta$-quotient which $e_t$ kills. There is no $p$-torsion in the $e_t$ part: $\mu_p$ has character $a^{p+1}$ and $[L:K]=q-1$ excludes $\mu_{p^2}$. This identifies the integral $p$-local lattices on this element, because the displayed scalar and its inverse are integral at $p$. In particular the original global three-digit condition from [R1250](../results/R1250-three-global-tame-digits-and-the-coupled-fifth-local-digit.md) implies $e_tV\in p^3(L^\times\otimes\mathcal O_{K,p})$ when the whole usual $p$-primary group is infinite. The same implication holds when the Selmer dimension is at least four, by the same class-rank inequality.

At an $\ell$ supplied above, let $S$ be a rational multiple of $R$ with $\operatorname{ord}_\ell S=p^j$, $j\ge k\ge3$. For example $S=[2^e]R$ in the every-$p$ result. Set $P_\ell=[p^{j-1}]\bar S$ in $E'(\mathbb F_\ell)$; it is a nonzero $p$-point. By good reduction and the full $\Delta$-action choose a place and generator identifying $P$ with $P_\ell$. Exclude the fixed finitely many primes of bad vertical coefficients and of bad reduction of the divisor of $U$; for sufficiently large $p$ none can occur since $p^k\mid \ell+1$. All the following values are then units: reduction of a horizontal pole or zero would equate a primitive $72$ mark with a $p$-mark. Choose a surjective homomorphism $d:\mathbb F_{\ell^2}^\times\to\mathbb Z/p^3$ and form the **single scalar**
$$
 \mathcal T_{p,\ell}(R)=
 \frac{1}{(q-1)\delta}\sum_{a\in\mathbb F_q^\times}t(a)^{-1}
         d\big(U([a]P_\ell)\big)\quad\in\mathbb Z/p^3,\qquad
 \delta=\sqrt{-3}.                                                  \tag{2}
$$
There is no choice of integral lift of $a$ in this evaluation; the point has order $p$. The unramified coefficient ring is $\mathcal O_{K,p}/p^3$. Its nontrivial automorphism sends $t(a)$ to $t(a^p)$. On the actual points Frobenius sends $[a]P_\ell$ to $[a^p]P_\ell$ since $P_\ell$ and $U$ are rational over $\mathbb F_\ell$. As $\ell\equiv-1\bmod p^3$, applying the coefficient automorphism to the sum before division by $\delta$ negates it. Dividing by $\delta$ therefore gives a scalar in the fixed $\mathbb Z/p^3$. In particular the labels $a\in\mathbb F_p^\times$ contribute zero individually. Changing $d$ multiplies (2) by a unit. For reduction of the global three-digit condition one can choose any normalized uniformizer at $\ell$ to extend reduction of units to a homomorphism on the full local multiplicative group; on the elements appearing in (2) only unit reduction occurs. Consequently $\mathcal T_{p,\ell}(R)\ne0$ implies Selmer dimension at most three and hence $\Sha(E_{24}/\mathbb Q)[p^\infty]=0$ by rank two and the usual Cassels parity argument in the original comparison. Proving this nonvanishing along infinitely many $p$ still requires information on the weighted multiplicative residues in (2).

One may remove the finite discrete logarithm from the test. Choose one representative from each pair $\{a,a^p\}$ with $a\notin\mathbb F_p$ and choose integral lifts $b_a\in\mathcal O$ of those representatives. The reductions of
$$
 c(a)=\frac{t(a)^{-1}-t(a^p)^{-1}}{(q-1)\delta}\in\mathbb Z_p
$$
modulo $p^3$ have ordinary integer lifts $C(a)$. The global number
$$
 Z_{p,j,S}=\prod_{\{a,a^p\}}
 \left(
   \frac{U([b_a p^{j-1}]S)}{\overline{U([b_a p^{j-1}]S)}}
 \right)^{C(a)}
 \quad\in K^\times,\qquad N_{K/\mathbb Q}Z_{p,j,S}=1                \tag{3}
$$
uses the actual rational source, not a variable division-field elliptic unit. None of its arguments is a pole or zero in characteristic zero since $S$ is nontorsion. At the designated inert primes its factors reduce to units. Because conjugate values have opposite discrete logarithms, $d(\overline{Z}_{p,j,S})=2\mathcal T_{p,\ell}(R)$, where the bar on $Z$ here means reduction at $\ell$. The reduction belongs to the cyclic group of order $\ell+1$, and the restriction of $d$ to this group is surjective since $p\nmid\ell-1$. Thus the explicit test is
$$
 Z_{p,j,S}^{\,(\ell+1)/p^3}\not\equiv1\bmod\ell.                  \tag{4}
$$
The test is independent of the integral lifts in (3). For fixed $p,j,S$ the same norm-one number works at every primitive inert divisor supplied by that division quotient. Its indices and exponents still depend on $p$.
