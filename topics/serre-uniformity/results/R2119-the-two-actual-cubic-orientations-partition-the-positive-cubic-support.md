# The two actual cubic orientations partition the surviving positive cubic support

**Status: proved.** Session Astra-serre-272e3495-20261206.

Let $E/\mathbf Q$ be non-CM with rational model invariants $c_4,c_6,\Delta$ and $J=j(E)$. Suppose $[\Delta]=[-3]$ and write $\Delta=-3s^2$. Put
$$
       b_0=24/s,\qquad z=c_6/(72s),\qquad J=1728(1-z^2),\qquad
       B=B_-:y^2=x^3+b_0^2 .
$$
Replacing $s$ by $-s$ or changing the rational model has no effect on the unordered tests below. Suppose all pole orders away from $2,3$ are divisible by three. Let $p>37$ be a true nonsplit-normalizer prime with rotation field $M=\mathbf Q(\sqrt{-3})$, **good for $B$**, and suppose $3\parallel(p+1)$. Write $t=(p+1)/6$ and fix $k$ with $\omega(2t)\le k$. Let
$$
           U=\prod_{q\ge5,\ v_q(J)>0,\ 3\nmid v_q(J)}q .
$$
The true dihedral projective field has a unique cyclic cubic quotient over $M$; write its field $M(\sqrt[3]b)$ with $b\in\mathbf Q^\times$ unique modulo cubes and inversion. This is the cubic quotient of the actual projective representation at $p$. In particular it ramifies at its own coefficient under the hypotheses above. We use the two rational curves
$$
             A_\pm:y^2=x^3+(b_0 b^{\pm1})^2,\qquad
          U_\pm=\prod_{q\mid U,\ 3\nmid v_q(b_0 b^{\pm1})}q .
$$

**Theorem.** The products $U_+,U_-$ are coprime and $U_+U_-=U$. For each sign independently, if
$$
               W(A_\pm)=+1\qquad\text{or}\qquad v_3N_{A_\pm}
                                      \text{ is even},                 \tag{1}
$$
then the actual prime satisfies
$$
                     p\ll_k U_\pm(1+\log\log(3U_\pm))^2.              \tag{2}
$$
The constant includes a bounded-length theorem on the field of definition of the marked neighbors. If both tests pass this gives, in particular,
$$
               p\ll_k \sqrt U\,(1+\log\log(3U))^2.                    \tag{3}
$$
If a passing orientation has $U_\pm=1$, its bound is absolute for fixed $k$, even if the other part contains arbitrarily large primes. Distinct positive cubic-contact primes can have different local orientations.

There are also tests read entirely from the original rational invariants without first identifying the global cubic quotient. At 3 the unordered classes of $b_0b$ and $b_0/b$ in $\mathbf Q_3^\times/\mathbf Q_3^{\times3}$ are exactly those of $z+1,z-1$. In particular either one which is a local cube satisfies (1). When $z\in9\mathbf Z_3$ **both** orientations satisfy (1), whence (3); if in addition $\omega(U)\le1$, then **$p\ll_k1$ independently of the size of $U$**. If $z\equiv\pm2\bmod9$ at least one orientation satisfies (1). For $v_3J=1$, $3\nmid v_2J$ and $W(B)=+1$, again at least one orientation satisfies (1), this time by the product of the two new signs. The last two cases give $p\ll_k U(1+\log\log(3U))^2$ even when $v_3N_B$ is odd and the two previously compared quadratic characters both have negative residual sign.

## 1. Three actual primary factors and individual CM orientations

