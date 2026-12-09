# The other half of the Eisenstein ring class field and cancellation of the positive quartic conductor

**Status: proved.** Session Astra-serre-272e3495-20261206.

Let $E/\mathbf Q$ be non-CM, let $K_p=M=\mathbf Q(\sqrt{-3})$ at a true nonsplit-normalizer prime $p>37$, and put $t=(p+1)/6$. At an attained depth $j$ write $D_j$ for the projective field, $H_j=H_{p^j}(M)$ for the full ring class field, and $L_j$ for its subfield of index two. Put $B_\epsilon:y^2=x^3-1728\Delta^\epsilon$, with $\epsilon=(-1)^j$. We determine which **quadratic twist** transfers the odd tame characters of the actual $C[3]$-trace to $H_j$, compute its conductor and both functional-equation signs, and apply the primitive and wild averages. All twisting characters below are characters of the original local and global fields.

Write
$$
 V=\prod_{\substack{q\ge5,\ q\ne p,\ v_q(J-1728)>0\\
                                      v_q(J-1728)\ {\rm odd}}}q,\qquad
 V^*=(-1)^{(V-1)/2}V,\qquad J=j(E).
$$
There is no pole at $2$ for a true $p>37$, by the Tate pole bound. Let $e_2$ be the semistability defect of $E/\mathbf Q_2$, the order of the finite inertia image on a prime-to-two Tate module. Take $e_2=1$ in good reduction. Define the squarefree signed integer
$$
                 d=\begin{cases}
                   V^*, & e_2\ne4,\\
                  -2V^*,& e_2=4 .
                 \end{cases}                                          \tag{1}
$$
For $B=B_\epsilon$ write $A=B^{(d)}$ for its rational quadratic twist. At $p$ these two curves have the same conductor exponent. Write $f\le1$ for the conductor exponent of their CM Hecke characters at $p$; the rational conductor exponent is $2f$. Then
$$
           \sqrt{N_A}\asymp \frac{\sqrt{N_B}}{V},\qquad
                          v_3N_A=v_3N_B.                               \tag{2}
$$
All constants in this local conductor comparison are absolute and effective.

**Residual theorem.** Suppose $p\nmid N_B$ and write $B=B_-$. Fix $k$ with $\omega(2t)\le k$. Both of the following tests use the same original $p$, including when $J$ is integral:
$$
 \begin{array}{c|c}
   W(B)=-1
     &p\ll_k \sqrt{N_B}(1+\log\log(3N_B))^2\\
   W(A)(-1)^{v_3N_B}=+1
     &p\ll_k \sqrt{N_A}(1+\log\log(3N_A))^2 .
 \end{array}                                                          \tag{3}
$$
The first row is the half-field theorem. The second row tests primitive characters of the **full** ring class group using the actual curve $A$, and its conductor has lost all factors $q^2$ at $q\mid V$. At a bad $p$ one already has $p\le\sqrt{N_A},\sqrt{N_B}$. The constants in (3) also include bounded-length short-sum thresholds. For $p=5\bmod12$ the twist in (1) is trivial; for $p=11\bmod12$ the identification of the two full fields is not imposed.

If $[\Delta]=[-3]$, the two curves have the same global root number at either parity, and $d$ equals $1$ or $-2$. In this case (3) applies whenever $W(B_-)=-1$ **or** $v_3N_{B_-}$ is even. In particular if this latter parity is even, both possible global signs are covered. If all pole orders away from $2,3$ are multiples of three, this gives
$$
        p\ll_k U(1+\log\log(3U))^2,\qquad
        U=\prod_{q\ge5,\ v_q(J)>0,\ 3\nmid v_q(J)}q.                 \tag{4}
$$
Here $U$ may vary. In the remaining case $W(B_-)=+1$, $v_3N_{B_-}$ odd, both residual character families in this discriminant class have negative sign. Neither mean proves a residual exclusion there. No bound on $\omega(2t)$ is needed for the wild-depth theorem in §5.

## 1. The character comparing the two cyclic lifts

The full projective image is dihedral, with its cyclic rotations $C_j$ of order $(p+1)p^{j-1}$. The fixed field of $C_j[6]$ is $L_j$. Indeed the full-depth principal-ideal theorem places it inside $H_j$, and this ring class field is cyclic over $M$ with degree $(p+1)p^{j-1}/3$. Put $D'_j=D_j^{C_j[3]}$. The cyclic extensions $D'_j/M$ and $H_j/M$ both have degree $2tp^{j-1}$, and their index-two subfields both equal $L_j$. See [the ring class trace theorem, §§1,3](R2119-ring-class-traces-at-a-genuine-pole-and-central-vanishing-in-the-eisenstein-field.md).

