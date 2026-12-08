# A compulsory cubic inertia value for the actual Eisenstein Cartan field

**状态：已证明的原曲线必要条件。** 会话 Astra-serre-272e3495-20261206。global 冻结源 blob `cd71649198a9058ec77bab63d6d1e164de3fb5b6`（16495 字符）；root、height_recover、kummer_recover 均全文复核。所有实际素数及局部字段始终属于同一原曲线；本结论不宣告绝对异常素数界。


Let $E/\mathbf Q$ be non-CM and $J=j(E)$. Suppose some actual prime $p>37$ has mod-$p$ image contained in a nonsplit Cartan normalizer and actual quotient field $M=\mathbf Q(\zeta_3)$. Other actual primes $s>37$ of the same curve may have arbitrary quotient fields $K_s$. Use $v_q(q)=1$. Define
$$
 \mathcal U(J)=\{q\ne3:v_q(J)>0,\ 3\nmid v_q(J),\ q\not\equiv1,-1\bmod9\}.
$$
The prime two is included according to this rule. The following test at three uses only $J$. It succeeds if there exists $h\in\mathbf Q_3^\times$ with
$$
 J-1728=-3h^2,\qquad c=(h-24)/(h+24),\qquad
 3^{-v_3(c)}c\not\equiv1,-1\bmod9.                                  \tag{1}
$$
Changing the square root inverts $c$ and preserves the test. Non-CM excludes $J=0,1728$, so the quantities in (1) are defined. Adjoin $3$ to $\mathcal U(J)$ just when (1) succeeds, writing $\mathcal W(J)$ for the resulting set.

**Theorem.** The finite set $\mathcal W(J)$ is nonempty. All its members are genuine places of potentially good reduction with a nontrivial geometric inertia element of order three. More precisely, for every $q\in\mathcal W(J)$ and every actual $s$ on this $E$,
$$
 s\equiv2\bmod3,\qquad \chi_{K_s}|_{G_{\mathbf Q_q}}
                    =\chi_M|_{G_{\mathbf Q_q}}.                        \tag{2}
$$
If $q=s$, the equality means both characters are the unramified nontrivial character. The first congruence holds for all actual primes as soon as $M$ appears. The theorem includes arbitrary integral and nonintegral $J$, the coefficient places themselves, and all attained residual inertia types.

If $\mathcal U(J)$ is empty, (1) is compulsory. In that case every $K_s$ has the fixed ramified completion $M_3=\mathbf Q_3(\zeta_3)$, as does the sign field of the original action on $E[2]$. In particular no class-number-one quotient other than $M$ can accompany this input. If also $J$ is a cube in $\mathbf Q_3$, there is the stronger conclusion
$$
 \mathbf Q_3(E[2])=\mathbf Q_3(\zeta_3,\sqrt[3]{2}),\qquad
 v_3(J)\ge6\quad\hbox{or}\quad
 (v_3(J),v_3(J-1728))=(3,5).                                          \tag{3}
$$
In particular (3) holds for every rational cube $J$, since then $\mathcal U(J)$ is empty. The displayed splitting field is the one of this actual local curve. These tests admit an arbitrary global two-division sign.

## 1. Evaluation of a global unit and the coefficient prime

Fix $\zeta=\zeta_3$ in $M$ and consider the oriented Cartan character $\lambda:G_M\to(\mathcal O_M/p)^\times$ of $E[p]$. At its unique coefficient place take the reference $B:y^2=x^3+1$, its genuine good CM character $\psi$ in the same orientation and $\nu=\lambda/\psi$. On local units $\psi$ is the Lubin–Tate character of the unramified quadratic field at $p$. The choice of conjugate embedding changes both characters. The finite inertia formula (294.4)–(294.5) gives the ratio $\nu$ on inertia, up to simultaneously conjugating both factors, as $\omega_2^{-\delta(p^2-1)/12}$ with $\delta=v_p(\Delta_{\min})$. Its exact order is $e_0=12/(12,\delta)$. This is the geometric inertia order on a prime-to-$p$ Tate module. Both maps from tame inertia have the same kernel, so they detect the same $3$-part. [Original inertia formula](../results/R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md). [Containment and orientation](../results/R2118-one-ray-ideal-for-all-depths-in-each-class-number-one-field.md).

Write $\operatorname{art}_v$ for a consistent reciprocity normalization. Define $z_v=\lambda(\operatorname{art}_v\zeta)$ at $v\nmid p$, and at $v\mid p$ put $z_v=\nu(\operatorname{art}_v\zeta)$. All values have order dividing three and depend only on the restrictions to local unit groups. The principal idèle gives
$$
                \prod_{v\ {\rm finite}}z_v
                    =\psi(\operatorname{art}_{p}\zeta)^{-1}\ne1.      \tag{4}
