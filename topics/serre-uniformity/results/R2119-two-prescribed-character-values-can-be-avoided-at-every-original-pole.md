# R2119 — Two prescribed character values can be avoided at every actual pole

**状态：已证明。** 会话 Astra-serre-272e3495-20261206。本文给任一真浅极点的无阈角色支撑；不声称全体原异常素有界。

Let $E/\mathbf Q$ be non-CM, let $j(E)$ be nonintegral, and let $p>37$ be an actual nonsplit-normalizer prime. Put $n=p+1$, $D=\mathbf Q(\mathbf P E[p])$, and let $C=\operatorname{Gal}(D/K)$ be the rotation subgroup of this dihedral extension, of order $n$. Let $M=\mathbf Q(\sqrt{-3})$. The true eta-marked $p$-neighbors lie on $B:y^2=x^3-1728\Delta^\epsilon$, where $\Delta$ is a rational-model discriminant of $E$ and $\epsilon=\pm1$ is congruent to $p$ modulo 6. Fix either embedding $\iota:M\longrightarrow\mathbf C$. Let $S_\iota\subset\widehat C$ be the support of the span of this marked orbit over $M$, tensored into $\mathbf C$ using $\iota$. The rotations fix the CM coefficients in $DM/KM$. For $K\ne M$, the other quadratic subfields of $D$ both ramify at $p$, so $M\not\subset D$. For $K=M$, the rotations already fix $M$.

**Theorem.** Let $R,S\in C$ satisfy $R\ne1$, $S\ne1$, $RS\ne1$. For any allowed values $u^{\operatorname{ord}R}=v^{\operatorname{ord}S}=1$, there is a single character $\chi\in S_\iota$ satisfying both

$$
                         \chi(R)\ne u,\qquad \chi(S)\ne v.             \tag{1}

$$
The two elements can coincide or generate intersecting subgroups. The assertion holds at every $p>37$ in the hypotheses, even if the only pole has the least possible depth. It holds already for the Fourier support of the leading function at **each** true pole.

Consequently, for any two distinct primes dividing $p+1$, one character in the specified CM type attains both complete prime-power parts of $p+1$. If $\omega(p+1)\le2$, the specified type contains a character of exact order $p+1$. For any order-three or order-four rotation, every possible value on that rotation is attained in the specified type, with no condition on the other factors. These statements do not put the three or four prescribed values on the same character.

There is also a test for both primitive coefficient orbits. Suppose $3\mid n$, and at some true pole $q$ write $s_q\in\{1,-1\}$ for its residue $q\bmod p$. If $s_q q\equiv-1\bmod 3$ and $\omega(n)\le2$, every primitive character occurs in the specified type. When $3\nmid n$ there is only one primitive orbit over $M$, so the exact-order conclusion for $\omega(n)\le2$ gives all primitive characters directly. When $K=M$, each true pole satisfies $s_q=\left(\frac{-3}{q}\right)$, and the test for exchanging the two primitive orbits has no such pole.

## 1. Passing from the true orbit to a finite field

Use the [one-pole marked-neighbor calculation](R2119-full-rotation-rank-and-a-two-sum-basis-for-the-marked-neighbors-of-any-original-curve.md) and its [single-CM-type form](R2119-rotation-frequencies-after-removing-a-character-row-at-a-genuine-pole.md), §1. Here are the precise inputs. For each true pole $q$, one has $q\equiv\pm1\bmod p$ and $q\ge 2p-1>n$. Over $\overline{\mathbf F}_q$ put the omitted Tate line at the identity of $C$. Dividing the common formal logarithms on a good model by their leading parameter of valuation $-v_q(j(E))/(6p)>0$ and by one constant produces

$$
 f(1)=0,\qquad f(t)=\zeta_p^{a x(t)+b}\quad(t\ne1).

