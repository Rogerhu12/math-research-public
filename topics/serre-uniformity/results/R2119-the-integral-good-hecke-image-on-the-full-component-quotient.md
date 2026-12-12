# The integral good Hecke image on the supersingular component quotient

Let $p>73$, $g_0=g(X_0(p))$, $n=p-1$ and $B^0,C_p$ be as in [the tame target specialization](R2119-the-full-supersingular-relation-for-tame-isogeny-targets.md). Let $R_p$ be the unital image of $\mathbf Z[T_q:q\ne p\text{ prime}]$ on $C_p$.

**Theorem (proved).** As an additive group
$$
              R_p\simeq(\mathbf Z/n)^{g_0-1}
                         \oplus\mathbf Z/\gcd(12,n).
$$
In particular its action on $C_p/2C_p=B^0/2B^0$ has dimension $g_0$, retaining the entire mod-two prime-level cuspidal Hecke algebra with possible nilpotents.

## 1. The good operators suffice even at two

Let $\mathbb T^0$ be the full cuspidal weight-two Hecke algebra of $\Gamma_0(p)$ including $U_p$. For every prime $s\ne p$ the good operators generate $\mathbb T^0\otimes\mathbf Z_s$ over $\mathbf Z_s$.

Indeed the algebra is spanned over $\mathbf Z$ by the $T_m$ for all $m\ge1$ by the Hecke relations. Its dual over $\mathbf Z_s$ identifies with the lattice of cusp forms with integral Fourier coefficients by pairing $T$ with $a_1(Tf)$. Over characteristic zero the pairing is perfect by the normalized eigenbasis and $a_1(T_m f)=a_m(f)$, and the lattice assertion follows by these same coefficient identities. Thus if the good span were proper, reduction of a primitive dual functional would give a nonzero cuspidal expansion modulo $s$ supported on multiples of $p$.

We explain the support argument at the small characteristics as well. Such a form is a section of $\omega^2$ on the compactified $\Gamma_0(p)$ elliptic stack in characteristic $s$, vanishing at the cusps. Here $\omega$ is the bundle of invariant differentials of elliptic curves. For integrality of a generic-fibre form with integral expansion at infinity one may use the smooth good-level stack over $\mathbf Z_s$ with geometrically connected special fibre. A minimal positive power of $s$ clearing poles would have zero reduction at the expansion and hence everywhere by the expansion principle, a contradiction. Vanishing along the cusps extends by flatness of the cusp divisor. These arguments may be tested on an auxiliary rigidifying prime-to-$s$ level. We use the good-level compactification and expansion principle of Deligne–Rapoport, *Les schémas de modules de courbes elliptiques* (1973), and Katz, *$p$-adic properties of modular schemes and modular forms* (1973).

Over the geometric residue field pull back the form to the full $p$-basis curve by selecting the second line and then applying $w_p$, i.e. quotienting by that line and marking the dual. Identify the differential bundles via the separable $p$-isogeny. The pullback is invariant under the stabilizer of the second line. In the basis $(\zeta_p^j,Q^{1/p})$ at a Tate cusp, the target is the Tate curve of parameter $Q^{1/p}$ with multiplicative marked line. Adding the first basis vector to the second changes the target parameter by $\zeta_p^j$ and leaves the pullback of the invariant Tate differential unchanged. The support condition thus makes the section invariant under this transvection. This holds on every component by taking all pairing exponents $j\ne0$ and using connectedness at fixed pairing. The stabilizer and the transvection generate $\mathrm{GL}_2(\mathbf F_p)$, so the section descends over the interior to a level-one form. This is faithfully flat descent on the elliptic **stack** along the torsor of bases, and uses no averaging even in characteristic two. At the cusp the descended form vanishes, since its expansion after pullback does. But a weight-two level-one cusp form would give a holomorphic form of weight $-10$ on division by the discriminant, impossible by positivity of the Hodge bundle (the discriminant has one simple cusp zero). The original form is zero by surjectivity of the quotient map, giving the contradiction.

## 2. Accounting for the single mass relation

Use M. Emerton, *Supersingular elliptic curves, theta series and weight two modular forms* (2002), [Theorems 0.5 and 0.6(ii)](https://www.math.uchicago.edu/~emerton/pdffiles/two.pdf). The prime-level module $B^0$ is his $X^0$, of rank $g_0$. Its acting full algebra $\mathbb T^0$ has the same rank, with
$$
                 \mathbb T^0=\operatorname{End}_{\mathbb T^0}(B^0).
$$
Thus the image in $\operatorname{End}_{\mathbf Z}(B^0)$ is saturated. Dividing one of its elements by a nonzero integer whenever the result is integral still gives a commuting endomorphism. This saturation also holds after $s$-adic completion and decomposition by its local idempotents. In particular the action on $B^0/s^v B^0$ has image $\mathbb T^0/s^v\mathbb T^0$.

Take $s^v\Vert n$ and $d=\min(v,v_s(12))$. The relation vector $u$ has exact order $s^{v-d}$ in $B^0/s^v B^0$. In fact the entries are $12/w_z$ and degree is corrected by subtracting $n$ at one vertex. The weights are units at $s$ except possibly when $s=2$, $p\equiv3\bmod4$, in which case $v=1$ and even the exceptional entry is even. This proves the claim. If $d=v$ there is no loss at this prime.

Otherwise the relation is confined to the Eisenstein local factor. Indeed every good $T_q$ acts by $1+q$ on it by duality and $U_p$ acts by one, being the permutation by Frobenius on this supersingular module. The local factor is unique by generation. At this Eisenstein factor $B^0$ is free of rank one over the completed cuspidal algebra by Emerton's Theorem 0.5, including the Eisenstein case specified immediately after that theorem. Consequently the quotient module there is the regular module of the algebra modulo the ideal corresponding to the cyclic submodule generated by $u$. Its acting image is that same quotient algebra. On the other factors the image retains full rank modulo $s^v$ by saturation. The loss in additive elementary divisors is therefore exactly replacement of one copy of $\mathbf Z/s^v$ by $\mathbf Z/s^d$, by the elementary divisors of a single vector in a free module. By §1 the good image is the full one at all these primes. The Chinese remainder theorem proves the formula. At two $u$ vanishes modulo two and the assertion about the action there follows directly by saturation.