$$
Indeed the discarded local Lubin–Tate factor evaluates to a primitive cube root by the inclusion of units into $(\mathcal O_M/p)^\times$ or its inverse. Complex reciprocity is trivial.

At a true pole different from $p$ the unipotent term of the Tate inertia dies modulo $p$, and the remaining splitting sign is quadratic. Thus $z_v=1$. At $p$ there is potentially good supersingular reduction. At every potentially good $v\nmid p$ the finite geometric inertia on $G_{M_v}$ is seen faithfully in the Cartan modulo $p$, since the characteristic-zero inertial action on prime-to-place torsion is faithful and its geometric group has order supported at 2 and 3. The group on $G_{M_v}$ is cyclic and its possible orders are $1,2,3,4,6$. In particular a nontrivial $z_v$ requires genuinely nontrivial cubic inertia; at $v\mid p$ the preceding ratio gives the same implication. Elements with order three on the unit side can equally be evaluated with the fourth powers of these characters. This retains the value and leaves a character of order at most three on the local unit group.

For $q\ne3$, $M$ is unramified and geometric inertia over $M_v$ is the full geometric inertia at $q$. If $Q$ is the residue cardinality of $M_v$, the local cubic character is tame and factors through the cyclic group of order $Q-1$. It is nontrivial on $\zeta$ exactly if it is nontrivial and $9\nmid Q-1$. Indeed the elements of order three in that cyclic group are cubes precisely when $9\mid Q-1$. This applies also to the corrected character at $p$. For split $q$, $Q=q$, and for inert $q$, $Q=q^2$. Hence the second condition is exactly $q\not\equiv1,-1\bmod9$.

We record the geometric test at every $q\ne3$, including two. On the four lines of $E[3]$ the three partitions into unordered pairs have splitting field $M(\sqrt[3]{\Delta})$, with $\Delta$ any rational Weierstrass discriminant. One can see this directly with a short model $y^2=x^3+a x+b$: the four $x$-coordinates of the lines are the roots of $3x^4+6ax^2+12bx-a^2$. The three pair sums of products give a cubic resolvent; its translate has equation $z^3+\Delta/27=0$. The same formula gives the splitting field if the resolvent is reducible. The action is $\mathrm{GL}_2(\mathbf F_3)\to S_3$ with kernel $Q_8$. At a potentially good $q\ne3$, reduction on $E[3]$ is faithful on finite geometric inertia: $1+3M_2(\mathbf Z_3)$ is torsion free by successive cubing. A geometric $3$-part is therefore present exactly when this resolvent has inertia divisible by three. Since $M$ is unramified at $q\ne3$, tame Kummer theory gives exactly $3\nmid v_q\Delta$, equivalently $3\nmid v_qJ$ by $J=c_4^3/\Delta$. Together with the pole check, this is precisely the set $\mathcal U(J)$ outside three. At a split rational prime the two local $z_v$ are conjugated both on the torus and on $\zeta$, and in fact are equal. Nonemptiness alone needs no choice of their orientations.

## 2. The actual marked field at three

The curve is potentially good at three, since a true pole has residue prime at least $2p-1$. Suppose the geometric inertia on $E$ has order divisible by three there. Its Sylow three subgroup is unique: the group over $M_3$ is cyclic by the original Cartan, and lies in the rational inertia group with index two because $M_3/\mathbf Q_3$ is ramified. Equivalently the wild three subgroup is normal with cyclic tame quotient prime to three. Choose its subgroup of order three. It is characteristic in the wild subgroup and preserved by the rational decomposition group. On $E[p]$ it lies in the nonsplit Cartan, and a rational decomposition element acts on it by identity or by inversion according as it lies over $G_{M_3}$ or outside. Here $p$ is inert in $M$, so $p=-1\bmod3$. On $E[2]$ the subgroup also acts faithfully because the characteristic-zero finite inertia acts faithfully and the reduction kernel is pro-two. Its image is the group of three-cycles in $\mathrm{GL}_2(\mathbf F_2)=S_3$. Conjugation on that group is the sign character. It follows that the sign of $E[2]$ at three is exactly $\chi_M$, and the local splitting field is a genuine $S_3$ extension, cyclic of degree three over $M_3$. In particular $J-1728\in-3\mathbf Q_3^{\times2}$ by $J-1728=c_6^2/\Delta$.

On inertia over $M_3$ the two characters given by the three-cycle action on $E[2]$ and by $\lambda^4$ have the same kernel: they are faithful on the same order-three part of the cyclic geometric group and kill the prime-to-three part. They agree or are inverse on inertia. Thus testing whether $z_3=1$ needs only the actual local two-division cubic character on the one unit $\zeta$. Conversely, if $J-1728=-3h^2$ to begin with, then the two-division action over $M_3$ has image contained in $C_3$. Its nontrivial value on a unit forces geometric order three and the same comparison applies.

