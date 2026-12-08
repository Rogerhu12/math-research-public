# R57 twenty-fifth supplement — signed reciprocity at the weak inert primes

**Proved implications for the original usual groups.** A nonzero first digit of the original genus period on four weak inert division primes forces both original usual primary groups to vanish. Under an actual $p$-power Hecke input, §7 proves the corresponding full-precision annihilator and exponent bound. No such period has been produced for infinitely many study primes.

Put $E:y^2=x^3-x$, $K=\mathbf Q(i)$, $k=\mathbf Q(\sqrt{-30003})$, $\delta_+=\chi_{137}$ and $\delta_-=\chi_{-219}$. Thus $\delta_+\delta_-=\chi_{k/\mathbf Q}$, and the restrictions of the two $\delta$ to $G_k$ coincide with the fixed unramified genus character $\chi$. The twists $E^{\delta_+}$ and $E^{\delta_-}$ are literally the two original curves with equations $y^2=x^3-137^2x$ and $y^2=x^3-219^2x$. Let $p$ be sufficiently large and of either splitting type in $K$, and let $\mathbf f/\mathbf F_p$ be a finite field.

Let $S$ be an even finite set of distinct primes outside $2\cdot3\cdot73\cdot137p$, each inert in both $K$ and $k$, with $q\equiv-1\bmod p$. Use the definite algebra $B_S$ of discriminant $2\prod_{q\in S}q$. At the odd division primes take maximal level; at 2 keep the original dyadic type, unramified $k_2$-torus vector and conductor-one CM marking of the [twentieth supplement](R57-twentieth-supplement-signed-genus-periods-and-usual-selmer-coranks.md). In particular the original torus, class orbit and normalized trace on any fixed old refinement are unchanged. Work on the central-trivial part. The fixed finite exclusions in $p$ cover the old degrees and stabilizers.

Suppose $\phi$ is an actual $\mathbf f$-valued function on this definite set, of the prescribed old type, such that
$$
 T_r\phi=a_r(E)\phi\qquad(r\nmid 2p\prod S).
$$
Define its original period by
$$
 \lambda(\phi)=\sum_{C\in\mathrm{Cl}(k)}\chi(C)\phi(x_C).
 \tag{1}
$$
No lifting of $\phi$ to an ordinary modular form or to a characteristic-zero eigenform is assumed.

For a prescribed division-uniformizer sign vector $\nu=(\nu_q)_{q\in S}\in\{\pm1\}^S$, suppose first that $W_q\phi=\nu_q\phi$ for each $q$. Put
$$
 S_\delta(\nu)=\{q\in S:\delta(q)=\nu_q\}.
$$
Then
$$
 \lambda(\phi)\ne0
 \quad\Longrightarrow\quad
 \ker\!\left(\mathrm{Sel}_p(E^\delta/\mathbf Q)\longrightarrow
 \bigoplus_{q\in S_\delta(\nu)} H^1_f(\mathbf Q_q,E^\delta[p])\right)=0
 \quad(\delta=\delta_+,\delta_-).
 \tag{2}
$$
Here $\mathrm{Sel}_p$ and every $H^1_f$ use the usual Kummer condition. Each group on the right is a one-dimensional $\mathbf F_p$-space. Consequently
$$
 \dim_{\mathbf F_p}\mathrm{Sel}_p(E^\delta/\mathbf Q)
       \le |S_\delta(\nu)|.
 \tag{3}
$$
For $|S|=4$, a nonzero period, even before specifying the $W_q$ signs, implies
$$
 \Sha(E_{137}/\mathbf Q)[p^\infty]
   =\Sha(E_{219}/\mathbf Q)[p^\infty]=0.
 \tag{4}
$$

The weak local groups over $k_q$ have two finite and two singular coordinates. None of them is declared zero. The proof uses the actual division sign to identify the line of the singular class and its orthogonality with one of the two rational restrictions.

## 1. Rational finite lines and the two lines after restriction

Set $V=E[p]$, and fix arithmetic Frobenius $F_q$ on $V$. Since $q$ is inert in $K$, $a_q(E)=0$ and $F_q^2=-q$ on $V$. With $q=-1$ in $\mathbf F_p$, $F_q^2=1$. Its determinant is $q=-1$, so its two eigenspaces $V^+$ and $V^-$ both have dimension one, and are distinct for odd $p$.