When $p=5\bmod12$ the original field inclusion already uses $C_j[3]$, because $\gcd(12,p+1)/2=3$. Equality $D'_j=H_j$ follows by degrees. In this case take the trivial comparison character.

In the other case $p=11\bmod12$ and $4\mid 2t$. At the residual level take faithful characters $\lambda_D,\lambda_H$ of the two cyclic extensions of $M$ with common square. Such a choice is possible since both squares generate the character group of $L_1/M$ and $(\mathbf Z/2t)^\times\to(\mathbf Z/t)^\times$ is onto. The ratio $\nu=\lambda_D/\lambda_H$ is quadratic or trivial on $G_M$. It is fixed by conjugation, as both characters are anticyclotomic. Extend it to $G_{\mathbf Q}=G_M\rtimes\langle c\rangle$ using an actual complex conjugation. The two rational extensions differ by $\chi_{-3}$. If $\nu$ is ramified at $p$ on $M$, replace $\lambda_H$ by its product with the unique quadratic character of $H_1/M$. This latter character is ramified at $p$ because the whole ring class group at this conductor is generated by local units, $M$ having class number one. Each nontrivial quadratic character of tame inertia at this odd prime has the same restriction there. The adjustment therefore removes the ramification of $\nu$ while preserving the common square and faithfulness of $\lambda_H$: multiplication changes its exponent by $t$ and $t$ is even. Since $M/\mathbf Q$ is unramified at $p$, the rational extensions are also unramified there.

For every $j$ the same $\nu$ works. The $p$-primary subextensions of $D'_j$ and $H_j$ both belong to $L_j$ and coincide. Their prime-to-$p$ quotients are $D'_1$ and $H_1$ respectively. Thus if the tame exponent $b$ is odd and $\rho$ is any wild character, then as characters of $G_M$
$$
                 \lambda_D^b\rho=\nu\,\lambda_H^b\rho .               \tag{5}
$$
The even exponents agree without the twist. These two cases correspond exactly to the signs of the action of the unique order-two element of the full tame rotation. In a common compositum, the quadratic isomorphism between $B$ and $A$ transports the component of $B$ for the left hand character in (5) to the component of $A$ for $\lambda_H^b\rho$. It descends there to the $H_j$-rational Mordell–Weil representation, by Galois invariance in the common kernel. Equivalently apply the rational character projectors after tensoring with a splitting field of the cyclic group. This argument does not identify the original points with individual points over $H_j$ before twisting and projecting.

## 2. Determining the rational twist and its conductor

For $q\ge5$, $q\ne p$, $M/\mathbf Q$ is unramified. The field $H_1/M$ is unramified there. At a genuine pole the projective inertia of $E[p]$ is trivial by the actual Tate condition. At a potentially good prime, inertia is tame of order $1,2,3,4$ or $6$ in the prime-to-$q$ representation and its finite action is faithful modulo $p>37$. Its determinant is trivial; the scalar part has order at most two. On passing to $D'_1$ the projective order-three part is removed. Thus $\nu$ is ramified precisely at the primes of defect four. In residue characteristic at least five this is exactly $v_q(J-1728)>0$ odd: in a minimal equation the discriminant valuation at defect four is $3$ or $9$, and $v_q(J-1728)=2v_q(c_6)-v_q(\Delta)$; conversely odd positive valuation gives odd minimal discriminant valuation with $J$ a unit and hence defect four. The affine trace on $B=y^2=x^3+c_B$, $c_B=-1728\Delta^\epsilon$, has $v_q(c_B)\equiv3\bmod6$ there. Indeed $v_q(J)=0$ gives $v_q\Delta=3v_q(c_4)$, odd. Hence $B$ has conductor exponent two and becomes a good sextic twist upon multiplying its constant by $d^3$ with $v_q(d)$ odd. Outside this support the rational twist is unramified and preserves the conductor.