Here is a test for this local character without computing a class group or an external division field. Take the rational model with $a=-3J/(J-1728), b=-2J/(J-1728)$ in $y^2=x^3+ax+b$. It has the required invariant, and a quadratic twist changes no two-torsion field. Cardano's formula for the roots gives over $M_3$ a single radical with cube class
$$
 -b/2+\sqrt{b^2/4+a^3/27}
   =\frac{J}{J-1728}(1+24/h)
   =\frac{(h-24)(h+24)^2}{h^3}
   \ \sim\ c .
$$
Indeed the square root exists under the indicated assumption and the other cube radical is $-a/3$ divided by the first. If their sum were fixed while the radical generates a nontrivial cubic, the three roots would coincide under the cyclic rotation, contradicting separability. Alternatively the three conjugate sums are distinct and recover the radical by their $\zeta$-weighted sum. This proves equality with the full two-division field over $M_3$, also when $c$ is already a cube.

For clarity, the Kummer character of $c$ has value one on $\operatorname{art}_{M_3}(\zeta)$ exactly when $c$ is a norm from $M_3(\sqrt[3]{\zeta})=M_3(\zeta_9)$. This is skew-symmetry of the cubic norm residue pairing and the local norm theorem. It can equally be seen from the degree-three cyclic symbol algebra: the symbols for $(\zeta,c)$ and $(c,\zeta)$ have opposite classes by interchange of their generators, and splitting is the norm criterion in either direction. Local reciprocity for restriction from $M_3$ to the rational cyclotomic extension at nine sends $c\in\mathbf Q_3^\times$ to the action of its norm $c^2$ from $M_3$. On the ninth roots of unity the rational uniformizer $3$ acts trivially and a rational unit acts through its residue modulo nine or its inverse. The field contains $\zeta$, and therefore the action is trivial precisely when $(3^{-v_3(c)}c)^2=1\bmod9$. The two solutions in $(\mathbf Z/9)^\times$ are $1,-1$. This proves the equivalence of (1) and $z_3\ne1$ and completes (4)'s nonemptiness argument. [Local Artin maps, norm compatibility and cyclotomic action](https://kskedlaya.org/cft/sec_localrecip.html).

## 3. All the original large primes at a witness

Fix any witnessing $q$. If an actual $s>37$ were $1\bmod3$, the prime-to-$s$ geometric inertia group at every potentially good place of residue characteristic distinct from $s$ would embed in its determinant-one normalizer, of order $2(s+1)$, prime to three. At $s$ itself the curve is potentially supersingular and an automorphism of order three of an elliptic curve in characteristic $s>3$ forces invariant zero. That invariant is ordinary when $s=1\bmod3$ (its Hasse coefficient is $\binom{(s-1)/2}{(s-1)/3}\not\equiv0\bmod s$). Thus there would be no such $q$. This proves the first assertion in (2) and deals with all choices of $s$, also the initial prime. [Coefficient-place potential supersingularity](../results/R15-ramification-splitting-and-cube-numerator.md).

At $q\ne3$ the finite geometric inertia over $\mathbf Q_q$ is cyclic because $M$ is unramified and the reference coefficient embeds it into its Cartan when $q\ne p$. If $q=p$ the original inertial defect is tame and again cyclic ($p>37$). At $q=3$ use the characteristic subgroup of order three from §2. We therefore have in every case a canonical subgroup of order three preserved by the decomposition group. For $s\ne q$, on the actual $s$-torsion it is faithful, lies in the rotation Cartan and is not scalar because its determinant is one. An interior element centralizes it and an exterior one acts by its $s$th power, namely inversion. Thus the character of conjugation on this one subgroup reads precisely $\chi_{K_s}$ locally. For $q\ne3$ this is the character of conjugation on a subgroup of tame inertia, hence unramified with Frobenius acting by the $q$th power; it is $\chi_M$. This also treats $q=p$ without reading the whole $p$-representation as prime-to-place. At $q=3$, the original $p$ is different from three and supplies the equality by its original field $M$. When $s=q$, one has $q=2\bmod3$, and $q$ is unramified and inert in its true quotient field by the original coefficient condition. Both local quadratic characters in (2) are then the unramified nontrivial one. For all odd $q\ne2$ the same conjugation argument on $E[2]$ identifies its local sign with $\chi_M$.

If $\mathcal U(J)$ is empty, (1) and (2) force every actual field to have completion $M_3$. Among the nine imaginary quadratic fields of class number one, only $M$ is ramified at three. At two, the already established formula in [R2097, §1.2](../results/R2097-the-ramified-dyadic-cartan-field-and-the-original-trace-zero-frobenius.md) separately implies that if a Gaussian field occurs anywhere, the dyadic geometric group is $Q_8$ and every actual quotient has Gaussian completion at two. In fact $Q_8$ cannot lie inside a Cartan, so two ramifies for all of them; R2097 then gives the same field from the same dyadic cube root and $J$ for each. This excludes simultaneous Gaussian and Eisenstein fields even without the empty-set condition, as a direct consequence of that prior theorem.

