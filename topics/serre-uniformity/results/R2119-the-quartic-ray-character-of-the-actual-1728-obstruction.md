# The quartic ray character behind the 1728 obstruction

**Theorem (proved).** Retain the markings, reference divisor and Kummer evaluation of [the 1728 collision theorem](R2119-two-independent-characters-at-every-gaussian-mark-and-the-1728-sieve.md). Write $s_p(r)=S_p(r)$ in its notation. We use also [the rational two-point theorem](R2119-the-dyadic-kummer-character-of-two-rational-points-and-integral-collisions.md) and [the quartic-unit theorem](R2119-an-explicit-quartic-unit-obstruction-at-both-true-pole-signs.md).

Let $p>73$ be prime, $p\equiv1\bmod8$, and write
$$
 m=p-1,\quad e=m/2,\quad F=\mathbf Q(\sqrt{-p}),\quad
 \mathfrak p\mid p,\quad \mathfrak d\mid2
$$
for the two ramified prime ideals in $F$. Use arithmetic Frobenius for ideal characters. Choose **any** character
$$
       \theta:\operatorname{Cl}_{\mathfrak p\mathfrak d^2}(F)
                                  \longrightarrow\mu_4
       \qquad\text{of order four on inertia at }\mathfrak p.        \tag{1}
$$
Such a character exists. Its conductor is exactly $\mathfrak p$ if $-4$ is an eighth power modulo $p$, and $\mathfrak p\mathfrak d^2$ otherwise. The only choices are inversion, field conjugation, and multiplication by the quadratic character of $F(i)/F$.

For $r\nmid 2p$, $r\equiv3\bmod4$, $(r/p)=-1$, write $r=\mathfrak r\overline{\mathfrak r}$ in $F$. Exactly one of $\theta(\mathfrak r),\theta(\overline{\mathfrak r})$ is real. Define
$$
        w_p(r)=\operatorname{Re}
              (\theta(\mathfrak r)+\theta(\overline{\mathfrak r}))
                  \in\{1,-1\}.                                    \tag{2}
$$
The distinguished reflection sign $s_p(r)$ in the 1728 collision theorem is $w_p(r)$ times a constant sign independent of $r$. Consequently the comparison between any two such primes is computable **without a modular point or a modular unit**, directly from the ray class group in (1). For every actual non-CM point with integral invariant $j$, all primes $r\nmid6p$, $r\equiv3\bmod4$ with $v_r(j-1728)$ odd have $(r/p)=-1$ and satisfy
$$
 w_p(r)=\epsilon\,\eta(r)^{(p-1)/8},
 \qquad \eta=\chi_{\rm Cart}\cdot\delta,                             \tag{3}
$$
with one common sign $\epsilon$. Here $\delta$ is the binary sign, given by the squareclass of $j-1728$, and $\chi_{\rm Cart}$ cuts out the actual Cartan quadratic field. For $p\equiv1\bmod16$ the value is constant even when $j$ is nonintegral. For integral $j$ the right hand side has the form $\epsilon'(2/r)^u(3/r)^v$, with three fixed bits as in that theorem.

At split primes $r\equiv1\bmod4$ with the same odd positive valuation one needs complete splitting in the ring class field $H$ of $\mathbf Q(i)$ of conductor $p$. For either primary generator $\pi$ of a prime above $r$ in $\mathbf Z[i]$, one also needs
$$
        b_r=\pi/\bar\pi\bmod p\in\{1,-1\},\quad
        b_r=\eta(r),\quad
        (\theta(\mathfrak r),\theta(\overline{\mathfrak r}))
         \ne (-b_r^{(p-1)/8},-b_r^{(p-1)/8}).                      \tag{4}
$$
The ratio in (4) uses either embedding at $p$. Both entries in the last pair being tested are real. Conditions (3) and (4) apply to the ramified primes outside $6p$ of the actual Cartan field when $j$ is integral.

## 1. The finite Galois group

