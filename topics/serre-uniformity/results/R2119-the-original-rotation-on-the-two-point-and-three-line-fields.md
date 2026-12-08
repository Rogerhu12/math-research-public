# R2119. The residual rotation angle in the actual two-point and three-line fields

Let $E/\mathbf Q$ be non-CM, $p>37$ an actual nonsplit-Cartan-normalizer prime, $k$ its quadratic field, and $J=j(E)$. We first allow $k$ to vary among imaginary quadratic fields with $\mathcal O_k^\times=\{\pm1\}$. Write $h_k=|\mathrm {Cl}(k)|$. The coefficient prime is unramified and inert in $k$. A point field $C_2$ means the field of one nonzero point of $E[2]$. A line field $C_3$ means the field of one cyclic subgroup of order three. Lemos's rational-isogeny theorem for the original exceptional input excludes rational 2- and 3-isogenies. In particular $C_2$ is cubic. The assertions below concerning a quartic field are made when the four lines form one orbit; this always holds when $J$ is not a rational cube, as proved below. Put $L_i=kC_i$. Write $b$ for the quadratic sign of the three nonzero points of $E[2]$, allowing the trivial sign. The field of $b$ is $\mathbf Q(\sqrt{J-1728})$ with the trivial case included. We use ordinary ideal class groups, and $\mathrm {Cl}(L_2/C_2)$ denotes the kernel of the ideal norm.

Here is the seven-field application. Take $k=\mathbf Q(\sqrt{-d})$ with $d=7,8,11,19,43,67,163$; $d=8$ denotes $\mathbf Q(\sqrt{-2})$. Impose the following tests only in the indicated residue classes of $p$.

* If $p\equiv2\bmod3$, assume that $3\nmid|\mathrm {Cl}(L_2/C_2)|$. Require in addition either $b\ne\chi_k$, or that the cyclic cubic $\mathbf Q(E[2])/k$ belonging to $b=\chi_k$ ramifies at a dyadic place.
* If $p\equiv3\bmod4$, assume $J\notin\mathbf Q^3$ and $|\mathrm {Cl}(L_3)|$ odd. More generally it is enough that no nontrivial unramified quadratic character of $L_3$ is the restriction of a quadratic character of $k$ which extends to $\mathbf Q$.

Under these tests there is a rational maximal-order CM curve $A$ of field $k$ with $E[p]\simeq A[p]$, except possibly when $d=163,\ p=127$ and the square of the actual comparison angle on $G_k$ is $\chi_{-3}$. If the inertia of $E$ at 3 on $G_k$ has projective geometric image of odd order (projective Tate inertia is trivial at a potential pole), this exception is excluded too. Under the stated ordinary class condition, any remaining record in this exceptional row must satisfy the exact valuation $v_3(J-1728)=3$; §6 proves this further necessity. Every successful residual comparison has the following consequence. There is a true pole, and for the same rational twist of the same $A$ one has
$$
 E[m]\simeq A[m]\quad\Longleftrightarrow\quad
 m\mid\gcd_{q:\,v_qJ<0}(-v_qJ).                                      \tag{1}
$$
All primes of this gcd are inert in $k$. Its factors above 37 are exactly the original exceptional primes, all with field $k$ and greatest level their full primary factor. The parity and small-prime clauses of the seven-field comparison apply. In particular this gives the whole conclusion for $p=5\bmod12$ using only the first test. The two class groups and the original mod-2 sign are computed from the small torsion of the input; a CM marking on that torsion is not an assumption. The comparison for $p=1\bmod12$ requires neither test and was already proved.

## 1. An oriented ray character at the original coefficient prime

Put $T=p^2-1$. Use the identification of the residual Cartan with $\mathbf F_{p^2}^\times$ giving the oriented scalar character $\lambda$ on $G_k$, and set $P_E=\lambda/\lambda^p$. Its range is the norm-one torus of size $p+1$, and conjugation outside $G_k$ sends $P_E$ to $P_E^{-1}$. Changing the Cartan embedding inverts this projective character. We give both sides of each comparison the same orientation. The notation $[\ ]_\ell$ means projection to the full Sylow $\ell$-part of a cyclic group, by the Chinese remainder idempotent (identity on that factor). In particular it does not annihilate an inertia element of order three when $9\mid p+1$.