Write $D$ for the projective field, $C$ for its group over $M$ and $D'=D^{C[3]}$. The group $C$ is cyclic of order $p+1=3(2t)$ with $3\nmid 2t$. Thus $D$ is the compositum of its cyclic $2t$ and cubic quotients over $M$, with intersection $M$. These statements use the full nonsplit-normalizer residual image. The cyclic cubic quotient is Kummer over $M$; complex conjugation acts inversely on its rotations and on $\mu_3$, so its radical line is fixed pointwise in $M^\times/M^{\times3}$. It has a rational generator: if $a$ is a generator, $[N_{M/\mathbf Q}a]=[a]^2$ in the cube class group. Conversely rational cube classes embed because $[M:\mathbf Q]=2$. We may therefore use the stated rational $b$, leaving only inversion and rational cubes as choices.

We need a nonzero marked projection for **each** cubic orientation, with either of two requested parities on $C_{2t}$. A rational representation with both complex embeddings of one CM eigenspace would not be enough. The requisite strengthening of [the short-sum theorem, §§1–3](R2119-large-fields-for-short-sums-of-original-neighbors-and-simultaneous-primary-support.md) allows any fixed list of nonzero coefficients in $\mathcal O_M$ acting as actual CM endomorphisms of the marked target. Here is the verification. Pass to $M$ to take the prescribed endomorphisms, at cost at most two in a Galois degree. The subvariety defined by a fixed sum of these endomorphisms with one variable value is algebraic in the same normalized curve $y^2=x^3+1$. The definable family, height bound on isogeny matrices and actual endpoint of the weakly special block are therefore exactly as in the short-sum proof. On that block, after choosing a cusp avoiding the bounded list of $p$-lines, the first nonzero logarithmic coefficient of a summand is multiplied by its fixed Eisenstein coefficient. All resulting coefficients, including the possible sixth-root phases, lie in $M$. Distinct powers across fewer than $p$ labels are linearly independent over $M$ up to the single full $\Phi_p$ relation, since $M\cap\mathbf Q(\zeta_p)=\mathbf Q$. Thus the same contradiction proves the degree lower bound for each fixed coefficient list. The bounded-torsion argument on the true field is unchanged. Taking the finite collection of lists up to any given bound using the six unit coefficients gives a threshold independent of $b,U,E$.

Let $\tau$ generate $C[3]$. For each sign apply the actual endomorphism-weighted projector
$$
          1+[\zeta_3^{\mp1}]\tau+[\zeta_3^{\mp2}]\tau^2 .
$$
It selects the eigenspace $\tau=[\zeta_3^{\pm1}]$ in the Mordell–Weil group viewed as an $M$-vector space. On the other direct factor require primitive order $2t$ by multiplying by $1-\sigma^{2t/\ell}$ for every prime $\ell\mid2t$. Alternatively sum first over the order-two subgroup of $C_{2t}$, then use the analogous differences for the quotient of order $t$. Here $\sigma$ denotes a generator of the relevant cyclic group or a chosen lift from the quotient. All the resulting labels are distinct: subsets at different primes give distinct cosets of the traced subgroup, and the independent order-three factor multiplies each of these cosets by its three different elements. The coefficients are nonzero units, with at most $6\cdot2^k$ terms. For sufficiently large $p$ the image of an actual marked neighbor under each of these operators has infinite order. Thus for either specified CM orientation both primitive order tests, on the full and half quotient respectively, are genuinely supplied by the original curve.

The rational cubic twists $A_\pm$ realize the two eigenspaces separately. Indeed over $M(\sqrt[3]b)$ scale the coordinates by $(\sqrt[3]b)^{\pm2},(\sqrt[3]b)^{\pm3}$. The associated Galois cocycles are the two opposite CM actions by $\mu_3$. Projecting first onto the selected eigenspace therefore transports it to the Mordell–Weil representation of $A_\pm$ over $D'$. Elements of the $2t$-factor act trivially on the chosen cubic radicals. This is a statement about projected vector spaces; it does not assert that a raw marked neighbor is an $A_\pm(D')$-point. Interchanging the choice of $\tau$ just exchanges $A_+$ and $A_-$. The short-sum argument supplies both.

