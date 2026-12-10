# Positive-density principal pole certificates in every prescribed progression $1\bmod N$

**Status.** Proved. Let $\mathcal K$ be any finite nonempty set of imaginary quadratic fields, and $N$ any positive integer. There is a set of rational primes $q$ of positive natural density satisfying all three conditions below.

1. $q\equiv1\bmod N$, and $q$ splits into principal prime ideals in every $K\in\mathcal K$.
2. For every $K\in\mathcal K$, every $p>37$ inert in $K$ with $p\mid q-1$, and a generator $(\alpha)=\mathfrak q$ for either prime of $K$ above $q$, one has
$$
                         \alpha^{12}\ne1\bmod p\mathcal O_K.         \tag{1}
$$
3. A true pole at this one $q$ prevents any non-CM rational elliptic curve from having any actual nonsplit-normalizer prime $p>37$ with Cartan field in $\mathcal K$. Other poles and all valuations are unrestricted.

There is no requirement that $N$ be a prime power, that it be coprime to the discriminants, or that any prime dividing it be large compared with the class groups. In particular this holds when arbitrarily many candidate coefficient primes and their levels are prescribed in advance. The previous [positive-density pole theorem, §2](R2109-positive-density-pole-certificates-for-finitely-many-original-Cartan-fields.md) proves a finite Frobenius compatibility criterion and the infinite-sieve tail. Its unconditional progression statement treats one $P_0^a$ with $P_0\nmid D_*$ and $P_0+1>12\sum_{K}\exp\mathrm{Cl}(K)$. Here we provide simultaneous compatible local elements for *every* $N$, all of whose ordinary ideal classes are principal.

## The common inertia element at a test prime

Write $H_K$ for the Hilbert class field of $K$, $K(p)$ for its ordinary ray class field of modulus $p\mathcal O_K$, and
$$
           L=\mathbf Q(\mu_N)\prod_{K\in\mathcal K} H_K .
$$
This is a finite Galois extension of $\mathbf Q$. Let $T$ be the finite set of rational primes ramified in $L$. Enlarge $L$ to $L_0$ by adjoining $K(p)$ whenever $p\in T$, $p>37$, and $p$ is inert in that $K$. This adds no ramification away from $T$. We need an element of $\operatorname{Gal}(L_0/\mathbf Q)$ trivial on $L$ and passing (1) at every one of these tests.

Fix such a rational $p$, choose a place over it and identify its absolute decomposition group with $G_{\mathbf Q_p}$. In one algebraic closure put $U=\mathbf Q_{p^2}$, the unramified quadratic extension. For every listed field in which $p$ is inert, the completion is this **same** $U$. Take a generator $u$ of the norm-one subgroup of Teichmüller units of $U$, of exact order $p+1$ with $N_{U/\mathbf Q_p}(u)=1$. Local reciprocity gives an element $\mathrm{Art}_U(u)$ of the abelianized inertia of $G_U$. Choose a lift $\tau_p$ in the inertia group $I_U=I_{\mathbf Q_p}$; the image of inertia in $G_U^{\rm ab}$ contains this unit image. Its restriction to *every abelian extension of* $\mathbf Q_p$ is trivial, by compatibility of local reciprocity with the norm. This includes the cyclotomic completion and all quadratic completions in the list, whether split, inert or ramified.

For each $K$ the lift is consequently in the local inertia over $K$ (at a split place take the selected component). It fixes $H_K$ and all listed $K(r)$ with $r\ne p$, since those extensions are unramified over $K$ there. Therefore its global image fixes $L$. At every $K(p)$ in the tests for this $p$, local-global Artin compatibility gives its element in
$$
   \operatorname{Gal}(K(p)/H_K)
      \simeq (\mathcal O_K/p\mathcal O_K)^\times/
                    \operatorname{im}(\mathcal O_K^\times)
$$
as the residue of the same $u$, up to the common reciprocity inversion and the choice of an identification of $K_p$ with $U$. Conjugating the latter identification can only replace $u$ by $u^p=u^{-1}$. In the principal ordinary fibre, a Frobenius class with this residue is represented by a principal prime whose generator reduces to $u$ or its inverse times a global unit. All global units in imaginary quadratic fields have twelfth power one. Thus the twelfth power of the generator is $u^{12}$ or $u^{-12}$, different from one because $p+1>12$. This uses the ordinary ray kernel modulo global units, not the projective torus modulo all rational residue units. In the latter quotient the class of $u$ has order $(p+1)/2$; even its twelfth power is nonscalar, since $u^{24}\ne1$ as $p+1>24$. The ray criterion (1) only needs its twelfth power to differ from one. At the opposite prime over $q$ the result is conjugate and the same inequality holds.

Now multiply these elements $\tau_p$ in $\operatorname{Gal}(L_0/\mathbf Q)$ over $p\in T$, $p>37$, for which some field needs a test. Each factor acts trivially on the ray extensions belonging to the other primes, as well as on $L$, so the product $g$ has all the prescribed restrictions. If no test is needed use the identity. The conjugacy class of $g$ has the same properties. In particular, when some $p\mid N$ is ramified in one listed field but inert in another, its lift fixes the former as a quadratic completion and has the required nontrivial residue in the latter. There is no sum of class-group exponents in this construction.

## Passage from the finite element to the full positive density