Choose $\ell=3$ or $2$, with $\ell\nmid h_k$. The ordinary ray sequence is
$$
 \mathcal O_k^\times\longrightarrow(\mathcal O_k/p)^\times
 \longrightarrow\mathrm {Cl}_{(p)}(k)\longrightarrow\mathrm {Cl}(k)
 \longrightarrow 1 .
$$
Its $\ell$-primary part identifies the ray group's Sylow subgroup with the $\ell$-part of $(\mathcal O_k/p)^\times/\operatorname{im}\mathcal O_k^\times$. On units at $p$ prescribe the $\ell$-part of the projective Lubin–Tate residue character, namely $[x/x^p]_\ell$ or its inverse according to the local reciprocity convention and the chosen embedding. It kills $\{\pm1\}$. There is exactly one $\ell$-primary global ray character $T_{\ell,p}$ with this restriction, including value one on the prime-to-$\ell$ part; its values are in the original norm-one torus. Conjugation inverts it by uniqueness. More precisely choose the embedding once so that on inertia its value is $[\omega_2^{1-p}]_\ell$ with the orientation in (294.4)–(294.5). This prescription is legitimate since the level-two fundamental character on inertia of the unramified quadratic local field is the residue Lubin–Tate character (equivalently reduce its uniformizer division equation). Interchanging the two residue embeddings inverts both projective characters. Define the actual correction
$$
                  \gamma_\ell=[P_E]_\ell/T_{\ell,p}.                 \tag{2}
$$
If $\ell=3$ and $3\nmid p+1$ this is trivial. For $\ell=2$ and $p=1\bmod4$ its inertia is trivial and hence it is trivial under the class-number assumption.

Here are its inertia restrictions. Away from $p$ a potential Tate curve has scalar inertia modulo $p$ (the unipotent $p$-part is excluded by the normalizer order). At a place of potential good reduction the geometric inertia on $G_k$ is cyclic: the actual finite geometric group acts faithfully on $E[p]$ since its order has only factors 2 and 3, while this residual image is in a Cartan. Its elements have orders $1,2,3,4,6$ by the automorphism groups of elliptic curves in residue characteristics at least 2. The order-two automorphism is $[-1]$. Projectively its 3-part has order at most three, its 2-part at most two. This includes the places of $k$ over primes ramifying in $k$, and the two and three residue characteristics when different from $p$.

At $p$ take the minimal discriminant valuation $\delta$ and $e_0=12/(12,\delta)$. The residual inertia theorem gives, in the matched embedding,
$$
 \lambda|_{I_p}=\omega_2^{1-\delta T/12},\qquad
 \gamma_\ell|_{I_p}=[\omega_2^{-(1-p)\delta T/12}]_\ell .            \tag{3}
$$
The possible $\delta$ are $0,2,3,4,6,8,9,10$, and $e_0$ is the actual order of the tame geometric inertia on the prime-to-$p$ Tate modules. Formula (3) has 3-part of order at most three and 2-part at most two. A nontrivial 3-part requires $3\mid e_0$; a nontrivial 2-part requires $4\mid e_0$ and $p=3\bmod4$. For $3\mid e_0$ we have $p=2\bmod3$ by supersingularity at reduced $j=0$. A nontrivial quartic geometric inertia has reduced $j=1728$, supersingular only for $p=3\bmod4$. These calculations use the proved extension of R294 to containment, whose proof needs only scalar commutation on the good model. [Exact inertial formula, §§1–4](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md). [Containment and the matched orientation, final section](R2118-one-ray-ideal-for-all-depths-in-each-class-number-one-field.md).

It follows that $\gamma_\ell^\ell$ is everywhere unramified. It is $\ell$-primary and $k$ is imaginary with $\ell\nmid h_k$, so $\gamma_\ell^\ell=1$. This argument compares the full Sylow part of the original rotation with a prescribed global character. It does not introduce a rational CM reference in a varying field.

## 2. The ordinary cubic and quadratic obstructions on small fields