At 2 the field $M_2/\mathbf Q_2$ is unramified quadratic, and inertia lies in the original Cartan. Since potentially good inertia is finite of order at most $24$, and $p>37$, reduction is faithful and the original inertia is cyclic. Its order is $1,2,3,4$ or $6$ (use the finite automorphism groups of good elliptic curves in characteristic two). Only the order four case has surviving inertia in $D'_1/M$. In that case take a generator of inertia with eigenvalues $i,-i$ in characteristic zero. Arithmetic Frobenius at 2 lies outside the nonsplit Cartan and interchanges its two eigenlines mod $p$. The inertia characters are distinct after reduction: order four of determinant one lies inside the norm-one torus, forcing $4\mid p+1$. Thus the Weil representation exchanges those inertia characters under Frobenius also in characteristic zero, and is induced from the unramified quadratic extension. The two possible inertial types are $\tau_{\rm sc,2}(5,4,4)$ and its twist by $\varepsilon_{-4}$. For either type the ratio of the two eigencharacters on inertia is precisely the restriction of $\varepsilon_{-8}$, the character of $\mathbf Q_2(\sqrt{-2})$. For the first this is the identity $\chi^s=\chi\varepsilon_{-8}$ on inertia, and twisting both eigencharacters does not change their ratio. This is the last step of the proof of [Dembélé–Freitas–Voight, Proposition 6.4.1(d)](https://jvoight.github.io/articles/inertial-types-042325.pdf#page=27). The projective order-two comparison $\nu$ therefore has precisely that dyadic restriction. In all other cases $\nu$ is unramified at 2.

Choose the rational extension of $\nu$ whose squarefree representative has no factor 3, by using the choice between $\nu$ and $\nu\chi_{-3}$. This choice only changes the rational CM curve by its quadratic CM self-twist, which is rationally isogenous. A squarefree rational integer of odd part $V$ up to sign and prime to three, unramified at 2, must be $V^*=(-1)^{(V-1)/2}V$. If its inertia at 2 is $\varepsilon_{-8}$, its quotient by $-2$ must instead be unramified there and the representative is $-2V^*$. This proves (1). It includes $p=5\bmod12$: there is no order-four inertia inside the determinant-one Cartan at any unramified prime of $M$, so $V=1$ and $e_2\ne4$. In particular these comparisons require no choice of Frobenius sign at an untested prime.

The rational extension is unramified at 3, preserving the conductor there. At 2 the lists of sextic twist classes are finite, so the quotient of the conductors at 2 is bounded by an absolute effective constant. At $p$ the character is unramified. These facts give (2). One can also record the exact root number correction. Write $c_B=2^a c_0$ with $c_0$ a dyadic unit, and write $\chi_{-4}(c_0)=1,-1$ according as $c_0=1,3\bmod4$. Then
$$
 \frac{W(A)}{W(B)}=\left(\frac{-1}{V}\right)
       \left(\frac{V^*}{3}\right)^{v_3N_B}
       \begin{cases}
          1,&e_2\ne4,\\
          (-1)^{a/3}\chi_{-4}(c_0),&e_2=4 .
       \end{cases}                                                    \tag{6}
$$
For $V=1$ the first symbol is one. At each $q\mid V$, $B$ is a ramified quadratic twist of a good curve and has sign $(-1/q)$; $A$ is good. All other $q\ge5$ have unchanged local signs, since at bad primes the tame potentially good conductor exponent is two and the twist is unramified. At 3 use the unramified quadratic twist formula and $(-2/3)=+1$. At 2 the conductor exponent of $B$ is even since $M_2/\mathbf Q_2$ is unramified quadratic and $B$ is CM by $M$. An unramified twist therefore leaves its root number unchanged.