For either original $\delta$ the rational representation is $V\otimes\delta$, unramified at $q$. Good reduction identifies its usual finite group with unramified cohomology, namely
$$
 H^1_f(\mathbf Q_q,V\otimes\delta)
     =(V\otimes\delta)/(F_q\delta(q)-1)(V\otimes\delta).
$$
Its canonical eigenline representative lies in $V^{F_q=\delta(q)}$. The extension $k_q/\mathbf Q_q$ is unramified quadratic and $\chi|_{G_{k_q}}$ is trivial. Identify the common restricted module with $V$ using either of the two rational twists; the two choices differ by a nonzero scalar. If a rational unramified cocycle has Frobenius representative $b$ in its finite line, its restriction has value
$$
 (1+\delta(q)F_q)b=2b
 \tag{5}
$$
on $F_q^2$. Thus its finite localization over $k_q$ remains in the line $V^{F_q=\delta(q)}$ and is nonzero precisely when the rational localization is nonzero.

Use the same tame inertia generator for $k_q$ and $\mathbf Q_q$: the inertia subgroups are equal. Its normalization is fixed by its action on $q^{1/p}$ and a primitive $p$-th root of unity. Local duality pairs an unramified value $b$ and a singular value $c$ through their Weil pairing, up to the fixed nonzero convention for the local invariant map. In particular, if $b$ and $c$ are eigenvectors for $F_q$ with eigenvalues $u,v$, their Weil pairing can be nonzero only when $uv=q$, because $F_q$ acts on $\mu_p$ by $q$. It is perfect between the two distinct one-dimensional eigenspaces.

## 2. An additional weak prime and the actual quotient

Choose an additional prime $t$, again inert in $K$ and $k$, with $t=-1\bmod p$, and a sign $\nu_t$. Its selection to detect a given global class is proved in §4. Pass to the indefinite algebra of discriminant $2t\prod S$ with the same old marking. Let $J$ be the product of the Jacobians of its fine components with the canonical rational descent and principal product polarization, as in the twentieth supplement. All old projections and traces have fixed denominators prime to $p$.

Čerednik–Drinfeld uniformization at $t$ has the marked definite set as its even vertices, and an odd copy exchanged by $W_t$. On the central-trivial part $W_t^2=1$. Arithmetic Frobenius on the character and period lattices acts as $W_t$, including the sign for reversal of an oriented edge. These are precisely the graph and descent conventions in the twentieth supplement and its cited R118; the reversed-edge sign is retained.

Extend $\phi$ by zero off the even vertices and put
$$
 f=\phi+\nu_tW_t\phi,\qquad \xi=\partial^*f.
$$
On the even half the graph Laplacian is $(t+1)\phi-\nu_t T_t\phi=0$, since $a_t(E)=0$ and $t+1=0$ in $\mathbf f$; the odd half follows by $W_t$. Hence $\xi$ lies in the cycle lattice tensored with $\mathbf f$. The saturated incidence image and the edge dot product show that it is in the radical of the monodromy pairing. The gradient is nonzero: if it vanished, $f$ would be constant on each component; a power of $T_3$ that kills the fixed determinant permutation would act as a nonzero power of 4, while the actual eigenvalue $a_3(E)$ is zero. We have
$$
 W_t\xi=\nu_t\xi.
$$

Raynaud uniformization gives an inertia-invariant lift of $\xi$ to $J[p]\otimes_{\mathbf F_p}\mathbf f$. Indeed the valuations of its period coordinates are divisible by $p$ by monodromy orthogonality, and units have $p$-th roots over the maximal unramified field. Project onto $W_t=\nu_t$. In this part arithmetic Frobenius on the toric kernel is $t\nu_t=-\nu_t$, while on the quotient it is $\nu_t$. For an invariant lift $y$, therefore
$$
 j=\frac{F_t-t\nu_t}{\nu_t-t\nu_t}y
 \tag{6}
$$
is the unique invariant lift with $F_tj=\nu_tj$. Its denominator is $2\nu_t$, a unit. Thus every good Hecke operator acts on $j$ through the actual $E$ eigenvalue: the difference of two such lifts is toric with incompatible Frobenius eigenvalue. The commuting $W_q$ for $q\in S$ act as $\nu_q$ on $j$.

