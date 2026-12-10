# A Fricke trace at 108 for both signs of the original prime discriminant

**Theorem (proved).** Put $B:Y^2=X^3+4$. For every prime $p>37$ with $p\equiv2\bmod3$, write $d=p^*=(-1)^{(p-1)/2}p$. Then
$$
 \operatorname{ord}_{s=1}L(B^{(d)},s)=1.
$$
In particular, on the actual non-CM normalizer branch with rotation field $M=\mathbf Q(\sqrt{-3})$, the class $[zb]=[2]$ of the [rational regulator theorem](R2119-a-regulator-lower-bound-at-every-rational-low-angle-of-the-actual-eisenstein-rotation.md) satisfies
$$
 X=\log^+|J|_\infty\ll_\epsilon p^{15/8+\epsilon}\log(2p(1+h(J))).
$$
It is impossible for all sufficiently large $p$ at integral $J$. Here $z=J$, or also either $U,V$ when the binary sign field is $M$. This removes the additive dyadic case left by [the fixed-source theorem, §§1 and 4](R2119-fixed-heegner-curves-and-two-fixed-selmer-structures-for-every-original-eisenstein-cube-class.md). Its §1 gives both applications immediately from the analytic assertion. No converse theorem at the bad prime 2 is used.

## 1. A centered modular map