If $e_2=4$, an extension with ramification degree four giving good reduction yields $12\mid4v_2\Delta$ by scaling minimal discriminants. Equivalently one can use the finite inertia field after passing to the maximal unramified local extension. Thus $3\mid a$. The squarefree twist $-2V^*$ has odd unit $-V^*\equiv-1\bmod4$ and multiplies the sextic constant by its cube. If $a=0\bmod6$, the root number of $B$ at 2 is minus one; at the new valuation $3\bmod6$ the sign is minus one precisely when $c_0=1\bmod4$. If $a=3\bmod6$, the old sign is minus one precisely for $c_0=3\bmod4$ and the new sign is minus one. These are exactly the two values in (6), from [Várilly-Alvarado, Lemma 4.1](https://msp.org/ant/2011/5-5/ant-v5-n5-p04-s.pdf#page=11). Since $a$ may be negative, the signs here and in (6) use its residue modulo six.

For $[\Delta]=[-3]$ both $B_\epsilon$ have a rational square as their constant, and every $v_q(J-1728)$ at $q\ge5$ has even parity. Thus $V=1$, $d=1$ or $-2$ and (6) is identically $+1$: if $e_2=4$ then $a$ is even as well as divisible by three and $c_0$ is an odd unit square. This proves the asserted unconditional equality of the two root numbers in this discriminant class.

## 3. The sign on the other half

Let $\eta$ be a ring class character of $H_j/M$ of exact conductor $p^j$ with odd tame exponent. Its value $e=\eta_p(\sqrt{-3})$ is $-1$, because the class of $\sqrt{-3}$ generates the unique order-two subgroup of the full ring class group. The sign is computed using unitary Hecke characters. The same computation also applies to even tame exponent with $e=+1$. For $j>f$ one has
$$
        W(\phi_A\eta)=(-1)^{j-f} W(A)\, e^{\,1+v_3N_A}.              \tag{7}
$$
Away from $p,3$ the unramified twist factors cancel in pairs at split primes; the unique ideal at an inert prime is rational principal. At the ramified prime over 3 the twist is unramified, its value at the uniformizer $\sqrt{-3}$ equals $\eta_p(\sqrt{-3})^{-1}=e$ by global reciprocity, and its exponent in the unramified-twist root formula is the local Hecke conductor plus the different exponent. That sum is $v_3N_A$: the local different exponent of $M$ is one, and the rational conductor of the theta newform is $3\,N_{M/\mathbf Q}\mathfrak f(\phi_A)$. At $p$ the relative root-number quotient is $(-1)^{j-f}\eta_p(\sqrt{-3})^{-1}$ by [Li–Xu, Proposition 3.4 and the quotient calculation in the proof of Lemma 3.8](https://arxiv.org/html/2502.12648v2#S3.SS2). These are all factors. Formula (7) follows, also at a bad $p$ once $j>f$. At a good residual prime and odd tame exponent it specializes to $W(A)(-1)^{v_3N_A}$.

## 4. Residual primitivity on the full ring class group

When the second sign in (3) is positive, repeat the primitive average on $T'=\operatorname{Gal}(H_1/M)$ of order $2t$. Every character of exact order $2t$ is odd on its unique involution. All have conductor $N_Ap^2$ and sign $+1$. In the proof of [the primitive ring class central-value theorem, §§1–2](R2119-primitive-ring-class-central-values-on-each-coefficient-orbit-at-an-actual-eisenstein-prime.md), replace $t$ by $2t$ and the sixfold central subgroup of the projective torus by its subgroup of order three generated by global units. A Möbius term for $s$ and $r=1$ or $3$ now keeps $3rs$ residue lines. The three rational shortest lines are present in every term, have class one and give the same positive leading term. Any actual imaginary shortest line is still deleted by the ramified conductor at 3, whether or not that line occurs in the given coset projection. Away from these six central directions a surviving shortest vector satisfies $a^{rs}\equiv\xi\bar a^{rs}\bmod p$ with $\xi\in\mu_3$, hence has length at least $(p/2)^{1/(rs)}$ as before. Summing off-line rows gives the same bound, and the inverse lengths of the chosen shortest vectors total $O(\sqrt{rs})$. Thus the two coefficient-orbit means (one if $3\nmid2t$) stay positive for $p\gg_k\sqrt{N_A}(1+\log\log(3N_A))^2$. Any nonprimitive terms of different signs are only auxiliary smoothed series and cancel.

The true $C[3]$-trace in $D'_1$ has an order-$2t$ character for sufficiently large $p$, by [large fields for short sums, §3](R2119-large-fields-for-short-sums-of-original-neighbors-and-simultaneous-primary-support.md), applied with $d=3$ and $\omega(2t)\le k$. Its character has odd exponent and corresponds by (5) to an exact order-$2t$ character on $A(H_1)$. The rank-zero modular-factor argument on every coefficient orbit contradicts that occurrence. This proves the second row of (3). For $[\Delta]=[-3]$ combine the identical root numbers from §2 with the variable-support conductor calculation to obtain (4). The finite exceptional threshold in the short-sum theorem does not depend on the support, $E$ or its height.

## 5. An odd tame component at high depth

For any $j\ge2$ select the target $B=B_\epsilon$ with $\epsilon=(-1)^j$, put $A=B^{(d)}$ as in (1), and suppose that the right side of (7) with $e=-1$ is $+1$. Every odd tame character $\theta$ in $H_j/M$ then has this sign on all its exact order-$p^{j-1}$ wild twists. [The fixed-tame wild average](R2119-an-explicit-conductor-and-depth-bound-from-all-wild-character-averages.md) works on this full field without any change of its bound
$$
 X(A,p)=\max\{C_1\sqrt{N_A/p^{2f}}\,p^2 D_A^2,\
                     (C_1pD_A^2)^{\varphi(p+1)}\},\qquad
 D_A=1+\log\log(3N_A/p^{2f}).
$$
Indeed after averaging over the wild part, each modulus $p^i$ still retains exactly $p+1$ Teichmüller lines. The old modulus $p^{j-1}$ still carries coefficient $-1/p$. Rational generators have weight one and imaginary generators are again deleted at 3, even with odd $\theta$. All line and homogeneous-cyclotomic estimates are identical. Thus if $p^j>X(A,p)$, the odd tame, new wild part of $A(H_j)$ is zero.

We verify that this is precisely a component of positive rank at an attained depth. Write $v$ for a generator of the last wild subgroup of order $p$ and $\iota$ for the order-two rotation in $C_j/C_j[3]$. Applied to the $C_j[3]$-trace, $(1-v)(1-\iota)$ kills all old or even characters. Its expansion consists of twelve distinct primitive lines with coefficients $\pm1$. For arbitrary $J$ and sufficiently large $p^j$ it is non-torsion by [the whole-modulus short-sum theorem](R2119-fields-of-short-sums-on-the-entire-attained-cartan-modulus-and-wild-rank-for-integral-invariants.md). This incurs the uniform bounded-length threshold for twelve terms.

For nonintegral $J$ there is a direct proof at every depth $j\ge2$ and hence an effective constant without this threshold. Work at any actual pole and use the normalized leading Tate logarithm and the full-line chart of the small-trace theorem. Take the multiplicative line to be infinity, write $x$ for the affine coordinate and $D_0=\theta_0^2$ for its nonsquare torus parameter. The $C[3]$-orbit of infinity has finite coordinates $u,-u$ with $u^2=-D_0/3$. Its image by the order-two rotation has affine coordinates $0,3u,-3u$. The missing infinity term remains of higher valuation under the last wild group. For $k=0,\ldots,p-1$ the action of $v^k$ adds to an affine $x$ the quantity $k p^{j-1}c(x^2-D_0)$ modulo $p^j$, for a fixed nonzero $c\bmod p$. This follows by multiplying the representative $x+\theta_0$ by $1+p^{j-1}\gamma\theta_0$ and renormalizing its $\theta_0$ coefficient, with $c=-\gamma$; $2(j-1)\ge j$. The original affine phase has the same unit slope for all lines. Therefore in the leading residue of $v^k(1-\iota)\sum_{g\in C[3]}gY$, the three possible frequencies as a function of $k$ are proportional to $-4D_0/3,-D_0,-4D_0$. They are distinct and nonzero for $p>37$. The middle frequency occurs once, from the finite coordinate zero with nonzero coefficient. Distinct characters of the cyclic group of order $p$ are linearly independent in the residue algebraic closure at the true pole, whose characteristic is different from $p$. Consequently the leading residue is not constant in $k$; for some adjacent difference its leading residue is nonzero. The equivariant formal logarithm then makes $(1-v)(1-\iota)\sum_{g\in C[3]}gY$ non-torsion. This proof never requires one fixed five-term difference to be nonzero at every pole.

Now transport by (5). A positive rank in just these odd new characters contradicts the vanishing above. On a parity for which (7) is positive at $e=-1$, the same first-forbidden-parity argument as in the depth theorem gives $p^{h_p}\le pX(A,p)$ for nonintegral $J$, or $p^{h_p}\le p\max\{X(A,p),P_0\}$ for all $J$ with a uniform short-sum threshold $P_0$. The even parity of the tame exponent retains its previous independent criterion on $B$. If $[\Delta]=[-3]$ and $v_3 N_{B_\epsilon}$ is even, the two tame signs are opposite at this $j$ by (6)–(7); some one of the two tests always applies on that parity, without a root-number hypothesis or a condition on $\omega(p+1)$. Which test is used is determined by the global root number. A bound on the full depth does not by itself exclude an attained prime at depth one.

## Source versions

The local dyadic types are taken from L. Dembélé, N. Freitas and J. Voight, *On Galois inertial types of elliptic curves over Q_p*, accepted to Mathematics of Computation, DOI [10.1090/mcom/4107](https://doi.org/10.1090/mcom/4107), author version 23 April 2025, Proposition 6.4.1(d) and the final identities in its proof. The accepted status is recorded on [Voight’s research page](https://jvoight.github.io/research.html). The proof above uses the character ratio for the original curve, not an inertial type inferred from the CM target. The sextic local signs are A. Várilly-Alvarado, *Density of rational points on isotrivial rational elliptic surfaces*, Algebra & Number Theory 5 (2011), Lemma 4.1. For the odd ring class character, the proof of (7) retains its value at the trace-zero element in the general inert formula; it does not apply the special odd-order wild simplification to an order-two tame character. The remaining analytic estimates and geometric non-torsion statements are proved in the linked repository results.