For $\ell=3$ normalize the possible place above 2 as follows. At a split or ramified dyadic prime of $k$ the residue field is $\mathbf F_2$, so an abelian cubic character is unramified there. When 2 is inert, $(\mathcal O_k/2)^\times=\mathbf F_4^\times$ of order three. The dyadic ray sequence and $3\nmid h_k$ give an anticyclotomic character $\phi_2$ of order three, unique up to inverse, whose restriction to inertia generates all possible cubic restrictions. Its finite conductor is precisely $(2)$. Put $\phi_2=1$ in the other cases. Choose $j$ modulo 3 so that $\gamma'_3=\gamma_3\phi_2^{-j}$ is unramified at 2; the resulting normalized character is independent of the choice of generator. All these cubic characters are inverted by the automorphism of $k/\mathbf Q$.

The restriction of $\gamma'_3$ to $L_2$ is unramified everywhere. At a potential pole it is already unramified on $k$. At $q\ne2,p$ of potential good reduction, every element of finite inertia over $k$ with nontrivial cubic image acts without a fixed point on the three nonzero points of $E[2]$. Indeed an order-three automorphism has minimal polynomial $X^2+X+1$ on $E[2]$, as follows from the same characteristic polynomial in characteristic zero or from injectivity of reduction on its 3-part. An element of order six has the same property since $[-1]$ fixes $E[2]$. This reasoning uses the actual inertia action on prime-to-$q$ torsion, including at $q=3$. At $p$, if $3\mid e_0$, this same geometric group gives a transitive three-cycle on the three original points. Inertia of a point field over the maximal unramified base thus has index divisible by three in the original inertia. Since (3) is tame and the prime-to-$p$ tame inertia is procyclic, the entire cubic restriction dies there. There are no real places of $L_2$.

The involution of $L_2/C_2$ acts by inversion on this restricted unramified character: any lift is outside $G_k$. On the 3-primary class group the norm and transfer split into the plus and minus eigenspaces (the norm followed by transfer is $1+\sigma$ and transfer followed by norm on the base is squaring). Hence a nontrivial restricted character gives an actual cyclic cubic quotient of $\mathrm {Cl}(L_2/C_2)$.

Precisely which angle may disappear on restriction? If the mod-2 Galois image is $S_3$ and its quadratic sign is different from $k$, the fields $\mathbf Q(E[2])$ and $k$ are disjoint. The extension $L_2/k$ is then a nonnormal cubic and contains no cyclic cubic extension of $k$. If the original image is $C_3$, $C_2/\mathbf Q$ is already cyclic, and its cubic character over $k$ is fixed by conjugation, whereas $\gamma'_3$ is inverted. If $b=\chi_k$, then $L_2=\mathbf Q(E[2])$ and $L_2/k$ is cyclic of order three with actual character $\phi_E$, determined up to inverse. Thus vanishing of the relative class obstruction gives respectively
$$
 \gamma_3=\phi_2^j,\qquad\text{or, if }b=\chi_k,\qquad
 \gamma_3=\phi_2^j\phi_E^u,\quad 0\le u<3.                          \tag{4}
$$
In the second case ramification of $\phi_E$ at 2 implies $u=0$, since $\gamma'_3$ is unramified there. If the relative obstruction is nonzero the restriction in question still identifies its specific class-character, not just a prime dividing a class number.

For $\ell=2$, the quadratic correction in (2) is invariant under conjugation; using complex conjugation to split $G_{\mathbf Q}\to\operatorname{Gal}(k/\mathbf Q)$ it extends to a rational quadratic character. At the primes over 3 this makes its tame inertia either everywhere trivial or equal to that of $\chi_{-3}|_{G_k}$, since the two ramified quadratic characters of $\mathbf Q_3$ have the same inertial restriction. When $3$ ramifies in $k$, restriction of a rational quadratic character is already unramified over $k$ there. Normalize by $\gamma'_2=\gamma_2\chi_{-3}^{-a}|_{G_k}$ with $a=0$ whenever $\gamma_2$ is already unramified at 3, otherwise $a=1$.