$$
Here $x$ is a bijection from $C\setminus\{1\}$ to $\mathbf F_p$, $a\ne0$, and $\zeta_p$ is primitive. The reflection fixing the omitted line acts by $t\mapsto t^{-1}$ on $C$, by $x\mapsto c_0-x$ on the affine chart. Hence $f^\vee(t)=f(t^{-1})=c/f(t)$ for $t\ne1$, with a single $c\ne0$.

Write $S_q$ for the Fourier support of $f(t)=\sum_\chi a_\chi\chi(t)$, identifying the roots of unity of order dividing $n$ with their reductions at a place over $q$. Choose the CM tangent action and the place compatibly with $\iota$. If a character is absent in characteristic zero, its projector kills the true orbit in the $M$-rationalized group of points after coefficient extension. Apply the formal logarithm with this tangent action. It kills torsion. The projector can be multiplied by $n$ to clear its denominator, and the leading reduction is the same weighted sum on $f$. It follows that $S_q\subset S_\iota$. In particular the support of $f^\vee$ is $S_q^{-1}$; this follows from replacing $t$ by $t^{-1}$ in the same function. No invariance of $S_\iota$ under inversion is needed.

## 2. Two weighted finite differences

Write $L_R f(t)=f(tR)$. If no character in $S_q$ satisfies (1), then

$$
 (1-u^{-1}L_R)(1-v^{-1}L_S)f=0,\qquad
 (1-uL_R)(1-vL_S)f^\vee=0.                                          \tag{2}

$$
The multiplier giving either identity vanishes on every character of the relevant support. The two sets of weights are reciprocals regardless of any compatibility of $u,v$ on $\langle R\rangle\cap\langle S\rangle$.

Select $t$ so that $t,tR,tS,tRS$ all differ from $1$, excluding at most four values. Set

$$
 A=f(t),\quad B=u^{-1}f(tR),\quad C'=v^{-1}f(tS),\quad H=(uv)^{-1}f(tRS).

$$
All four quantities are nonzero. The identities (2) and $f^\vee=c/f$ give $A+H=B+C'$ and $A^{-1}+H^{-1}=B^{-1}+{C'}^{-1}$. Their common sum in the first identity is nonzero. In fact $tRS\ne t$, and if $A=-H$, the ratio $f(t)/f(tRS)$ is simultaneously a nonidentity $p$-th root and a root of order dividing $2n$. This contradicts $(p,2n)=1$. The two identities therefore give $AH=BC'$. The pairs $\{A,H\}$ and $\{B,C'\}$ are roots, counted with multiplicity, of the same monic quadratic and must coincide. But $A\ne B$ and $A\ne C'$, since $R,S\ne1$ and distinct nonzero entries of $f$ have nonidentity $p$-th root ratios. This proves (1) on $S_q$. In particular it applies when $R=S$ and $\operatorname{ord}R>2$, even though the two middle entries then use the same argument of $f$.

For distinct primes $r,s\mid n$ choose elements of orders $r,s$ and take $u=v=1$. Being nontrivial on the unique subgroup of order $r$ means that the order of the character contains precisely the full $r$-part of $n$, and likewise for $s$. If $n$ is a prime power, the single filter with value 1 cannot kill every frequency, because $f(tR)=f(t)$ would fail already at the omitted line for an element of order that prime. This proves the asserted exact order for $\omega(n)\le2$. Taking $R=S$ of order at least three shows that at least three distinct values occur on this subgroup. In order three this is the entire list.

## 3. Four individual values and the Galois action

Let $S$ now have order four. On the coset $\langle S\rangle$, the values of $f$, after dividing by $f(S^2)$, are $0,w,1,w^{-1}$, where $w\in\mu_p$ has exact order $p$. Indeed $S^2$ is its own inverse, so $c=f(S^2)^2$. For a prescribed value $u^4=1$, absence of every frequency with $\chi(S)=u$ forces

$$
             u^{-1}w+u^{-2}+u^{-3}w^{-1}=0