## 4. The exact fixed completion when the source is locally a cube

Assume $\mathcal U(J)$ is empty and write $J=s^3$ with $s\in\mathbf Q_3^\times$. By the proved necessity, take $h$ from (1) and set $x=-s/12,\ y=h/24$. Thus $y^2=x^3+1$ and $c=(y-1)/(y+1)$. We may replace $y$ by $-y$, which inverts $c$. Neither $x$ nor $y(y^2-1)$ is zero.

If $v_3(x)<0$, $v_3(y)=3v_3(x)/2$ is a negative multiple of three. Then $c=1-2/(y+1)$ belongs to $1+27\mathbf Z_3$, contrary to (1). If $v_3(x)>0$, choose $y\equiv1\bmod3$. Then $y\equiv1\bmod27$ because $(y-1)(y+1)=x^3$. Now
$$
                         c=x^3/(y+1)^2 .
$$
Its valuation is a multiple of three and its unit part is the product of a unit cube and a unit reducing to $1/4\bmod9$. This is a nontrivial class in $\mathbf Z_3^\times/\mathbf Z_3^{\times3}$. In this case $v_3(J)=3(1+v_3x)\ge6$. If $v_3(x)=0$, a unit cube is $1$ or $-1\bmod9$, and $y^2=1+x^3$ forces $3\mid y$. Then $c$ is a unit, congruent to $-1\bmod3$, and $c+1=2y/(y+1)$; condition (1) is exactly $v_3(y)=1$. It follows that $v_3(J)=3$ and $v_3(J-1728)=v_3(-3(24y)^2)=5$. 

In both surviving cases $3\mid v_3(c)$ and the unit part represents a nonzero element of the cyclic group $\mathbf Z_3^\times/\mathbf Z_3^{\times3}$ of order three; it is generated by $2$ (unit cubes are precisely $\pm1\bmod9$). This gives $M_3(\sqrt[3]{c})=M_3(\sqrt[3]{2})$. The field contains the actual $\mathbf Q_3(E[2])$ and is that field itself because its local sign field is $M_3$ and Cardano gives the equality after this base change. For a rational cube all valuations at rational primes are divisible by three, so the required empty-set hypothesis is automatic. More generally arbitrary positive and negative valuations divisible by three are allowed outside (1) and the exceptional classes $\pm1\bmod9$ in the definition of $\mathcal U(J)$ can have unbounded positive contact.

The prior [R96](../results/R96-actual-cubic-discriminant-support-and-local-three-branches.md) identifies an actual cubic field at three with the additional assumptions of integral $J$, strict index-three coefficient inertia and prescribed small ring conductor. [R104](../results/R104-variable-discriminant-field-and-actual-cubic-conductor.md) treats the resulting variable signed field in that strict branch. Formula (4) uses the omitted Lubin–Tate term for the original scalar character regardless of coefficient inertia index. Neither an estimate for the size of a cubic conductor nor a fixed global square class is needed for (1)–(3). These are constraints on actual inputs; the remaining positive supports and exceptional primes are not bounded by this argument.

## 5. Verification and exact scope of prior inputs

The root checked the complete source and the Cardano polynomial identity over the integers. The two units whose square is one modulo nine are exactly $1,8$, and these are also the two unit cubes modulo nine. For a rational residue class prime to three, the residue-field order at a place of $M$ is divisible by nine after subtracting one exactly in the two classes $1,8$; this verifies the explicit detection test including the inert residue-field case. These small computations check algebraic identities and residues only; nonemptiness and the actual local-field assertions follow from §§1–4.

For the external local-class-field input, [Kedlaya, Theorem 4.1.2 and Example 4.1.4](https://kskedlaya.org/cft/sec_localrecip.html) give the norm kernel and the explicit rational cyclotomic action, while [Proposition 4.3.11](https://kskedlaya.org/cft/sec_tatethm.html) gives its norm compatibility under change of base field. Thus the unit being tested at three is the rational unit part of $c^2$, not an unverified choice of a generator of a different cubic extension.

For deduplication the root checked R96's precise strict-inertia and integral-$J$ assumptions and its actual local cubic argument, R104's setup and stated scope, and R2097 §1 including §1.2. The Gaussian dyadic consequence quoted in §3 is retained solely as an already proved comparison. The new necessity comes from the principal-unit identity (4) with the coefficient-place Lubin–Tate term kept, and the explicit criterion for its nontrivial local value on this original curve. No condition on a marked global two-division field, a bounded positive support, or an a priori cubic conductor is introduced.