Let $A$ be the optimal curve in the isogeny class of $B$ at level $N=108$, and $\phi:X_0(N)\longrightarrow A$ the optimal parametrization taking infinity to zero. The eigenvalues of $W_4,W_{27},W_N$ are respectively $-1,+1,-1$. For the exact small-level input see the [level 108 newform, Atkin–Lehner table](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/108/2/a/a/) and the [curve, local data](https://www.lmfdb.org/EllipticCurve/Q/108/a/2). The sign of the functional equation is $+1$. The Manin constant is one up to the sign of the differential by [J. Cremona, *The elliptic curve database for conductors to 130000* (2006), §3.8, Theorem 1(a)](https://johncremona.github.io/papers/ecdb_ants.pdf#page=18).

For clarity the argument will not need an identification of which vertex is optimal. Up to rational isomorphism $A$ is $B$ or $B':Y^2=X^3-108$. Indeed the quotient by $(0,2)$ on $B$ is $B'$. For either curve there is no rational cyclic isogeny of prime degree $\ell>3$. Choose a prime $q\equiv2\bmod3$ of good reduction with $-q$ nonsquare modulo $\ell$ by Dirichlet. Its characteristic polynomial is $T^2+q$ by the bijectivity of cubing, so there is no stable line. Neither cubic has a rational root and the three-division polynomial for $Y^2=X^3+c$ is $3X(X^3+4c)$. Each curve thus has exactly one rational subgroup of order three and they are connected by dual isogenies. This exhausts the class by factoring any isogeny into cyclic prime steps after removing full multiplication kernels. At 5 and 11 the group orders are 6 and 12. The prime-to-residue-characteristic injection of rational torsion, together with the same division polynomials, gives $A(\mathbf Q)_{\rm tors}$ of order 3 for $B$ and 1 for $B'$. Both have no two-torsion over any quadratic field.

We have $\phi W_N=\phi(0)-\phi$ by the differential and $\phi W_{27}=\phi$, since in the latter case the possible constant is rational two-torsion. Choose the unique rational torsion half $T$ of $\phi(0)$, which is torsion by Manin–Drinfeld. Set $F=\phi-T$. Then
$$
 F W_N=-F,\qquad F W_{27}=F.
$$

**The real fixed point.** We show $F(i/\sqrt{108})\ne0$ exactly. Along the imaginary axis use the real logarithm from infinity. The integral to 0 is, up to sign, $L(B,1)$ by the Mellin formula. Its two halves at $i/\sqrt{108}$ agree by Fricke. Let $\Omega$ be the positive real period of the minimal differential of $A$. We have
$$
 0<L(B,1)<1.4.
$$
In fact with $r=e^{-2\pi/\sqrt{108}}$ in $(1/2,0.56)$, the split Mellin integral is $2\sum_{n\ge1} a_n r^n/n$. All $a_n$ for $2\le n\le6$ vanish by the two additive primes and $a_5=0$. The tail after $2r$ is at most $4r^7/(1-r)$ by $|a_n|\le\tau(n)\sqrt n\le 2n$.

The displayed models are minimal by their discriminant valuations. Both real loci are connected. For $B$,
$$
 \Omega=2^{-1/3}\int_{-1}^{\infty}\frac{du}{\sqrt{1+u^3}}
 \ \ge\ 2^{-1/3}(1+3/\sqrt2)>2.1,
$$
by dividing at 0 and 1. For $B'$ the corresponding integral is $108^{-1/6}\int_1^\infty (u^3-1)^{-1/2}du>2/108^{1/6}>0.7$. The torsion bounds at $\phi(0)$ force $L(B,1)/\Omega=1/3$ in the first case and $1$ in the second. In either case halving the logarithm gives a point of even order, different from $T$. This proves the claim without rounding a special value.

## 2. Every Fricke fixed point

In characteristic zero there is no fixed cusp because the denominator divisor is exchanged with its complementary divisor and $108$ is nonsquare. At a fixed noncuspidal pair $(E,C)$ an isomorphism $E/C\simeq E$ gives an endomorphism $\beta$ of degree 108 with cyclic kernel $C$ and $\ker\widehat\beta=C$. Hence $\widehat\beta=u\beta$ with $u$ a unit. The Gaussian maximal order has no element of norm 108 because 3 is inert. In the Eisenstein maximal order an element of this norm is divisible by 2 because 2 is inert, contradicting cyclicity. All remaining units are $\pm1$, so $\beta^2=\pm108$. The positive sign is impossible. In particular $\beta=\pm6\sqrt{-3}$.

In the order $\mathbf Z+f\mathbf Z\omega$, $\omega=(1+\sqrt{-3})/2$, membership requires $f\mid12$. Cyclicity is equivalent to $\beta\notin\ell\,\mathrm{End}(E)$ for every prime $\ell$, since a noncyclic kernel contains some $E[\ell]$. Thus $\gcd(6,12/f)=1$, giving $f=12$. Conversely every such CM curve gives just one fixed pair since the two possible endomorphisms have the same kernel. The CM theorem on the conjugacy of $j$-values for a fixed order now gives a single Galois orbit. By §1 all these fixed points have image under $F$ in $A[2]\setminus\{0\}$.

The same holds over $\overline{\mathbf F}_p$ for $p>37$. The involution extends over the smooth proper modular curve at $p$ and every geometric fixed point lifts over a strictly henselian complete unramified base with algebraically closed residue field. Indeed the lifts through successive square-zero thickenings are torsors under the tangent space tensored with the ideal, and averaging for a group of order two gives a fixed lift at each step. Properness gives the point. The map to the good elliptic scheme extends by the Néron mapping property and the nonzero two-torsion remains nonzero.

## 3. The orders and the two halves of the trace

Define a negative fundamental discriminant $D$ and a conductor $f$ by
$$
 (D,f_3)=
 \begin{cases}(-p,1)&p\equiv3\bmod4,\\(-3p,3)&p\equiv1\bmod4,\end{cases}
 \qquad
 f=f_3 f_2,\qquad
 f_2=\begin{cases}1&D\equiv1\bmod8,\\2&D\equiv5\bmod8.\end{cases}
$$
Let $H=\mathbf Q(\sqrt D)$, $O=\mathbf Z+fO_H$, $G=\operatorname{Pic}(O)$, and $H_f$ its ring class field. We construct an invertible ideal $\mathfrak n=\mathfrak n_2\mathfrak n_3$ with cyclic quotient of order 108. Ideals specified locally below are completed by unit ideals elsewhere.

* At split 2 take the square of either prime. At inert 2, locally $O_2=\mathbf Z_2[\sqrt D]$. The principal ideal $(1+\sqrt D)$ has norm of valuation two and cyclic quotient because the generator is primitive in this basis.
* For $D=-p$, 3 splits, so take the cube of either prime above 3. For $D=-3p$, locally $O_3=\mathbf Z_3[3\sqrt D]$. Use the principal ideal generated there by $3\sqrt D$, of norm $27p$ as an element. This gives local index 27 and cyclic quotient. In this case $\overline{\mathfrak n}_3=\mathfrak n_3$, $\mathfrak n_3^2=(27)$, and
$$
 (3\sqrt D)=\mathfrak n_3\mathfrak p
$$
where $\mathfrak p$ is the invertible prime of norm $p$. The element belongs to $O$ also when $f_2=2$, and is a unit at 2.

In all cases $\mathfrak n\overline{\mathfrak n}=(108)$. Let $U$ be trivial for $D=-p$ and generated by $[\mathfrak n_3]$ for $D=-3p$. Then $G/U$ has odd order. Indeed the kernel of the map to the maximal class group has odd order, by the order class number formula (factor 3 at inert 2 if present and factor 3 at ramified 3 if present). For $D=-p$ the maximal class group is odd by genus theory. For $D=-3p$ its quotient by squares has order two. The nontrivial genus character is the one from $\mathbf Q(\sqrt p)$, evaluating as $(m/p)$ on ideals of norm $m$ prime to $p$, using $p\equiv1\bmod4$. This formula includes the prime above 3 by the Artin symbol in the compositum. Its pullback to $G$ is $-1$ on $[\mathfrak n_3]$ since $(27/p)=-1$ (equivalently use $\mathfrak p$ and its class in the maximal order). Thus the two-primary part is cyclic with an element of order two outside the squares and has order exactly two.

Write
$$
 x_a=(\mathbf C/\mathfrak a,\ \mathfrak n^{-1}\mathfrak a/\mathfrak a)\qquad (a=[\mathfrak a]\in G).
$$
These are one orbit over $H$ under $G=\operatorname{Gal}(H_f/H)$, acting by ideal multiplication or inverse multiplication according to the convention. This is the main theorem of complex multiplication for orders. It applies without coprimality of $f$ and 108. Indeed the idelic action multiplies both lattices by the same idele, and their common stabilizer modulo $H^\times$ is $\widehat O^\times$ since they are invertible. See also G. Shimura, *Introduction to the Arithmetic Theory of Automorphic Functions* (1971), Chapter 5, for reciprocity on CM elliptic curves with level structure.

When $D=-3p$, $W_{27}$ takes $x_a$ to $x_{[\mathfrak n_3]^{-1}a}$. Indeed it replaces the first lattice by $\mathfrak n_3^{-1}\mathfrak a$, reverses $\mathfrak n_3$ to its conjugate, which here is unchanged, and preserves the 2-orientation. Thus $F(x_a)$ depends only on $aU$ in both cases. The sum
$$
 Z=\sum_{aU\in G/U} F(x_a)
$$
belongs to $A(H)$, and the full trace is $|U|Z$.

## 4. The fixed coset lifts to a Fricke fixed reduction

Fix a prime of $H_f$ above $p$ and let $\sigma$ be its nontrivial inertia element over $\mathbf Q$. The ring class extension is unramified over $H$ there, so this element has order two and acts by conjugation on $H$. Let $c$ denote complex conjugation for our complex embedding. Conjugating lattices and using the dual isogeny gives
$$
 c x_a=W_N x_{[\mathfrak n]a^{-1}},\qquad
 \sigma x_a=W_N x_{\delta a^{-1}}
$$
where $\delta$ is $[\mathfrak n]$ times the class acting by $\sigma c$ (or its inverse). The element $\delta$ is a square in $G$. For odd $G$ this is automatic. Otherwise the genus character of $[\mathfrak n]$ is $(108/p)=-1$. On $\mathbf Q(\sqrt p)$ inside the genus field, $c$ acts trivially and $\sigma$ nontrivially by ramification. Thus the two character values cancel, proving the assertion.

The involution $aU\mapsto\delta a^{-1}U$ has exactly one fixed coset by oddness. This coset has a representative $a$ with $a^2=\delta$ in $G$ itself. In the reduction of $Z$, all other terms cancel in pairs since inertia preserves reduction and $F W_N=-F$. The remaining point $x_a$ reduces to a $W_N$ fixed point by the exact equality $\sigma x_a=W_N x_a$. By §2, $Z$ reduces to a nonzero point of order two. As $A(H)[2]=0$, the point $Z$ is nontorsion.

## 5. The derivative

Use X. Yuan, S.-W. Zhang and W. Zhang, *The Gross–Zagier Formula on Shimura Curves* (2013), Theorem 1.2, as stated also in [W. Zhang, *The Birch–Swinnerton-Dyer conjecture and Heegner points: a survey* (2013), §§3.6–3.8, Theorem 3.2, (3.8)](https://math.mit.edu/~wz2113/math/online/CDM2013%20final.pdf#page=21). Use the modular curve tower, the embedding of $H$ from the above lattice pair, trivial character and the new vector giving $\phi$, paired with itself under the principal polarization. The central characters are trivial. In the rationalized Mordell–Weil group the torus average is $|U|Z/|G|$ by CM reciprocity and the probability normalization of §3.6. The cusp normalization agrees with the Hodge normalization there (the Hodge class is rationally proportional to the cusp divisor by the discriminant modular form, and cusp differences are torsion). Translation by $T$ also disappears. The full new line gives a pure tensor and its self-pairing on the modular side is nonzero by the positive degree. The use of the arbitrary-vector formula permits the overlapping conductor primes at 2 and 3. The nonzero average already supplies the toric functional and hence the local compatibility required by Saito–Tunnell. The positive canonical height in (3.8) forces a nonzero central derivative of $L(A/H,s)$.

Now $L(A/H,s)=L(B,s)L(B^{(D)},s)$, and the first factor has nonzero central value and positive sign. For $D=-3p$, the second factor equals $L(B^{(p)},s)$ by twisting the rational three-isogeny $B\to B^{(-3)}=B'$ by $p$. For $D=-p$ it is the desired twist directly. The sign of $B^{(d)}$ is $+1\cdot\chi_d(-108)=(-3/p)=-1$ by the coprime twist formula. Hence its central order is exactly one, as asserted.