For sufficiently large $p$, $V$ is absolutely irreducible as a $G_{\mathbf Q}$-module at both splitting types: over an algebraic closure its two distinct CM Cartan characters are interchanged by complex conjugation. The Eichler–Shimura relation and the residual Cayley–Hamilton matrix-unit argument of the twentieth supplement now give an actual copy
$$
 V\otimes\mathbf f\ \lhook\joinrel\longrightarrow\
 J[p]\otimes\mathbf f
$$
generated by $j$, with its distinguished $F_t=\nu_t$ line mapped to $\mathbf f j$. This argument is at the residual coefficient field; it does not require that $\mathbf f=\mathbf F_p$. Evaluation in the second argument of the ambient Weil pairing gives a quotient
$$
 q_j:J[p]\otimes\mathbf f\twoheadrightarrow V\otimes\mathbf f.
 \tag{7}
$$
As in the twentieth supplement one uses the entire Jacobian in the first argument; the Weil pairing need not be nondegenerate on the embedded copy by itself. The division operators are self-adjoint on the central-trivial part, so (7) is $W_q$-equivariant with scalar $\nu_q$ on its target. Equivalently their polarization adjoints are the inverses, and $W_q^{-1}=W_q$ there.

## 3. The true genus class and its weak singular lines

Take the original conductor-one CM orbit on this indefinite curve and the original character $\chi$. The local unramified torus fixes the same even vertex at $t$; the CM points reduce to its interior. Their prime-to-$t$ adelic labels are the original $x_C$. Their old refinements have fixed prime-to-$p$ degree. A power $T_3^d$ preserving each component gives the same degree-zero correction
$$
 (-4^d)^{-1}(T_3^d-4^d)
$$
used in the twentieth supplement. It acts by one on the present Hecke column and preserves the original normalized genus reading. Let $P_\chi$ be this actual CM point sum in the quadratic twist of $J$, with the fixed prime-to-$p$ denominators cleared, and set
$$
 \kappa=(q_j)_*\operatorname{Kum}_p(P_\chi)
       \in H^1(k,V\otimes\chi\otimes\mathbf f).
 \tag{8}
$$
The graph valuation calculation is unchanged by the sign in $f$: all original CM vertices are on the even half, where $f=\phi$. If a specialized divisor is the boundary of a chain $c$, its valuation paired with $\xi$ is
$$
 \langle c,\xi\rangle=\langle\partial c,f\rangle.
$$
The degree correction contributes one. Thus the singular coefficient at $t$, evaluated on the distinguished line $j$, is exactly $\lambda(\phi)$, up to a common nonzero choice of torsion basis. In particular it is nonzero when (1) is nonzero.

At any $q\in S$, the singular value of (8) belongs to the actual line
$$
 \kappa(\tau_q)\ \in\ V^{F_q=q\nu_q}\otimes\mathbf f
                  =V^{F_q=-\nu_q}\otimes\mathbf f.
 \tag{9}
$$
Here is a direct justification, including the possible lack of a toric lift of the point over its initial local field. Over the maximal unramified extension the Raynaud period lattice is constant. Its first continuous cohomology is zero: a continuous homomorphism from a profinite group to a discrete torsion-free lattice has finite, hence zero, image. Every Jacobian point there therefore lifts to the uniformizing torus. Its Kummer inertia lies in the torus $p$-torsion. This description descends because inertia is unchanged by the unramified extension. On torus $p$-torsion, arithmetic Frobenius is $qW_q$. Applying the equivariant quotient (7) leaves only $W_q=\nu_q$, proving (9). The same assertion holds at $t$ with $\nu_t$. No assertion that the entire singular group is one-dimensional is made.

Combine (5), (9), and the Weil eigenvalue condition. For a usual rational class of twist $\delta$, the only possible pairing with (8) at $q$ has eigenvalue product
$$
 \delta(q)\,q\nu_q.
$$
It equals $q$ exactly when $\delta(q)=\nu_q$. Hence the local pairing is zero at every $q\notin S_\delta(\nu)$ without requiring the rational finite class itself to vanish. At $q\in S_\delta(\nu)$ it is zero when that usual rational localization is zero. This is the sign separation replacing the strong-prime argument.

