# The two Cardano sides and the true symplectic sign without a common two-division module

**Proved.** Let $E/\mathbf Q$ be non-CM with integral $J=j(E)$, and suppose its actual nonsplit-normalizer prime $p>37$ has quadratic field $M=\mathbf Q(\sqrt{-3})$, also the sign field of $E[2]$. Normalize as in [the signed fourth-level theorem, §1](R2119-a-true-fourth-level-quadratic-twist-of-the-eisenstein-invariant-rows-at-a-bad-dyadic-target.md), by a simultaneous quadratic twist, so
$$
       E[p]\simeq A_b[p],\quad A_b:y^2=x^3+b^2,\qquad
       \Delta_E=-3s^2,\quad [s]\in\{[1],[-3]\}
                       \text{ in }\mathbf Q^\times/\mathbf Q^{\times2}.
$$
The last choice fixes the sign of $s$: the valuations away from three are even. Use this sign to order the two original sides
$$
       U=8+c_6/(9s),\qquad V=8-c_6/(9s),\qquad J=27UV .
$$
They lie in $\mathbf Z[1/3]$ by their sum and product. We impose **no** isomorphism $E[2]\simeq A_b[2]$. In particular $b$ need not be determined by one ratio of the two sides. The sign choice uses the normalized comparison, not an arbitrary quadratic twist of just one of its two curves.

Put $\epsilon=1$ for $[s]=[1]$, $\epsilon=0$ for $[s]=[-3]$. The Weil multiplier $\mu$ of **the given global congruence** satisfies
$$
              \left(\frac{\mu}{p}\right)=
                 \left(\frac{3}{p}\right)^\epsilon.                \tag{1}
$$
Consider all $q\ge5$, $q\ne p$, with $v_qJ>0$ not divisible by three. Place $q$ on the unique side it divides. Call it direct if $v_q b\equiv-v_qJ\bmod3$, opposite if $v_q b\equiv v_qJ\bmod3$. These are exhaustive, and the direct and opposite products are exactly $R_{J/b},R_{Jb}$, respectively, in the notation of the signed theorem. For a side $Z$ write $i_Z=1$ for $U$, $i_Z=0$ for $V$. Then:

- For $p\equiv5\bmod12$, every direct $U$-prime is $1\bmod4$. On **both** sides, every opposite prime satisfies
$$
             \left(\frac{q}{p}\right)=
                     \left(\frac{-1}{q}\right)^{i_Z}.             \tag{2}
$$
- For $p\equiv11\bmod12$, every direct $U$-prime split in $M$ is $1\bmod4$, and every opposite prime on either side satisfies $(q/p)=1$.
- For either $p$, every opposite prime split in $M$ has $4q\ge p^2$. In fact at such a prime a Frobenius generator $\pi_q$ of norm $q$ in $\mathcal O_M$ has $\pi_q/\bar\pi_q$ in the reduction of $\mu_6$ modulo $p$.

In particular every opposite $U$-prime splits in $\mathbf Q(\sqrt{-p})$; every opposite $V$-prime splits in $\mathbf Q(\sqrt{(-1)^{(p-1)/2}p})$. Thus when the signed theorem passes the $Jb$-row its near-linear lower bound must be paid entirely by primes with these splitting conditions and the stated size threshold on ordinary primes.

## 1. The same multiplier at three

Work over $\overline{\mathbf Q}_3$ and identify $p$-torsion by good reduction, preserving the Weil pairing. Both curves have potentially good reduction. For either curve $C$, let $\delta_C=v_3(\Delta_C)$ on a rational model; differences by multiples of twelve are immaterial. We have
$$
               \delta_E=1+2v_3s,\qquad\delta_{A_b}=3+4v_3 b .
$$
In particular both are odd. The action of inertia on the geometric good reduction is by automorphisms, with character on the differential given, up to a common inversion convention, by the residue of $\sigma(u_C)/u_C$, $v_3u_C=\delta_C/12$. Indeed one scales from the rational model to a good equation, and the invariant differentials change by this factor. Its residue on a tame generator is the corresponding power $\delta_C$ of a fixed primitive fourth root: write $u_C$ as a unit times $(3^{1/12})^{\delta_C}$ and note inertia fixes the residue of the unit. The two fourth roots agree if $\epsilon=0$ and are inverse if $\epsilon=1$. In particular the special curves have automorphisms of order divisible by four, hence $j=0$ in characteristic three. One can see this directly by completing the square: a nonzero quadratic coefficient on the right forces the abscissa scaling to be one and the translation to vanish.