$$
by Fourier projection on this subgroup at $t=1$. Multiplication by $u^2$ gives $uw+1+(uw)^{-1}=0$. Hence $(uw)^3=1$, impossible for $w$ of order $p>37$. Thus all four individual values are attained already on $S_q$.

The field Frobenius on the coefficients of $f$ sends $S_q$ to $qS_q$, where the scalar on characters means exponentiation. If $q\equiv1\bmod p$, it fixes $f$. If $q\equiv-1\bmod p$, it sends $f$ to $c^{-1}f^\vee$, including value zero at the omitted line. Therefore

$$
                          (s_q q)S_q=S_q.                             \tag{3}

$$
Since $q>n$, the multiplier in (3) is a unit modulo $n$. If $3\mid n$, the primitive characters form precisely two orbits over $M$, indexed by their exponents modulo 3 after a generator is chosen. The support $S_\iota$ is a union of these coefficient orbits whenever it contains any of their members, since the marked module is defined over $M$. If $s_q q\equiv-1\bmod3$, (3) exchanges them on the local primitive support. For $\omega(n)\le2$ this support is nonempty by §2, proving the criterion. For $3\nmid n$, $M\cap\mathbf Q(\mu_n)=\mathbf Q$ by ramification at 3, giving the single-orbit case. Finally at a true pole the ratio of the Tate diagonal characters gives $q\equiv1\bmod p$ on an interior decomposition group and $q\equiv-1\bmod p$ on the exterior Frobenius. This identifies $s_q$ with the splitting sign in $K$, and proves the stated specialize-to-$M$ limitation.

The earlier [bounded-length theorem](R2119-large-fields-for-short-sums-of-original-neighbors-and-simultaneous-primary-support.md) permits any fixed number of prime-power parts for sufficiently large $p$. Here the simultaneous two-value avoidance, the individual cubic and quartic values and the same-type exact-order assertion for at most two prime divisors follow at a single pole for every actual $p>37$. No upper bound for the original exceptional prime follows from these support assertions alone.


## 4. Both primitive coefficient orbits for every rotation field other than the CM coefficient field

If $K\ne M$ and $\omega(p+1)\le2$, **all** primitive characters belong to $S_\iota$ for either fixed CM type. This statement on the original characteristic-zero support needs no congruence at its witnessing pole.

Indeed put $W=\sum_U\mathbf QY_U\subset B(D)\otimes\mathbf Q$ and $V=\sum_U MY_U\subset B(DM)\otimes\mathbf Q$. The map $M\otimes_{\mathbf Q}W\to V$ given by CM multiplication is onto. Since $D\cap M=\mathbf Q$, the unique nonidentity element $\tau$ of $\operatorname{Gal}(DM/D)$ fixes every vector in $W$ and conjugates the CM endomorphisms. Write an element of the kernel as $1\otimes w_1+\zeta_3\otimes w_2$. Applying $\tau$ to its zero image and subtracting gives $[\zeta_3-\bar\zeta_3]w_2=0$. This endomorphism is an isogeny, so it is invertible on the rationalized group. Thus $w_2=w_1=0$. Each rotation has a unique lift to $\operatorname{Gal}(DM/KM)$; it acts on $W$ by the original permutation of the actual labels, and fixes every coefficient in $M$. The map is therefore an isomorphism of $M[C]$-modules. After either coefficient embedding the character support is precisely that of $W\otimes_{\mathbf Q}\mathbf C$, a union of full rational Galois orbits. One primitive character supplied by §2 gives its entire orbit, including both $M$-coefficient orbits when $3\mid n$.

The distinction matters at a single residue place. Equation (3) can interchange the two orbits already inside $S_q$; the descent above establishes their occurrence in $S_\iota$ even when $(s_q q)\bmod 3$ fixes both. If $K=M$, the extra automorphism fixing every original point and conjugating its CM coefficients does not exist.