Away from $S,t,p$ and the fixed old primes, (8) is unramified, hence usual. At the fixed old primes exclude the same finite set of study primes as in the twentieth supplement: potential good reduction over a fixed extension and the fixed reduction group show that the local invariants of the representation and its dual vanish; local Euler characteristic gives zero first cohomology. At $p$ both $J$ and $E$ have good reduction and the quadratic fields and character are unramified. The ramification index is one, so $e<p-1$. Finite-flat full faithfulness extends (7) over the unramified local valuation ring; the image of the point Kummer class is in the usual finite-flat Kummer condition of $E$. This uses Conrad, Compositio Mathematica 119 (1999), Lemma 4.1, exactly as in the twentieth supplement. It holds for both ordinary and supersingular study primes. Lang's theorem and smooth lifting identify the finite-flat condition with the usual Kummer image.

## 4. Choosing the single detecting prime

Let $0\ne x\in\mathrm{Sel}_p(E^\delta/\mathbf Q)$ vanish at all $q\in S_\delta(\nu)$. There exists an additional weak prime $t$ for which its finite localization is nonzero and for which we can take $\nu_t=\delta(t)$.

To prove this, let $F$ be the joint field of $V$, the fixed quadratic fields, and the fixed old marking field, with normal closure. At sufficiently large study primes that fixed old extension is unramified at $p$. Local CM reciprocity gives the full residual Cartan over $K$ while fixing the old field: at ordinary $p$ use the two height-one formal components at the two places of $K$; at supersingular $p$ use the height-two Lubin–Tate module over the unramified quadratic $K_p$. In particular the joint finite Galois group contains a central element acting by $-I$ on $V$ and trivially on the fixed old field. On $V\otimes\delta$ it acts by $-1$. The usual central-element cohomology argument, since 2 is invertible, gives
$$
 H^1(\operatorname{Gal}(F/\mathbf Q),V\otimes\delta)=0.
$$
Inflation–restriction makes the restriction of $x$ to $G_F$ nonzero. Its image is all of $V\otimes\delta$: it is a nonzero Galois-stable subspace and the rational representation is irreducible.

The characters of $K$, $k$, and either fixed $\delta$ are independent. Prescribe a coset inert in $K$ and $k$, with either desired value of $\delta(t)$. Its action on $V$ lies in the non-Cartan coset of the normalizer. Multiplying by the residual Cartan elements supplied above, without changing the old prescriptions, makes this action the involution of complex conjugation. Its determinant is $-1$, so its future primes satisfy $t=-1\bmod p$, and its trace is zero. These conditions are compatible at either study splitting type. A lift of this coset to the field cut out by the cocycle can then be translated by the full image of $x|_{G_F}$. Choose that translation to have nonzero image in
$$
 (V\otimes\delta)/(F_t\delta(t)-1)(V\otimes\delta).
$$
Chebotarev gives infinitely many primes with this conjugacy prescription, avoiding the finite set in use. At each of them the original finite localization is nonzero. Set $\nu_t=\delta(t)$.

The restriction (5) to $k_t$ is then nonzero in the $F_t=\nu_t$ line. The actual singular value of (8) is in the opposite line $F_t=t\nu_t$ and has coefficient $\lambda(\phi)\ne0$. Their local Tate pairing is nonzero. This part of the argument uses one residual digit. Section 7 treats a separate, actual $p$-power input; no such input is inferred by lifting this residual function.

## 5. Global duality and the four-prime conclusion

Pair $\operatorname{res}_{k/\mathbf Q}(x)$ with (8). Both modules are the original self-dual $V\otimes\chi$; the two quadratic factors cancel in the Weil pairing. At $S_\delta(\nu)$ the first class is zero. At the other primes of $S$ the eigenline computation in §3 makes the cup product zero. Outside $S,t$ the usual local conditions are mutually orthogonal, with zero cohomology at the fixed excluded places. At $t$ the preceding construction gives a nonzero local invariant. The sum of all local invariants of a global cup product is zero, a contradiction. This proves (2), and the one-dimensional rational local groups give (3).