On $L_3$ this normalized character is everywhere unramified. At $q\ne3,p$ potentially good, a finite inertia element with nontrivial projective 2-part on $G_k$ has order four and square $[-1]$. On the two-dimensional $\mathbf F_3$-space its characteristic polynomial is $X^2+1$, with no root in $\mathbf F_3$, so it fixes no line. Each inertia subgroup fixing a chosen line kills the correction, including at the dyadic prime. At $p$ a nontrivial quadratic correction on inertia again requires a tame geometric element of order four, acting on the four lines as a double transposition. Each line orbit then has even order; the tame quadratic character in (3) dies. Potential poles, the normalized place at 3, and infinity have all been accounted for.

If $J\notin\mathbf Q^3$, the image on the four lines is $S_4$. For a short equation $y^2=x^3+Ax+B$ their $x$ coordinates satisfy $3x^4+6Ax^2+12Bx-A^2=0$. The monic cubic resolvent of this quartic, shifted to remove its quadratic term, is $X^3+\Delta/27$, where $\Delta=-16(4A^3+27B^2)$. Indeed the resolvent before the shift is $z^3-2Az^2+(4A^2/3)z-8A^3/3-16B^2$, and $z=X+2A/3$ gives the claimed constant. Since $J=c_4^3/\Delta$ and $J\ne0$, the resolvent is irreducible in this case. The projective mod-3 image contains a 3-cycle, fixes no line by the original 3-isogeny exclusion, and has surjective permutation sign, equal to determinant modulo squares on $\mathrm {PGL}_2(\mathbf F_3)\simeq S_4$. These facts force $S_4$. Its unique quadratic subfield is $\mathbf Q(\sqrt{-3})$, disjoint from the allowed $k$. The stabilizer $S_3$ of one line is maximal, and $L_3/k$ has no quadratic subextension. Therefore if the particular unramified character from $\gamma'_2$ vanishes, then $\gamma_2=\chi_{-3}^a|_{G_k}$. If it does not vanish it yields an ordinary class quotient of the actual $kC_3$. In particular odd class number suffices. The assertion about rationally extendible characters uses only this smaller subgroup of the unramified characters.

For $J$ a rational cube the unramified restriction remains true. In that case the obstruction can vanish through a quadratic subfield of $kC_3$ and the $S_4$ inference cannot simply be retained.

## 3. Separating the genus contribution from the original character

For comparison, an elementary lower bound does not require construction of the coefficient-prime ray character. Take $t$ distinct rational primes $q\ge5$ with $v_qJ>0$ and $3\nmid v_qJ$. On prime-to-$q$ torsion the original curve has tame cyclic geometric inertia of order three or six. At $q\ne p$ its residual projective order is three, and every element outside a nonsplit Cartan has projective order two. Thus $k$ is unramified at $q$ and $q\equiv\chi_k(q)\bmod3$, by conjugation of a tame generator by Frobenius. At $q=p$ the same statements follow from inertness of $p$ and supersingularity of the reduced invariant zero. The product modulus of these primes in $k$ has at each prime $q$ an anti-invariant tame cubic unit character: for split $q$ use opposite characters on the two residue factors, and for inert $q$ use the norm-one residue direction. The minus 3-primary part of the kernel of the ray class group map to $\mathrm {Cl}(k)$ has elementary rank at least $t$. Indeed the rational prime factors are disjoint and $\mathcal O_k^\times=\{\pm1\}$ has no 3-part. Since 2 is invertible on the finite 3-groups, the minus parts inject as well. Containing a subgroup with $t$ independent elements of order three forces the ray group's minus part to have at least $t$ independent characters into $C_3$, even when $3\mid h_k$. These characters need not be supported individually on a single specified prime in this last case. All become unramified after restriction to the same $L_2$, by the actual three-cycles at the selected primes; the ray modulus introduces no dyadic or archimedean ramification. The kernel of this restriction on the anticyclotomic cubic characters has rank at most $[b=\chi_k]$, by the preceding cubic-field argument. Consequently
$$
 \dim_{\mathbf F_3}\big(\mathrm {Cl}(L_2/C_2)/3\big)
          \ \ge\ t-[b=\chi_k].                                      \tag{5}
$$