The even tame characters of $D'$ with primitive order $t$ already lie over $L=H_p(M)^{C[2]}$. The odd primitive characters of order $2t$ transport to the full ring class field $H_p(M)$ on the quadratic twist $A_\pm^{(d)}$, using the common quadratic comparison of [the other half of the Eisenstein ring class field, §§1–2](R2119-the-other-half-of-the-eisenstein-ring-class-field-and-cancellation-of-the-positive-quartic-conductor.md). Here $d=1$ unless the original $e_2(E)=4$, when $d=-2$, since $[\Delta]=[-3]$. The comparison is on the character fields and hence applies to $A_\pm$ just as to the original Mordell target; its local root-number effect on these new curves is checked in §3.

## 2. Why the entire prime-to-six support partitions

At $p$ with $B$ good, $6\mid v_p(\Delta)$. The original $J$ has no pole there. Its potentially good reduction at $p>37$ has defect one or two, since the good-reduction defect in residue characteristic at least five is $12/\gcd(12,v_p\Delta)$ on a minimal equation. A quadratic twist gives good supersingular reduction, as the ordinary tame inertia image would not be in the nonsplit normalizer. Good supersingular projective inertia has order $p+1$; twisting by a quadratic character does not alter projective inertia. In particular the degree-three quotient ramifies at $p$ because $3\parallel(p+1)$. Equivalently $3\nmid v_p b$: over $M_p$ the prime is tame for a cubic Kummer character, and a unit radical gives an unramified or trivial extension. Thus both new curves have a genuine tame order-three CM character at $p$. It would be incorrect to infer this ramification for an arbitrary $p$ bad for $B$.

At $q\ge5$, $q\ne p$, lying in $U$, the original geometric inertia has order divisible by three; its projection to the cubic quotient is faithful on its order-three subgroup. This follows from the minimal discriminant and $v_qJ\equiv-v_q\Delta\bmod3$ and from $3\parallel(p+1)$. The rational radical $b$ therefore has $v_q b\not\equiv0\bmod3$. The same is true of $b_0=24/s$ from $\Delta=-3s^2$. Exactly one of $v_q(b_0b)$ and $v_q(b_0/b)$ vanishes modulo three. At a true pole projective inertia is trivial. The hypothesis on pole orders implies $3\mid v_q b_0$ there as well. All remaining $q\ge5$ away from $p$ have $3\mid v_q b_0$ and no geometric cubic inertia, hence $3\mid v_q b$. These assertions concern inertia, not unramified Frobenius, so they do not require radicals to be local cubes at every good prime. It follows that
$$
       U_+U_-=U,\qquad (U_+,U_-)=1,\qquad
       \sqrt{N_{A_\pm}/p^2}\asymp U_\pm .                              \tag{5}
$$
A square Mordell coefficient with its square root of valuation $1$ or $2\bmod3$ at $q\ge5$ has tame defect three and conductor exponent two; valuation divisible by three gives good reduction. At $2,3$ the finitely many sextic twists give bounded conductor factors. Both quadratic comparison twists in §1 have the same prime-to-six conductor factors as $A_\pm$.

## 3. The correct good sign after removing the bad coefficient prime

For primitive ring class characters $\eta$ of order $t$ on the half field or order $2t$ on the full field, the inertia character at $p$ has that entire order. The ring class group is generated by local units because $M$ has class number one. Both orders exceed three for $p>37$ and are prime to three. Thus neither $\phi_{A_\pm,p}\eta_p$ nor the version with the quadratic comparison can have tame cancellation; its conductor exponent is exactly one. The conductors of the theta newforms are consequently $(N_{A_\pm}/p^2)p^2$ or the same expression for their quadratic twists. In the primitive orbital means the scale **before the factor $p$** is $\sqrt{N_{A_\pm}/p^2}$, not $\sqrt{N_{A_\pm}}$. All artificially included smaller-order labels keep the same smoothing and the same omitted ideals; no conclusion about their local conductor is needed.