Here are the inputs from the infinite-sieve argument of [R2109, §2, finite Frobenius conditions and the large-prime tail](R2109-positive-density-pole-certificates-for-finitely-many-original-Cartan-fields.md). For a fixed finite list of imaginary quadratic fields the upper density of primes failing a ray test at any $p>Y$ is $O_{\mathcal K}(1/Y)$. This estimate includes the tests on every ordinary ideal class and remains an upper bound on the present principal subfamily. The existence of the natural density follows by the same tail tending to zero and finite Chebotarev conditions. For specificity impose the just-constructed conjugacy class in $L_0$. For the primes $37<p\le Y$ outside $T$ also impose $q\not\equiv1\bmod p$. This avoids every additional test through $Y$. The squarefree cyclotomic extension for these primes intersects $L_0$ trivially: an intersection is unramified at all finite rational primes since the ramification sets are disjoint, and $\mathbf Q$ has no nontrivial such extension. The finite conditions consequently have density
$$
  \frac{|\operatorname{cl}(g)|}{[L_0:\mathbf Q]}\!
      \prod_{\substack{37<p\le Y\\ p\notin T}}
                        \left(1-\frac1{p-1}\right)
     \ \gg_{L_0}\frac1{\log(2Y)} .
$$
This is the Mertens product estimate. For a sufficiently large fixed $Y$ the finite density exceeds the whole $O_{\mathcal K}(1/Y)$ tail. This proves positivity. A prime whose Frobenius is trivial on $L$ has all the asserted principal splittings and the prescribed residue modulo $N$ (omitting finitely many ramified primes). Finally the original split-pole Tate criterion and the twelfth-power signature give $\alpha^{12}=1\bmod p$ at any actual such pole and Cartan field, by [R2109, §1](R2109-positive-density-pole-certificates-for-finitely-many-original-Cartan-fields.md). This proves the global exclusion.

## A single pole with trivial full local projective torsion at the prescribed integer

Fix any signed squarefree nonsquare $d$ and $N\ge1$. Apply the result to the finite table of imaginary quadratic fields unramified outside the primes dividing $2d$. These include every possible Cartan field of a curve whose two-division sign field is $\mathbf Q(\sqrt d)$ in this family, by [the odd-inertia sign comparison, §1](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md) and [its application to this exact family in R2109, §2](R2109-positive-density-pole-certificates-for-finitely-many-original-Cartan-fields.md). In detail at a potentially multiplicative odd place the Cartan sign is unramified. At a potentially good odd place, ramification of that sign gives an exterior determinant-one inertia element. Its square is $-I$ on $E[p]$, hence the corresponding finite geometric automorphism squares to $[-1]$. Its action on $E[2]$ is a transposition, since a lift congruent to the identity modulo two squares to the identity modulo four whereas $[-1]$ does not. Thus ramification of the Cartan sign at any odd prime other than the coefficient prime implies ramification of the two-division sign there; the coefficient prime itself is unramified in the Cartan field. This covers wild residue characteristic three.

Use the preceding theorem with modulus $\operatorname{lcm}(N,4|d|)$ so that $q$ also splits in $\mathbf Q(\sqrt d)$. Discard $q\mid6dN$. Choose $s\in\mathbf Z$ satisfying $d s^2\equiv1\bmod q$, and set
$$
                    J=1728+d(s/q^N)^2.                               \tag{2}
$$
Every such $s$ gives a nonintegral invariant with the one true pole $q$, of exact order $2N$, and with the claimed two-division sign. A curve with this invariant is non-CM since CM invariants are algebraic integers. By the certificate and the remaining-image classification every such curve has surjective mod-$p$ representation at **every** prime $p>37$.

Nevertheless the Tate parameter at this very $q$ lies in $\mathbf Q_q^{\times N}$. Indeed the convergent inverse of the $j$-series gives $q_E=J^{-1}(1+O_q(J^{-1}))$. Its valuation is $2N$ and its leading residue after division by $q^{2N}$ is $(d s^2)^{-1}=1\bmod q$. Since $q\nmid N$, this unit is an $N$-th power by Hensel. As $\mu_N\subset\mathbf Q_q$, all $N$-torsion of the split Tate curve is rational locally; for any curve with this invariant the local projective $N$-torsion action is trivial, since the remaining quadratic twist acts by scalars. The local conclusion includes the whole chosen composite $N$ and every one of its prime-power factors. For $N=1$ it is vacuous.

One can prescribe finitely many integral local parameters $t_r\in\mathbf Z_r$ away from $q$ and arbitrary finite precisions, even before the choice of $q$, by discarding those finitely many $q$. The conditions $s/q^N\equiv t_r$ at the indicated precisions are ordinary congruences compatible by the Chinese remainder theorem with $d s^2=1\bmod q$. Infinitely many distinct $J$ remain for each such $q$. The earlier sign-family certificate is an input here. Section 10 of [R2109](R2109-positive-density-pole-certificates-for-finitely-many-original-Cartan-fields.md) treats real Tate units on the negative-square Eisenstein family, including a constructed pole where the fixed unit $432$ fails the $p$-power test, and allows finite local CM comparisons. The extension above is the simultaneous principal Frobenius compatibility for arbitrary $N$ and arbitrary finite $\mathcal K$. On (2) the one certified pole can pass the full composite Tate-unit condition; exclusion comes from its principal ideal generators in the listed fields. These families with surjective images leave the absolute bound for general non-CM curves open.