For a second genus estimate assume $J\notin\mathbf Q^3$. Let $s$ distinct primes $q\ge5$ have positive odd $v_q(J-1728)$. Tame inertia at each has geometric order four: $v_q\Delta_{\min}$ is odd by the invariant identity for $J-1728$, and potential good reduction at $q\ge5$ gives the only odd possibilities $3,9$. Thus the original quartic $C_3$ has **two length-two geometric inertia orbits**, so that every prime above $q$ has even ramification index. The quadratic field of discriminant $q^*=(-1)^{(q-1)/2}q$ is unramified at all other finite primes, and its tame inertia at $q$ disappears over $C_3$. Among the $s$ rational square classes take the subspace of positive products to avoid ramification at real places. Its dimension is $s$ if every $q=1\bmod4$, and $s-1$ otherwise. None of these independent classes acquires a square root in $C_3$, since a point-stabilizer $S_3$ is maximal in $S_4$. Hence this dimension is a lower bound for the ordinary 2-rank of $\mathrm {Cl}(C_3)$. One may also use $L_3$, where no infinity correction is needed, excluding possible intersection with $k$.

These genus estimates alone contain no choice of $p$-adic angular embedding. Equations (2)–(4) specify the distinguished character from the actual rotation; at each prime in (5) the inertia of that cubic correction is nontrivial if it is defined. At $q=p$ use (3) and $p=2\bmod3$, which preserves the exact order three. The ramification pattern alone cannot distinguish this character from all the other ray characters.

## 4. A small ordinary trace test with all signs retained

Now take one of the seven fields in the initial application. Its class number is one. Let $A_0$ be the rational CM model in the seven-field theorem, of good reduction at all probes below. Match its scalar character $\psi$ to $\lambda$ with the same orientation at $p$. The ratio $\nu=\lambda/\psi$ has $\nu^{12}=\nu^{p+1}=1$, as proved in §1 of that theorem before its congruence condition was used. Its square $\theta=\nu^2$ consequently has order dividing six. The projective character of $A_0$ on $G_k$ is unramified away from $p$: its potentially good inertia there on $G_k$ acts by finite units of the CM order, which are signs. The projective CM character has exactly the prescribed Lubin–Tate restriction at $p$. Thus its $\ell$-part is the unique ray character $T_{\ell,p}$. Since $\nu^p=\nu^{-1}$, equation (2) is exactly the $\ell$-part of $\theta$, not a character attached to an independently chosen twist. When $p=1\bmod4$ its 2-part is trivial and when $p=1\bmod3$ its 3-part is trivial. Under the stated two tests we therefore have a single identity on $G_k$
$$
                \theta=\phi_2^j(\chi_{-3}|_{G_k})^a .                 \tag{6}
$$
Only the presence or absence of each factor matters for the following computation. In $d=7,8$ there is no dyadic cubic factor. In the five other fields 2 is inert. Write a prime generator $\pi=x+y\omega$, with $\omega=(1+\sqrt{-d})/2$ in the odd rows and $\omega=\sqrt{-2}$ in the $d=8$ row. At a split odd rational prime $q=\pi\bar\pi$, the dyadic factor when present takes a nontrivial value just when $y$ is odd, since the ordinary ray group modulo 2 is $(\mathcal O_k/2)^\times$. The quadratic factor when present takes value $-1$ at a degree-one prime precisely when $q=2\bmod3$. Values at the two primes are conjugate. The CM Frobenius at one of them is $\pi$ up to conjugacy and one sign because the ordinary reduction has CM Frobenius generating the corresponding prime and $\mathcal O_k^\times=\{\pm1\}$.

For each probe $q$ below we have $q\ne p$ since $q$ splits and $p$ is inert, and $5\le q<2p-1$ for all surviving cases. Thus $q$ is not a genuine pole. This uses the original local fact $q=\pm1\bmod p$ at a pole and hence $q\ge2p-1$. On inertia at a probe (6) is unramified. Since $k$ splits there and $A_0$ is good, the original $E[p]$ has only scalar signs on inertia. The finite geometric inertia of the potentially good curve acts faithfully on its $p$-torsion, so a local quadratic twist has good reduction: at odd residue characteristic the unique nontrivial tame quadratic inertia character extends to the local group. An unramified sign and the possible Frobenius sign of this local twist are immaterial. Some integer $v$ with $v^2\le4q$ must therefore reduce to
$$
              v\equiv \xi\pi+\xi^{-1}\bar\pi\pmod{\mathfrak P},         \tag{7}