The local root-number ratio is the one for equal conductor exponents (both one). In the notation of the full-ring formula it equals $e^{\,1+v_3 N}$ relative to the global root number of the twist being used, where $e=\eta_p(\sqrt{-3})$ is $+1$ for the even half and $-1$ for the odd half. Indeed the inert local sign gives $(-1)^{1-1}e^{-1}$ and the prime above three contributes $e^{v_3N}$, with cancellation at the remaining primes. The even sign is $W(A_\pm)$.

The rational quadratic comparison has no effect on $W(A_\pm)$ or on $v_3N_{A_\pm}$ here. The only nontrivial possibility is $d=-2$ when $e_2(E)=4$. In that case the original cubic quotient is unramified at 2 and $3\mid v_2 b$; also $6\mid v_2\Delta$ by the order-four good-reduction extension and the even discriminant valuation. Thus $3\mid v_2(b_0b^{\pm1})$. The dyadic sextic coefficient is a square of valuation $0\bmod6$; the $-2$ twist changes this to $3\bmod6$, with odd unit $3\bmod4$. Both local root numbers are minus one by Várilly-Alvarado, Lemma 4.1. At 3, $-2$ is a square, and at every $q\ge5$ the twist is unramified and the conductor exponent is even. This proves the assertion. The odd sign is therefore $(-1)^{1+v_3N_{A_\pm}}W(A_\pm)$. If either inequality in (1) holds, at least one of the two tested families has positive sign.

Now use [the primitive ring class mean with the own-prime conductor removed](R2119-removing-the-own-prime-conductor-from-primitive-residual-averages.md), with the coefficient prime deleted from $N$ as above. One has $3\nmid2t$, so all primitive characters of the selected quotient are in one coefficient orbit over $M$. A positive mean for this orbit yields vanishing of its Mordell–Weil rank by the weight-two rank-zero theorem and the CM self-twist. This contradicts the corresponding nonzero projection **for the same CM orientation** from §1. The effective analytic threshold is $p\gg_k\sqrt{N'}(1+\log\log(3N'))^2$ with $N'=N_{A_\pm}/p^2$ or the analogous number for its quadratic twist. Applying (5), then absorbing the uniform short-sum threshold, gives (2). If both signs pass, taking the smaller of the two bounds gives (3). The local order at $p$, and the removal of that prime from the arithmetic scale, are needed for either statement to restrict the original prime.

## 4. Original tests at three and two

At three the geometric inertia over $M_3$ still lies in a Cartan and is cyclic. Its three-primary part acts faithfully on the original $E[2]$: at residue characteristic three the Tate module at two records the finite geometric action, and an order-three element cannot lie in the pro-two congruence kernel. The same part acts faithfully in the actual cubic quotient of $E[p]$ by $3\parallel(p+1)$. These two local cubic characters therefore agree on inertia up to inversion. If both are unramified the following argument still applies. Cardano gives the local cubic two-division extension over $M_3$ as generated by the cube root of $c_6+72s$ (the removed factor $1728$ is a rational cube). Indeed the two radicands have product $c_4^3$, and $\sqrt{c_6^2-c_4^3}=72s$. This also allows the trivial local extension.

An unramified cubic character of $M_3$ arising from a rational Kummer radical must be trivial. A rational noncube gives the splitting field of $X^3-a$ with nonabelian group $S_3$ over $\mathbf Q_3$, whereas the unramified cubic extension of $M_3$ is the compositum of $M_3$ with the rational unramified cubic and is abelian over $\mathbf Q_3$. Consequently the two local characters just compared agree or are inverse on the **whole** local group: divide them after matching their inertia, and apply this observation to their rational quotient radical. Hence the unordered rational cubic classes of $b^{\pm1}$ at 3 are the classes of $c_6\pm72s$. Multiplying by $24/s$ and using $24\cdot72=1728=12^3$ gives
$$
       \big\{[b_0b],[b_0/b]\big\}_{3}
                   =\big\{[z+1],[z-1]\big\}_{3}.                     \tag{6}