We recall the arithmetic inputs of the 1728 collision theorem. Write $K=\mathbf Q(i)$, $E_i:y^2=x^3-x$, and
$$
            H'=K(\mathbf P(E_i[p])) .
$$
The projective action over $K$ is diagonal, and its ratios run through all of $\mathbf F_p^\times$, since good ordinary inertia at either prime above $p$ has one cyclotomic and one trivial character. Thus $H'/K$ is cyclic of order $m$ and totally tamely ramified at both primes over $p$. The extension over $\mathbf Q$ is dihedral. The subgroup of ratios $\{\pm1\}$ fixes $H$, and $H$ contains both $i,\sqrt p$.

In the projective coordinate where $i$ acts by negation, the marked points $Q_D$ fixed by $i$ have conjugate lines $\{\sqrt D,-\sqrt D\}$, with $D$ nonsquare. For a rational degree-one divisor $D_0$ write $\lambda_D=\psi(Q_D-D_0)|_{G_H}$, using the rational dyadic Kummer evaluation of the collision theorem. There are two characters indexed by the parity of the cyclic rotation taking one mark to another. They are independent even on $G_{H'}$. For a reflection fixing $Q_D$, and a lift $S$ of that reflection, evaluation at $S^2$ is zero on $\lambda_D$ and one on the neighboring character, in additive notation. These facts use the horizontal split-prime Hecke calculation and its corestriction in §3 of the 1728 theorem.

Let $E_\lambda/H$ be the compositum of those two quadratic fields, let $E=H'E_\lambda$, and write
$$
                  G=\operatorname{Gal}(E/\mathbf Q),\qquad
                  A=\operatorname{Gal}(E/H')\simeq C_2^2 .
$$
Choose $T$ in inertia at $p$ mapping to a generating rotation of $H'/K$. It has order $m$: its image on $E_\lambda$ has order dividing $2e=m$, and $E$ is a compositum. The element $T$ exchanges the two coordinates of $A$. Take a reflection lift $R$ whose projective action is $x\mapsto D/x$, so its distinguished mark is $Q_D$. Its matrix determinant is nonsquare, and $R$ fixes $F$ since it negates both $i$ and $\sqrt p$. It preserves both characters, hence centralizes $A$. Write
$$
             Y=R^2,\qquad X=TYT^{-1},\qquad Z=XY,\qquad U=T^2.
$$
In coordinates given by $\lambda_D$ and the neighboring character, $Y=(0,1)$, $X=(1,0)$. In particular they generate $A$.

Now $RTR^{-1}=BT^{-1}$ for some $B\in A$. Applying conjugation by $R$ twice and using $R^2=Y$ gives $B(TBT^{-1})=Z$. Hence $B$ is either $X$ or $Y$, and
$$
     G_F^E:=\operatorname{Gal}(E/F)=\langle U,R,A\rangle,\qquad
               RUR^{-1}=Z U^{-1}.
$$
The subgroup $A$ is central there and the derived subgroup is generated by $Z U^{-2}$. It intersects $A$ trivially: $U$ maps to an element of order $e$ on $H'$, and $e/2$ is even. Therefore
$$
           (G_F^E)^{\rm ab}\simeq C_4\times C_4,\qquad
              U^2=Z,\quad R^2=Y
$$
with $U,R$ as independent generators. This quotient is normal over $\mathbf Q$ in the sense that the field it cuts out is Galois of absolute degree 32. Conjugation by $T$ sends $U$ to $U$ and $R$ to $U^{\pm1}R^{-1}$ in this quotient, using $B\in\{X,Y\}$.

Define $\theta_0$ on the displayed abelian group by $\theta_0(U)=i,\ \theta_0(R)=1$. It has order four on inertia at $\mathfrak p$ by the choice of $T$. All the fields in the construction are unramified away from $2,p$ by good reduction, étale division and CM. The remaining conductor check is given below.

## 2. Reading the signs

Every reflection lift fixing $F$ is $g=U^j R a$ for some $a\in A$. The conjugates of $g$ by powers of $U$ exhaust its coset modulo the derived subgroup, since $UgU^{-1}g^{-1}=U^2Z$ and $U$ commutes with this element. Thus the distinguished sign factors through the abelianization on these elements. After interchanging the two primes of $F$ above $r$, the image is $U^j R^k$ with $j$ even and $k$ odd. Indeed field conjugation sends the exponents to $(j\pm k,-k)$. We can take the representative $R Z^{j/2}Y^{(k-1)/2}$, which has the same distinguished mark as $R$. The Kummer sign on this representative is its sign on $R$ times $(-1)^{j/2}$. This last factor is exactly the real one of the two values of $\theta_0$. This proves (2) up to a constant sign for $\theta_0$. For a fixed $D_0$ the constant can also be calibrated by one reflection prime, though it cancels in all pair comparisons.

For the split calculation we use that $E_\lambda/H$ is unramified at $p$. Here are details. At a place above $p$, after passing to the strict unramified base, $H$ and $C=\mathbf Q(\zeta_p)^+$ give the same tame extension of degree $e$. On the regular model of B. Edixhoven and P. Parent, [*Regular models of modular curves in prime level over the integers of the maximal unramified extension of the p-adics* (2024), Theorem 3.8 and Figure 6](https://arxiv.org/pdf/2211.01690), the points $Q_D$ and a cusp $c$ both meet the central component of multiplicity $e$ away from crossings. Indeed $1728$ is ordinary and the only other chains are above supersingular invariants or above zero. Both intersections are transversal by the local equation of the special fibre. Use the rational function giving $\psi$ in the two-point theorem, moving the generic half-divisor away from both arguments. Its horizontal divisor is even, while the vertical divisor contributes the same valuation at both sections. Thus $\psi(Q_D-c)$ is unramified on this tame field. So is $\psi(D_0-c)$ by the inertia power calculation of the quartic-unit theorem, first using an odd CM trace and then noting that rational quadratic classes are unramified on the even tame extension. This proves the assertion.

For Frobenius acting trivially on $H$ we can consequently write $g=T^{e b}a$, $b\in\{0,1\}$, $a\in A$, with $T^e$ trivial on $E_\lambda$. Its projective ratio on $H'$ is $b_r=(-1)^b$. Both signs on marked points are nontrivial precisely if $a=Z$. On $A$, $\theta_0$ and its conjugate are the two distinct quadratic characters reading the respective coordinates. Also $T^e=U^{e/2}$ contributes $(-1)^{e/4}$ to both. This proves the forbidden pair in (4).

For the actual source the scale change at $r$ in §4 of the 1728 theorem multiplies the projective ratio by $\delta(r)$ in the sense of a chosen lift of Frobenius. A diagonal element of ratio $1$ fixes the two conjugate lines individually and one of ratio $-1$ interchanges them. Thus their Cartan sign gives $\eta(r)=b_r$ also here. The ratio on the Gaussian model is $\pi/\bar\pi$ or its inverse by CM; the normalized generator is justified in the local check below. The same calculation at reflection primes gives (3).

## 3. Conductor at two

The completions of $F$ and $K$ in $\overline{\mathbf Q}_2$ are both $\mathbf Q_2(i)$, since $p\equiv1\bmod8$. All completions of $H$ there are unramified over this field. We first prove that the character $\theta_0$ has conductor exponent at most three at $\mathfrak d$.

For $H'/K$ one can see the conductor bound without a formula for the conductor of $E_i$. The group $E_i[(1+i)^3]$ is rational over $K$: besides $E_i[2]$, the other points double to $(0,0)$, with $x=\pm i$, $y^2=\mp2i$. At each odd prime ideal of $K$ away from $p$, arithmetic Frobenius is given by the primary generator congruent to $1\bmod(1+i)^3$ by CM and this rational torsion. Indeed Frobenius is a Gaussian generator, up to conjugating the CM embedding convention, and the four Gaussian units are distinguished by this modulus. Thus the action on the $p$-basis factors through the ray group of modulus $(1+i)^3p$, by multiplicativity of primary generators.

For the two quadratic characters over $H$, we show their squareclasses are represented by units congruent to $1\bmod 2$ locally at two. Passing to an unramified extension is harmless for this assertion. The base field $H$ has absolute ramification index two here. The marked section $Q_D$ agrees **modulo $2$** with a section defined over an unramified extension of $\mathbf Q_2$. To verify this use the supersingular invariant zero in characteristic two. Over a strict unramified base a universal fine deformation at this supersingular curve is
$$
             y^2+txy+y=x^3,\qquad
             j(t)=\frac{t^3(t^3-24)^3}{t^3-27}.
$$
Indeed the discriminant at zero is a unit and the Hasse invariant in characteristic two is $a_1=t$, giving a local deformation parameter by its simple zero. One may impose an auxiliary rigidifying odd level and lift all prime-to-two markings by étaleness. At $j=1728$, with $v_2(2)=1$, this formula forces $v_2(t)=1/2$, since $v_2(j)=6$ and $v_2(t)>0$.

The specialization of $i$ preserves the marked closed point and acts nontrivially on the fine deformation parameter in characteristic two. Otherwise this automorphism would lift to the generic deformation in characteristic two. Its nonzero generic invariant admits only the two scalar automorphisms, which cannot specialize to $i$. More explicitly, use deformations framed on the special fibre: triviality on the representing ring would give compatible lifts of the special automorphism over every truncation, hence over the complete ring by representability of the isomorphism scheme. Prime-to-two markings and an optional rigidification can be transported during this change of framing. The specialization of $i$ is distinct from the scalars by its action on prime-to-two torsion. Every local regular function on the coarse marked curve pulls back to an invariant series in the fine parameter. Its linear coefficient therefore vanishes modulo two, since an invariant series with invertible linear term would itself be a parameter on which the automorphism acted trivially. Substitution of $t$ of valuation $1/2$ now gives the same value modulo 2 as substitution of zero. The section at zero has unramified field of definition, proving the claim.

Use the integral quotient to $\mu_2$ of the collision theorem, translating the Abel map by $D_0$. It extends over the good model, and the flat Kummer evaluations at congruent sections agree modulo 2. The unramified comparison section gives a unit whose reduction modulo 2 is a square in the residue field. Thus the evaluation at $Q_D$ is a unit congruent to a square modulo 2 as well. Equivalently, the order-two flat torsor over the local integers has this property. This descends from the strict unramified extension: a unit is a square modulo 2 exactly when its residue-field square root lifted by a Teichmüller representative squares to that unit modulo 2.

A quadratic extension of a field of absolute ramification index two obtained from a unit $1\bmod2$ has conductor exponent at most two. In fact for a uniformizer $\varpi$ the element $(\sqrt u-1)/\varpi$ is integral with discriminant $4u/\varpi^2$ of valuation two. The local conductor-discriminant formula gives the bound. Hence both quadratic characters over $H$ have exponent at most two, and $H'/K$ has exponent at most three. Since $H/F$ is unramified locally, restriction to that unramified extension and formation of the compositum give the asserted bound three for $\theta_0$. Equivalently the upper ramification groups beyond this bound are trivial on both parts.

Now the units of $\mathbf Q_2(i)$ modulo $(1+i)^3$ are the four fourth roots of unity. On the global unit $-1$ all local factors except possibly those at $\mathfrak p,\mathfrak d$ are trivial. The quartic tame character at $\mathfrak p$ is trivial on $-1$ since $p\equiv1\bmod8$. Thus $\theta_{0,\mathfrak d}(-1)=1$. This kills the last order-two step modulo $(1+i)^3$, proving the exponent at most two in (1).

## 4. Identifying all choices in (1)

Write $d=\sqrt{-p}$ as an element of $F$. Every quadratic character unramified outside $2,p$ whose Kummer squareclass has even valuation at $\mathfrak d$ has squareclass
$$
                               (-1)^u\,2^v\,d^w .
$$
Indeed the ideal $(d)$ is $\mathfrak p$, and $\mathfrak d^2=(2)$. For a representative algebraic number $\alpha$, write $(\alpha)=\mathfrak d^{\,b}\mathfrak p^{\,c}\mathfrak a^2$ with $b,c\in\{0,1\}$. The valuation hypothesis gives $b=0$, and $[\mathfrak a]$ is trivial or $[\mathfrak d]$ by genus theory and nonprincipality of $\mathfrak d$, since $x^2+py^2=2$ is impossible. The units of $F$ are just the two signs, proving the list with that condition.

For any character $\theta$ in (1), $\theta^2$ is unramified at $\mathfrak d$, because the unit group modulo $\mathfrak d^2$ has order two. It is ramified at $\mathfrak p$. Thus it is given by $\pm d$ or $\pm2d$. Locally at two the squareclass of $2d$ equals that of $\sqrt p$, since $(1+i)^2=2i$ and $-1$ is square in $\mathbf Q_2(i)$. This gives the trivial or unramified quadratic extension, according as $p\equiv1$ or $9\bmod16$, respectively: a square root of $p$ in $\mathbf Q_2$ is up to sign $1$ or $5\bmod8$. In contrast the squareclass of $2$ has conductor exponent four over $\mathbf Q_2(i)$, since adjoining $\sqrt2$ gives $\mathbf Q_2(\zeta_8)$ and the relative discriminant exponent is $8-2\cdot2=4$. Consequently
$$
                            \theta^2=\chi_{2d}\quad\text{or}\quad
                            \chi_{-2d}.                              \tag{6}
$$
The two choices are conjugate. Two characters in (1) can therefore be made to have the same square by field conjugation. Their ratio is then quadratic, and after possibly inverting one, trivial on inertia at $\mathfrak p$. At $\mathfrak d$ it has conductor exponent at most two, which again implies even valuation of its squareclass there. Indeed a quadratic extension defined by a uniformizer times a unit is generated by a square root of that element with Eisenstein polynomial and has discriminant exponent $2v_{\mathfrak d}(2)+1=5$. The displayed list and the conductor of $2$ now leave only the trivial character and $\chi_{-1}$ of $F(i)/F$. This proves the claimed ambiguity. Inversion and field conjugation preserve (2); $\chi_{-1}$ changes all the reflection signs by the same factor $-1$. It is trivial at the split primes in (4).

For the exact conductor, use the local factor $\theta_{\mathfrak d}$ and identify $F_{\mathfrak d}$ with $\mathbf Q_2(i)$. By (6),
$$
  \theta_{\mathfrak d}(2)\theta_{\mathfrak d}(i)
       =\theta_{\mathfrak d}((1+i)^2)
       =(-1)^{(p-1)/8}.
$$
On the rational element $2$, global reciprocity gives $\theta_{\mathfrak d}(2)=\theta_{\mathfrak p}(2)^{-1}=(-1)^{(\log_b2)/2}$, where $b$ is any primitive residue modulo $p$. Thus the local unit character is trivial exactly when $(\log_b 2)/2+(p-1)/8$ is even, equivalently when $-4$ is an eighth power modulo $p$. This proves the exact conductor assertion.

## 5. The arithmetic test

To apply (3) there is no need to calibrate the absolute constant. Compute the ray group of (1), select any fourth-root character of exact local order four at $\mathfrak p$, factor the primes in the quadratic field $F$, and read (2). By the ambiguity just proved, the sign quotient for any pair of reflection primes is intrinsic. In particular for any two reflection primes $r_1,r_2\nmid6p$ ramifying in the same actual Cartan field on the integral branch, the identity
$$
              w_p(r_1)w_p(r_2)=\eta(r_1r_2)^{(p-1)/8}
$$
is required. Here the product character $\eta$ is unramified at those primes even though its two factors ramify. For $p\equiv1\bmod16$ this requires all signs to agree. For $p\equiv9\bmod16$ the same equality holds inside each residue class modulo $24$, and four primes representing all four possible classes must have positive total sign. All factors above $6p$ have been omitted throughout. The test does not assert that such ramification sets must contain two reflection primes.