$$
for a place over $p$, where $\xi$ is a complex root of unity of order dividing 12 and the order of $\xi^2$ is the order of (6) at the probe. A possible common sign is absorbed into $\xi$. Indeed $\nu(\mathrm {Frob})$ has a unique Teichmüller lift to these roots up to the selected embedding, the sign choices and inversion. Write $T_q=\pi+\bar\pi$ and $(\pi-\bar\pi)^2=-dy^2$. For orders $2,3,6$ of $\xi^2$, respectively, the following necessary integer divisibilities follow from (7):
$$
 \begin{array}{c|l}
 2 &p\mid v^2-dy^2\\
 3 &p\mid(2v\pm T_q)^2-3dy^2\\
 6 &p\mid(4v^2-3T_q^2-dy^2)^2-12T_q^2dy^2 .
 \end{array}                                                         \tag{8}
$$
For example for a primitive twelfth root the complex trace has the form $(\pm\sqrt3\,T_q\pm\sqrt d\,y)/2$. Both signs of $v$ are enumerated. For nontrivial phases these integers at the probes are nonzero: in every row $k$ is disjoint from $\mathbf Q(\zeta_{12})$, and complex conjugation on the latter alone changes $\xi\pi+\xi^{-1}\bar\pi$ by $(\xi^{-1}-\xi)(\pi-\bar\pi)\ne0$. The same applies to every conjugate sign in (8).

Use the following first probes. Values $T_q$ and $y$ are specified up to sign. They may be checked by $T_q^2+dy^2=4q$ and the integral coordinates in the displayed bases.
$$
\begin{array}{c|rrrrrrr}
 d&7&8&11&19&43&67&163\\ \hline
 q&11&11&5&5&11&17&41\\
 |T_q|&4&6&3&1&1&1&1\\
 |y|&2&1&1&1&1&1&1
\end{array}
$$
At these primes every available nontrivial global factor is nontrivial locally. For a factor of order two retain only $p=3\bmod4$, for one of order three only $p=2\bmod3$, and always require $p>37$ inert in $k$. The following table contains **all** surviving rational prime factors after (8) at this first probe. A dash means there is no such global phase, and $\varnothing$ is an empty survivor set.
$$
\begin{array}{c|ccc}
 d&2&3&6\\ \hline
 7,8&\varnothing&-&-\\
 11,19&\varnothing&\varnothing&\varnothing\\
 43&\varnothing&\varnothing&71\\
 67&\varnothing&\varnothing&\varnothing\\
 163&127&\varnothing&59,107,467,719
\end{array}
$$
At $d=43$ take the additional split probe $q=13$, with $|T_q|=3,|y|=1$; at $d=163$ take $q=43$ with the same two values. At each, the quadratic phase is trivial and the cubic phase nontrivial. The middle row of (8) removes all the sextic survivors in the table. The following elementary integer code reproduces both checks. It factors only nonzero trace differences. In the final extraction one can equivalently test the displayed survivors for divisibility.

~~~python
from math import isqrt

def primes_of(n):
    n = abs(n)
    assert n
    r = 2
    out = set()
    while r * r <= n:
        if n % r == 0:
            out.add(r)
            while n % r == 0:
                n //= r
        r += 1
    if n > 1:
        out.add(n)
    return out