Choose geometric identifications with $C_0:y^2=x^3-x$ in characteristic three. Its automorphisms fixing the origin are $x\mapsto u^2x+r,\ y\mapsto u^3 y$, with $u^4=1$, $r\in\mathbf F_3$. The translations are a normal $C_3$, inverted by the generator of a $C_4$. A fixed Frobenius lift acts on the reduction by an element of this group composed with the degree-three Frobenius $\Pi$ of $C_0$ (we use arithmetic Frobenius). This follows by transporting the good models under the lift, then using the residue-field third power. Conjugation by $\Pi$ fixes translations and inverts the fourth roots. These assertions hold on all prime-to-three torsion groups, including the two-torsion.

Transport the first representation by $\Pi^\epsilon$ on the $p$-torsion. Its tame fourth-root character now agrees with that of the second. The two images of a fixed lift of a tame generator can be identified by conjugation by a translation, since all three elements with a given primitive multiplier are conjugate in this way. The two representations kill exactly the same wild inertia subgroup by the given $p$-congruence: the indicated automorphisms act faithfully on $p$-torsion (the nontrivial cubic translations have order three there, and the fourth-order elements square to negation). Thus the remaining wild maps either are both trivial, or agree up to inversion into the translations. Conjugation by the now common tame generator corrects inversion while preserving that generator. We have matched all inertia by automorphisms and the one factor $\Pi^\epsilon$.

The quotient of the two resulting Frobenius operators is an automorphism centralizing inertia, since the actions agree on all inertia and both Frobenii implement the same conjugation there. The centralizer of the tame generator in the automorphism group is its cyclic group of order four. The quotient has even permutation sign on $C_0[2]-0$: the original discriminants have the same square class, and the conjugations used above preserve sign also on two-torsion. Every generator of this cyclic four-group exchanges two of the three abscissas, so the quotient is $\pm1$. If wild inertia acts nontrivially, an existing $p$-intertwiner after our transformations must be scalar: the wild cubic has irreducible polynomial $X^2+X+1$ and the tame generator inverts it. Thus in this case the Frobenii already agree. If wild inertia is trivial, the Frobenii invert the tame generator by the tame relation $3=-1\bmod4$. Conjugating by this generator now corrects any central minus sign and leaves inertia unchanged.

In this tame case as well, the full centralizer on $p$-torsion consists of scalars: an operator commuting with the non-scalar order-four matrix $T$ belongs to $\mathbf F_p[T]$, and the Frobenius sends $T$ to $-T$. We have proved that every given intertwiner differs by a scalar from one built out of geometric automorphisms and $\Pi^\epsilon$. Its multiplier therefore has the square class of $3^\epsilon$, proving (1).

## 2. Identifying the side and the cubic direction

At $q\ge5$, $q\ne p$, use minimal equations, short on both sides. The comparison curve has $v_q b=e\in\{0,1,2\}$ after cubing away the other powers. Over $\mathbf Q_q(q^{1/3})$ it is good. So is $E$ by potentially good reduction, the isomorphism on $p$-torsion and torsion-freeness of the principal congruence kernel at $p$. With $\delta=v_q\Delta_E$ we have $4\mid\delta$. Since $J$ is integral, $3v_q(c_4)\ge\delta$ and $2v_q(c_6)\ge\delta$; minimality gives $\delta<12$. Thus $\delta=4d$ with $d\in\{0,1,2\}$. Good reduction is equivalent on the two sides by the same inertia argument, so $e=0$ exactly when $d=0$. Now $v_qJ\equiv-d\bmod3$, giving the claimed exhaustive direct ($e=d$) and opposite ($e=-d\bmod3$) partition, including the equalities of the two supporting products.

For $d\ne0$ the reduction after the scalings $q^{d/3},q^{e/3}$ is
$$
             y^2=x^3+B,\quad B=\overline{-c_6/(864q^{2d})},
            \qquad y^2=x^3+C,\quad C=\overline{(b/q^e)^2},
$$
respectively, with $B,C\ne0$. A Frobenius lift fixing $q^{1/3}$ acts by the usual $q$-power on each of these curves. The two cubic inertia actions match under geometric identification exactly in the direct case and are inverse in the opposite case, by the powers of the scalings. Since $c_6/(72s)$ reduces to $-1$ on $U$ and $+1$ on $V$, the unit $B$ is respectively the reduction of plus or minus $s/(12q^{2d})$. Hence
$$
       t=(B/q)=(-1/q)^{i_Z}(-3/q)^\epsilon.                       \tag{3}
$$
Here $(a/q)$ denotes the quadratic residue symbol, with the even valuation removed when necessary.

## 3. The two Frobenius calculations