$$
Here $[\ ]_3$ means a class modulo $\mathbf Q_3^{\times3}$. Rational classes embed into the corresponding classes over $M_3$ by the norm since $[M_3:\mathbf Q_3]=2$. For a local cube $a$, the curve $y^2=x^3+a^2$ is locally isomorphic to $y^2=x^3+1$, whose conductor at 3 has exponent two (a shift $x=X-1$ gives type III, minimal discriminant valuation three). This suffices for the tests in the statement. In particular every unit congruent to $\pm1\bmod9$ is a local cube. If $z\in9\mathbf Z_3$, both $z\pm1$ are cubes; for $z\equiv\pm2\bmod9$, one is. The former gives a bound independent of an unbounded single prime $U$, with no assertion that such inputs realize any unbounded original coefficient.

The following explicit product of signs yields further tests. For $l=2,3$ put $w_l(a)=W_l(y^2=x^3+a^2)$. With
$$
 D_2=\begin{cases}
       +1,&3\nmid v_2J,\\
       -1,&3\mid v_2J ,
     \end{cases}
 \qquad D_3=w_3(b_0)w_3(z+1)w_3(z-1)
$$
one has
$$
              W(A_+)W(A_-)=-W(B)\,D_2 D_3 .                          \tag{7}
$$
To verify the dyadic factor, the original cubic inertia is nontrivial at two exactly when $3\nmid v_2J$. This is the away-from-three local criterion, including 2, in [the actual Eisenstein cubic angles, §1](R2119-counting-the-actual-eisenstein-cubic-angles-and-testing-the-remaining-quartic-part.md). At 2 rational units are cubes; a ramified rational radical has valuation prime to three. If $3\nmid v_2J$, both $v_2 b$ and $v_2 b_0$ are nonzero modulo three, and the three numbers $v_2(b_0b),v_2(b_0/b),v_2 b_0$ range over all three residue classes. The corresponding signs for squared coefficients are $-1,-1,+1$ in the order $0,1,2$, of product $+1$. If $3\mid v_2J$, then $3\mid v_2 b_0$ and $3\mid v_2 b$; all three signs are minus one. The factor at 3 follows directly from (6). Outside $2,3,p$, a prime $q\mid U$ appears as tame order three at one new curve and at $B$ with the same local sign $(-3/q)$, so the product of the three local signs is one. At $p$ both new curves have the same tame order-three sign and $B$ is good. The product of the three archimedean signs is minus one. This proves (7). The local sign formulas used here are [Várilly-Alvarado, Lemma 4.1 and Proposition 4.4](https://msp.org/ant/2011/5-5/ant-v5-n5-p04-s.pdf#page=11).

In particular for $W(B)=+1$ and $D_2=D_3$ the two new global signs are opposite. The positively signed curve passes (1) independently of the conductors at three. When $v_3J=1$, the identity $J=1728(1-z^2)$ gives $v_3 z=-1$ and hence $v_3(z\pm1)=-1$. Also $v_3 b_0\equiv-1\bmod3$ because $[b_0]^2=[(z+1)(z-1)]$ by (6). All three signed coefficients here are squares of numbers of valuation $2\bmod3$, giving $w_3=+1$ in every case by the same local formula. Thus $D_3=+1$ and $3\nmid v_2J$ gives $D_2=+1$, proving the stated consequence. A product identity with opposite signs forces one test, not two. It does not by itself permit replacing $U$ by $\sqrt U$ in this case.

This theorem does not identify the original cubic quotient globally with the original two-division field. Local inversion can change between different contact primes. The partition, the local unordered identity (6), and the separate projectors of §1 are what make the two bounds apply to the actual original representations. The $9\mid p+1$ branch need not split off the cubic quotient as a direct factor and is not included.