def trace_primes(d, q, t, y, phase, global_phase):
    out = set()
    for v in range(-isqrt(4*q), isqrt(4*q) + 1):
        if phase == 2:
            z = v*v - d*y*y
        elif phase == 3:
            z = (2*v+t)**2 - 3*d*y*y
        else:
            assert phase == 6
            z = (4*v*v-3*t*t-d*y*y)**2 - 12*t*t*d*y*y
        out.update(primes_of(z))
    return sorted(p for p in out if p > 37
                  and pow(-d, (p-1)//2, p) == p-1
                  and (global_phase % 2 or p % 4 == 3)
                  and (global_phase % 3 or p % 3 == 2))

for d, q, t, y in [(7,11,4,2), (8,11,6,1), (11,5,3,1),
                    (19,5,1,1), (43,11,1,1), (67,17,1,1),
                    (163,41,1,1)]:
    for phase in ([2] if d < 11 else [2,3,6]):
        print(d, phase, trace_primes(d,q,t,y,phase,phase))
for d, q, first in [(43,13,{71}), (163,43,{59,107,467,719})]:
    assert not first.intersection(trace_primes(d,q,3,1,3,6))
~~~

The remaining $d=163,p=127$ row genuinely passes the stated test: $6^2\equiv163\bmod127$, giving $v=\pm6$ at 41. In particular if the original action on $E[2]$ has a three-cycle at 41 this row also disappears, since the good quadratic twist then has odd trace, whereas these are the only integral Hasse lifts at 41. Also (6) with nontrivial $\chi_{-3}$ requires nontrivial projective 2-part of the original inertia on $G_k$ at 3: $A_0$ is good there and 3 is unramified in $k$. We do not infer that such a global $E$ exists.

## 5. From the tested angle to the whole original level

When $\theta=1$, $\nu$ is quadratic or trivial. It is invariant under conjugation and extends to a rational quadratic character $\kappa$. Over $G_k$, $E^\kappa[p]$ and $A_0[p]$ have the same scalar character. Their complex conjugations $u_1\sigma,u_2\sigma$ with $\sigma:x\mapsto x^p$ are conjugate by one scalar, since the two $u_i$ have norm one and $z\mapsto z/z^p$ maps onto the norm-one group. Thus $E^\kappa[p]\simeq A_0[p]$ over $\mathbf Q$.

One normalization in the previous proof used the class $p=1\bmod12$ to obtain good reduction of $E^\kappa$ at $p$. Replace it as follows. For $E^\kappa$ the true inertia characters are given by (294.4)–(294.5) with its *own* minimal discriminant valuation $\delta'$. They agree as an unordered pair with $\{\omega_2,\omega_2^p\}$ of the fixed good supersingular $A_0$. Thus $1-\delta'T/12$ is $1$ or $p\bmod T$. The latter would require $p+1\mid12$, impossible. In the former case $12\mid\delta'$ and $0\le\delta'<12$ implies $\delta'=0$. This pays good reduction over the base field for every residue class of the original $p$, not only over its potential good extension.

Away from $p$ the input to §§2–7 of the seven-field theorem is now exactly its displayed residual comparison (3), the actual normalized reduction and the lower bound $q\ge2p-1$ at true poles. In the odd-discriminant rows the reference has geometric inertia of order four at $d$, and in the $-8$ row its normalized good-extension inertia type at 2 is the one used in §7 there; both are identified from the actual residual module as $p>37$. The odd auxiliary prime calculations, the separate even layer, the exclusion of the no-pole case and the integral Hecke algebra at the coefficient prime retain these same hypotheses and use no congruence $p=1\bmod12$. Applying them gives (1) and all the stated conclusions, with $A=A_0^\kappa$. [Exact seven-field theorem and its checked Hecke references](R2119-exact-cm-torsion-from-one-unmarked-class-number-one-cartan-prime.md).

The ordinary class fields used here are on the actual unmarked small division fields $kC_i$, with the actual projective rotation as their input. The earlier ordinary large-pole class quotients come from division of a marked Mordell point; the earlier relative class tests with coefficient 7 concern the indicated cubic Mordell twists. The original first-escape class on the projective $p$-division field uses a mod-$p$ adjoint module. None of those conclusions identifies (2) on these small fields. The tests above leave arbitrary relative class groups, the unramified-at-2 matched cubic in (4), and the stated $127$ phase as genuine open branches.

## 6. An exact ternary valuation in the remaining $127$ row

Keep all the hypotheses of the seven-field application and suppose the nontrivial remaining angle is $d=163$, $p=127$, $\theta=\chi_{-3}|_{G_k}$. Then
$$
                         v_3(J-1728)=3.                            \tag{9}
$$
The field $k$ is unramified at three. The CM reference is good there, and $\theta$ ramifies there. Since $p=1\bmod3$, the faithful prime-to-three geometric inertia of the original curve has no element of order three: the determinant-one part of its normalizer has order $2(p+1)$, prime to three. Its projective quadratic inertia is nontrivial, so the actual geometric inertia is cyclic of order four. It is tame. On $E[2]$ a generator gives a transposition; the unique nonzero point fixed by inertia is fixed by Frobenius as well and is therefore rational over $\mathbf Q_3$.

A local quadratic twist and an integral scaling give tame minimal discriminant valuation three instead of nine. Move that rational two-torsion point to $(0,0)$. On a good model the three nonzero two-torsion roots have pairwise unit differences because two is invertible at three. Rescaling back by a parameter of valuation $1/4$ makes all their pairwise differences have valuation $1/2$. Thus we obtain
$$
 y^2=x^3+A x^2+B x,\qquad v_3(B)=1,\quad v_3(A)\ge1,
$$
where the latter follows because the sum of the other two roots is rational. Its minimal discriminant has valuation three, and
$$
 \Delta=16B^2(A^2-4B),\qquad c_6=-32A(2A^2-9B).
$$
If $v_3(A)=1$, these identities give $v_3(c_6)=3$ and (9). If $v_3(A)\ge2$, they give
$$
 v_3(J-1728)=2v_3(A)+3\ge7.
$$
The value $A=0$ would force $J=1728$, excluded by non-CM. In the second case the original three-line polynomial is
$$
               3x^4+4A x^3+6B x^2-B^2.
$$
Its Newton polygon has the single segment from $(0,2)$ to $(4,1)$: the coefficients at degrees two and three have valuations at least two, strictly above this segment. Every root has valuation $1/4$. Consequently every completion of the true quartic field $C_3$ above three has ramification index divisible by four. The same is true for $kC_3$, since $k$ is unramified there. The tame quadratic character $\chi_{-3}$ becomes unramified at all these places; it is already unramified at every other finite prime, and $kC_3$ is totally imaginary. Its restriction is nontrivial, since $J\notin\mathbf Q^3$ and the $S_4$ argument in §2 excludes the required quadratic subextension of $kC_3/k$.

This would be a nontrivial ordinary unramified quadratic character of $kC_3$ extending from $\mathbf Q$, contrary even to the weaker class assumption in the theorem. Therefore $v_3(A)\ge2$ is impossible, and (9) follows. When $v_3(A)=1$, the three-line Newton polygon also has a horizontal segment and the preceding unramified-character contradiction does not apply; that branch remains explicitly open.

## 7. Validation and retained quantifiers

The root and both independent mathematical reviewers read the complete 27,025-character frozen proof (blob `f981928062e83f126c0e13e10c251398b34ed843`). The root independently factored all nonzero integer trace differences for the displayed Hasse ranges, verified the two additional probes, and recovered exactly the listed survivors and the lifts $v=\pm6$ at $(d,p,q)=(163,127,41)$. This factors fixed trace integers; it does not enlarge the previously completed scan of original exceptional primes. Section 6 was independently derived from the actual ternary inertia, root-difference valuations, the displayed minimal invariants and the Newton polygon.

For the general varying field, the ray character in §1 requires only the stated prime-to-$\ell$ class number and units hypothesis. The ordinary class obstruction in §2 concerns its actual distinguished angular character. The elementary genus estimates in §3 are separated from that distinguished character and are not treated as an upper bound for a changing class group. The seven-field conclusion has the explicit residue-dependent tests in the opening statement; the matched cubic unramified at two and the remaining $127$ branch are retained.

The all-layer implication in §5 uses the same normalization as [the local criterion for exact unmarked CM torsion](R2119-a-local-criterion-for-exact-unmarked-cm-torsion-and-complementary-original-primes.md). In particular its root audit verifies that the old numerical generator bounds remain valid for $p\ge41$, including $4\sqrt{353}<41\cdot3$, after the $p=1\bmod12$ assumption is removed. No residual character argument is substituted for the integral prime-power deformation theorem. Arbitrary original fields and arbitrary nontrivial class obstructions remain part of [open.md](../open.md) and [GAPS.md](../GAPS.md).