Identify the first good special curve with the second using a sixth root of $C/B$. The transported first Frobenius is $wF$ where $F$ is the second Frobenius, $w\in\mu_6$, $w^3=t$: indeed the scaling factor of $w$ is the chosen sixth root to the power $1-q$, and $C$ is a square. This identification preserves the pairing. The common cubic endomorphisms generate $\mathcal O_M/p=\mathbf F_{p^2}$, acting on both $p$-torsion groups under this identification. A true intertwiner now commutes with this field on the direct part and acts conjugate-linearly on the opposite part.

If $q$ splits in $M$, $F$ is multiplication by an algebraic integer $\pi_q$ of norm $q$ in $\mathcal O_M$ on reduction modulo $p$. Indeed Frobenius commutes with the CM units, so is in their rational centralizer $M$ in the endomorphism algebra, and its degree is its norm. In the direct case the Frobenii must coincide, giving $w=1$ and $t=1$. In the opposite case we have
$$
                   \bar\pi_q\equiv w\pi_q\bmod p .
$$
If $t=1$, change $\pi_q$ by a sixth root of unity to make the new value congruent to its conjugate. Its imaginary coefficient in the integral basis is divisible by $p$, and cannot be zero as its norm is prime. Thus $4q\ge 3p^2$, and $(q/p)=1$. If $t=-1$, make the new value congruent to the negative of its conjugate in the same way, since $-w$ is a cube root of unity. Its trace is then divisible by $p$ and nonzero (a trace-zero norm would be three times a square). Thus $4q\ge p^2$ and $(q/p)=(3/p)$, by the norm on the trace-zero line modulo $p$.

If $q$ is inert in $M$, $F$ is conjugate-linear and has determinant $q$. A direct intertwiner is multiplication by $a\in\mathbf F_{p^2}^\times$ with $\bar a/a=w$; an opposite one is $aF$ with $\bar a/a=\bar w$. In either case
$$
                (Na/p)= (3/p)^{(1-t)/2}.
$$
Indeed for a cubic right side take $a$ a cubic root of unity, and for minus a cubic right side multiply such an $a$ by $\sqrt{-3}$; all solutions differ by a rational scalar modulo $p$. The two computed multipliers on the inert primes therefore give
$$
 \left(\frac{3}{p}\right)^\epsilon
        =\left(\frac{q}{p}\right)^{\mathbf 1_{\rm opposite}}
              \left(\frac{3}{p}\right)^{(1-t)/2}.                 \tag{4}
$$
Finally $(3/p)=-1$ for $p=5\bmod12$ and $+1$ for $p=11\bmod12$. Substitution of (3) into (4) and the split conclusions gives the assertions in each case. The last splitting statements follow by quadratic reciprocity. These restrictions apply with arbitrarily many contacts; they give no bound on the number of primes satisfying the required symbols.

## 4. A cubic residue restriction, also at multiples of three

There is a stronger restriction on **every** $q\ge5$ split in $M$ dividing $UV$, including $3\mid v_qJ$. Put $D=Jb/4$. At a direct prime $D\in\mathbf Q_q^{\times3}$ without a size hypothesis. At any of these split primes with $4q<p^2$,
$$
             D\in\mathbf Q_q^{\times3},\qquad
                q\mid U\ \Longrightarrow\ q\equiv1\bmod4.         \tag{5}
$$
More precisely, **every** $q\equiv7\bmod12$ dividing $U$ satisfies $4q\ge p^2$ and $(q/p)=(3/p)$, hence $(-p/q)=1$, even if its exponent is a multiple of three.

Indeed at direct split contacts $w=1$, so $B/C$ is a sixth power in $\mathbf F_q^\times$. When $3\mid v_q J$ use the very same reductions with $e=d=0$. In this case the intertwiner need not preserve a prescribed cubic inertia, but conjugacy of $wF$ and $F$ implies $w\pi_q\equiv\pi_q$ or $\bar\pi_q$ modulo $p$ by their eigenvalues. In the second case the split argument of §3 gives the same size bound and symbol; in the first $w=1$. On the $U$-side $q\equiv7\bmod12$ forces $t=-1$, excluding $w=1$.

Finally, in all the cases with $w=1$ we have $d=e$ and $v_qD\equiv0\bmod3$. The identity $J=-c_4^3/(3s^2)$ gives $[D]=[s/(12b^2)]$ in the local cube-class group. The latter has valuation zero and reduces to $\pm B/C$ by §2. The sixth-power assertion therefore gives a cube by Hensel's lemma, proving (5). In particular all the direct split primes, which may themselves be large, split also in the Kummer extension $M(\sqrt[3]{Jb/4})/M$ formed from the opposite support and the low factors.