The two original Mordell–Weil ranks are two, with the certificates cited in the parent topic and in the twentieth supplement. Thus their usual $\mathrm{Sel}_p$ groups each contain a two-dimensional Kummer subspace for the study primes in use. A nonzero period therefore forces
$$
 |S_{\delta_+}(\nu)|\ge2,\qquad |S_{\delta_-}(\nu)|\ge2.
$$
Since every $q\in S$ is inert in $k$, $\delta_+(q)\delta_-(q)=-1$. The two visible subsets are complementary. If $|S|=4$, both counts are exactly two. Equation (3) and the usual Kummer exact sequence give $\Sha(E^\delta/\mathbf Q)[p]=0$ for each original $\delta$. Any nonzero element of a $p$-primary torsion group has a nonzero multiple of order $p$; consequently both whole primary groups are zero. No parity theorem or finiteness hypothesis on other primary groups is needed.

Finally remove the prescribed division signs. The $W_q$ commute and are involutions on the central-trivial maximal division-level space. Since $p$ is odd, write
$$
 \phi=\sum_{\nu\in\{\pm1\}^S}\phi_\nu,\qquad
 \phi_\nu=2^{-|S|}\prod_{q\in S}(1+\nu_qW_q)\phi.
$$
These are actual functions of the same dyadic type with the same good Hecke system. Linearity of (1) shows that some $\lambda(\phi_\nu)$ is nonzero if $\lambda(\phi)$ is nonzero. Apply the proved assertion to that component. Its original CM marking is the same; a new test functional has not been chosen.

## 6. Application to the calibrated four-prime branch and scope

In the [twenty-second supplement](R57-twenty-second-supplement-the-actual-four-prime-quaternionic-period-normalization.md), a primitive characteristic-zero CM vector on the four-prime algebra is integral at a place with uniformizer $\varpi$ above $p$. Its division characters have $p$-power order, so its reduction is invariant under the four maximal division unit groups. All good traces reduce to those of $E$. The matching product of the vector and the ramified character is formed by actual representatives before reduction, and the character reduces to the original $\chi$. Thus its $R_k$ reduces precisely to (1), with the full original dyadic marking. If $v(R_k)=0$, the present theorem gives (4), without needing to choose a characteristic-zero simultaneous $W$ eigenvector.

Combining with the calibrated formula gives the sufficient condition
$$
 v\!\left(L_M(1,\Psi)/\Omega_E^2\right)=4/\varphi(p^a)
 \quad\Longrightarrow\quad
 \Sha(E_{137}/\mathbf Q)[p^\infty]
 =\Sha(E_{219}/\mathbf Q)[p^\infty]=0
$$
for those actual four-prime data. The equality remains unproved for infinitely many study primes. Increasing the order of a tame character to $p^a$ gives congruence modulo $\zeta_{p^a}-1$, not modulo $p^a$. A positive valuation of $R_k$, even if finite, supplies no first-digit input here.

All geometric constructions shared with the twentieth supplement are used with its actual old marking, corrected Frobenius orientation, ambient polarized quotient and conductor-one CM orbit. The new argument is the weak-prime eigenline computation and its compatibility with the detecting prime at either study type. This closes that comparison gap but leaves the original nonvanishing and both global goals open.


## 7. Actual full $p$-power input at the weak primes

There is a full-precision version provided the input itself has that precision. Let $a\ge1$, $m=p^a$, let $\mathcal O/\mathbf Z_p$ be a finite unramified extension, and put $R=\mathcal O/p^a$. Replace the residual hypothesis by an actual $R$-valued marked function $\phi$ with
$$
 T_r\phi=a_r(E)\phi\pmod {p^a},\qquad
 W_q\phi=\nu_q\phi,\qquad
 q\equiv-1\pmod {p^a}\quad(q\in S).
 \tag{10}
$$
The period (1) now lies in $R$. Suppose it is nonzero, with $v=v_p(\lambda)<a$. For each original $\delta$ define the strict group at the original precision
$$
 H_\delta=\ker\!\left[
 \mathrm{Sel}_{p^a}(E^\delta/\mathbf Q)\longrightarrow
 \bigoplus_{q\in S_\delta(\nu)}
                  H^1_f(\mathbf Q_q,E^\delta[p^a])\right].
$$
Then
$$
 p^vH_\delta=0.
 \tag{11}
$$
Equivalently $\lambda$ annihilates this group after the faithfully flat coefficient extension to $R$. The number of cyclic elementary factors of the usual $\mathrm{Sel}_{p^a}$ of order greater than $p^v$ is at most $|S_\delta(\nu)|$. In particular its usual $p^\infty$ corank is at most that number of visible primes. If $|S|=4$, both whole original primary groups are finite and have exponent at most $p^v$. The latter bound remains valid before choosing division signs, if the original, unprojected period has valuation $v$.

Here is the proof with the precision retained. Write $V_m=E[m]$. At every new $q$ the exact integral CM identity $F_q^2=-q$ gives $F_q^2=1$ on $V_m$. Its trace is zero and determinant is $q=-1$ in $\mathbf Z/m$. The idempotents $(1\pm F_q)/2$ give two free rank-one direct summands. The usual rational finite line for $E^\delta[m]$ is the $F_q=\delta(q)$ summand, and restriction to the unramified quadratic $k_q$ is multiplication by 2 on it. The latter local finite group has rank two, and its singular group also has rank two.

First assume that $\phi$ has a unit value. Choose an additional weak prime $t$ satisfying (10), with its sign specified below. The graph construction of §2 works over $R$: $(t+1)\phi-\nu_tT_t\phi=0$, the incidence image is saturated over the integers, and reduction modulo $p$ proves that its gradient is primitive. Monodromy orthogonality gives the inertia-invariant lift of full order $p^a$. Its two Frobenius eigenvalues are $\nu_t$ and $t\nu_t$, whose difference $\nu_t(1-t)$ is a unit. Formula (6) therefore applies at this precision. The full Cayley–Hamilton argument proved in the twentieth supplement applies over the unramified coefficient ring $R$, since its residue representation is absolutely irreducible and the diagonal corners and matrix units remain defined. It gives an actual free $V_m\otimes R$ copy and the ambient polarized quotient at full precision. No characteristic-zero Hecke eigenform or multiplicity-one lifting theorem is used.

The original conductor-one CM orbit and the degree correction of §3 consequently give an actual
$$
 \kappa\in H^1(k,V_m\otimes\chi\otimes R)
$$
whose singular coefficient at $t$ is $\lambda$. The normalized graph valuation identity is integral. At a member $q\in S$, the same Raynaud argument puts its singular value in the free line $F_q=q\nu_q$. Thus if $\delta(q)\ne\nu_q$, Frobenius equivariance makes the relevant Weil pairing equal to its negative: the eigenvalue product is $-q$, while the multiplier on $\mu_m$ is $q$. As $2q$ is a unit in $R$, the entire local pairing is exactly zero in $R$. It is not merely zero modulo $p$. If $\delta(q)=\nu_q$, a strict class has zero finite coordinate there. At the study places the extension of the actual quotient on $m$-torsion uses finite-flat full faithfulness for all $p$-power finite flat group schemes over $e=1<p-1$; it is the same usual Kummer comparison as in §3. Every remaining local condition is treated there at full $m$-precision, exactly as in the twentieth supplement.

Let $x\in H_\delta$ have order $p^b$, $b\ge1$. The lower torsion inclusions on global first cohomology are injective because $E^\delta(\mathbf Q)[p]=0$. The class $p^{b-1}x$ therefore has a nonzero preimage in $H^1(\mathbf Q,E^\delta[p])$. Take the full $m$-division field together with the fixed old field. Local CM reciprocity supplies its full Cartan modulo $m$ while fixing the old field, also at the inert study primes by the height-one Lubin–Tate module over the unramified quadratic $K_p$. In particular the central $-I$ argument still kills first cohomology of this finite Galois group with residual coefficients; its order is not assumed prime to $p$.

As in §4, multiply a compatible old Frobenius lift in the non-Cartan coset by this full Cartan so its action on $V_m$ is actual complex conjugation modulo $m$. This prescribes $t=-1\bmod m$, inertness in both fields and the chosen value of $\delta(t)$. The bottom nonzero class restricts with full residual image to the joint field, so a Kummer translation can make its finite coordinate at $t$ nonzero. Chebotarev supplies such a prime, avoiding the current finite set. Put $\nu_t=\delta(t)$. At $t$ the inclusion of the residual finite line into the finite $m$-line is its socle, and restriction to $k_t$ multiplies by 2. Therefore the localization of $x$ has exactly order $p^b$, with a finite coordinate of valuation $a-b$ in the $m$-line.

All global cup-product contributions now vanish except possibly at $t$, where the contribution is a unit times $p^{a-b}\lambda$. Reciprocity forces this element of $R$ to vanish. Since $v=v_p(\lambda)<a$, it gives $a-b+v\ge a$, or $b\le v$. This proves (11) when the input is primitive.

For a nonprimitive actual input let $p^h$ be the largest common divisor of all values of $\phi$. Then $h\le v<a$. Divide the function by $p^h$ and work at precision $p^{a-h}$; the eigenvalue equations and division signs descend, and the new period valuation is $v-h$. If $b\le h$ the desired inequality already holds. Otherwise project $x$ to that smaller precision. Under the canonical injection into cohomology with divisible coefficients this projection is multiplication by $p^h$, so the projected class has order $p^{b-h}$; all strict conditions persist. The primitive result gives $b-h\le v-h$, hence again $b\le v$. This keeps the annihilator at the original precision.

To obtain the elementary-factor statement, use the following elementary module argument over $R_0=\mathbf Z/p^a$. Let a finite $R_0$-module $M$ map to $R_0^k$, and suppose its kernel is killed by $p^v$, $v<a$. If more than $k$ of its cyclic factors had order greater than $p^v$, their $p^{v+1}$-torsion would contain a copy of $(\mathbf Z/p^{v+1})^{k+1}$. Its image lies in the $p^{v+1}$-torsion of $R_0^k$, which is a free module of rank $k$ over $\mathbf Z/p^{v+1}$. Lift a matrix for this map to $\mathbf Z_p$. Its kernel has a saturated, positive-rank submodule, so reduction supplies a primitive kernel vector of order $p^{v+1}$, a contradiction. Apply this with $M=\mathrm{Sel}_{p^a}$, the visible local coordinates, and (11). The $p^a$-torsion of the maximal divisible Selmer subgroup gives one factor of order $p^a$ for each unit of corank, proving the corank bound as well.

For four supports, the two visible counts are complementary and each must be at least two. Indeed the rank-two Mordell–Weil Kummer submodule is $R_0^2$. Fewer than two rows have a primitive kernel vector of order $p^a$, contradicting (11). Both counts are therefore two.

Finally $R_0^2$ splits from $\mathrm{Sel}_{p^a}$ as an $R_0$-module. One may see self-injectivity of $R_0$ directly by Baer's criterion: a homomorphism from the ideal $p^jR_0$ to $R_0$ sends $p^j$ to an element killed by $p^{a-j}$, hence to $p^jz$ for some $z\in R_0$, and extends by multiplication by $z$. Thus the quotient in the usual Kummer sequence is a direct summand:
$$
 \mathrm{Sel}_{p^a}(E^\delta/\mathbf Q)
        \simeq R_0^2\oplus\Sha(E^\delta/\mathbf Q)[p^a].
$$
The two Mordell–Weil factors already account for the maximum two factors of order greater than $p^v$. It follows that $\Sha[p^a]$ is killed by $p^v$. If the whole primary group had an element of order greater than $p^v$, an appropriate multiple would have order exactly $p^{v+1}\le p^a$, a contradiction. Hence the whole primary group is killed by $p^v$. It is cofinitely generated over $\mathbf Z_p$, being a quotient of the usual $p^\infty$-Selmer group, so this bounded-exponent group is finite. This proves the stated whole-primary exponent bound with no assumption on the other study primes.

For an unprojected actual function, apply the commuting $W_q$ idempotents over $R$. Some sign component has period valuation at most the original $v$, because the sum of all component periods is the original period. Apply the bound just proved to that component. All idempotents have unit denominator $2^{|S|}$ and preserve the original old type; no precision is lost.

This extension requires (10) as genuine data. The characteristic-zero CM characters used in the twenty-second and twenty-third supplements only give its residual case on reduction modulo their coefficient uniformizer. Their large order, and their exact analytic valuations, do not by themselves construct a function satisfying (10) for $a>1$.
