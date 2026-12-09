# A second fixed Frey curve at every prime of the opposite endpoint of an original rational half

Let $p>37$ be an original exceptional prime in the negative-square branch with both quadratic fields $K=k=M=\mathbf Q(\sqrt{-3})$. Write $u=a^{2p}$, $v=b^{2p}$, where $a,b>0$ are relatively prime, prime to six, and distinct. Put $S=u^2-v^2$. Suppose the point $P_-=(-S,2uS)$ on $y^2=x^3-3S^2 x+2(u^2+v^2)S^2$ has a rational half. For $P_+$ interchange $a,b$. Use the **actual ordered** factorization $XY=b$ from [R2117](R2117-the-two-squarefree-pole-factors-and-the-fixed-five-isogeny.md). There is one integer $j=1$ or $5$ with

$$
                    3^j X^{4p}-Y^{4p}=2z^2,\qquad z>0.

$$
Changing the sign of $z$ twists the Frey curve and changes the reference sign together. The two *fixed rational curves* below have good reduction away from six:

$$
 E_*:y^2=x^3+4x^2+6x,\qquad E_\sharp:y^2=x^3-8x^2+18x .

$$
Write $t_q(A)=q+1-\#A(\mathbf F_q)$ for a good prime $q$, and $u_q=t_q(E_*)-t_q(E_\sharp)$.

**Theorem.** The normalized rational Frey curve on the original four-power equation has $p$-torsion isomorphic to $E_*[p]$ over $\mathbf Q$. It admits one rational Weierstrass model specializing to $E_\sharp$ at **all** primes $q\mid a$, simultaneously modulo $a^p$. At these primes

$$
 \begin{split}
 v_q(j(F)-j(E_\sharp))&=p\,v_q(a),\\
 (Y/X)^{4p}&\equiv 3^{j-2}\pmod {a^p},\\
 t_q(E_*)&\equiv t_q(E_\sharp)\pmod p .
 \end{split}                                                        \tag{1}

$$
The congruence in the middle is a single congruence in the units modulo the full modulus, with $3^{-1}$ interpreted there. In particular $3$ is a $4p$-th power in those units.

Every $q\mid a$ satisfies $q=1,11,13,23\bmod 24$. If $u_q\ne0$ then $q>p^2$; if also $q\ne13\bmod24$ then $q>4p^2$. Either threshold applies regardless of the sizes of the other prime factors of $a$ and $b$. At any smaller such prime the **integer** traces agree. In particular the fixed representation $E_\sharp[5]$ must have the rational five-isogeny eigenvalue of $E_*$ at that prime.

One can combine both ends without choosing local signs. Form the gcd of the finite list

$$
 \{u_q:q\mid a\}\ \cup\
 \{t_q(E_*):q\mid b,\ (-3/q)=-1\}\ \cup\
 \{t_q(E_*)^2-4:q\mid b,\ (-3/q)=1\}.                              \tag{2}

$$
The original $p$ divides this gcd. One may include $q-(-3/q)$ for every $q\mid ab$ in the same list. Keep zero entries with the usual convention $\gcd(0,m)=|m|$; the trace test gives no upper bound from a zero entry alone. The last two rows and the Tate signs are those of R2117. The first row and the *same signed integral specialization* giving it concern the other endpoint. They apply whether or not there is a missing neighbor rank, and do not presume an upper bound for the odd index of the half.

## 1. Recovering the two labeled factors, the global twist, and the jet at the other endpoint

We use the actual parametrization from [the three quadratic forms](../notes/2026-12-08-the-three-quadratic-forms-at-an-original-half-point.md), the [abscissa of the same odd multiple](../notes/2026-12-08-a-quartic-residue-at-the-other-endpoint-of-an-original-half-point.md) and the [ordered quartic factors, (3) and (4)](../notes/2026-12-08-two-prime-divisors-and-the-prime-index-of-an-original-rational-half.md). Choose relatively prime $c,d$ on the branch $AB/L^2=v/u>0$ and set

$$
 A=c^2+2cd+3d^2,\quad B=c^2-2cd-5d^2,\quad L=c^2-3d^2,\quad H=c^2+4cd+d^2 .

$$
Here $A>0$; the formulas below use $|B|$ and do not require a choice of sign for $H$. Put $e_2=v_2(L), e_3=v_3(L)$, each $0$ or $1$, and $\delta=2^{e_2}3^{e_3}$. The original coprime endpoint formulas are $|L|=\delta a^p,\ |AB|=\delta^2 b^{2p}$. If $e_3=0$ then $c$ is a unit at 3 and $c\not\equiv d\bmod3$, since $3\nmid AB$. If $e_3=1$ then $3\mid c$, $3\nmid d$. In either case $H\equiv B\equiv(c-d)^2\equiv1\bmod3$.

On the fixed scaled curve $y^2=x^3+243x$, the abscissa of the actual odd multiple is $A_0^2/B_0^2$, with

$$
                         B_0=b^p,\qquad A_0=3|H|/\delta .

$$
Indeed on the unscaled curve the abscissa is $H^2/(AB)$, with exactly the cancellation by $\delta$ described in the cited calculation; scaling the abscissa by nine gives the displayed expression. In particular $t=v_3(A_0)=1-e_3$, and the positive $z$ in R2117 is $A_0/3^t=|H|/2^{e_2}$. Let $C_0>0$ satisfy $C_0^2=A_0^4+243B_0^4$. The polynomial identities

$$
 2H^2=3A^2-B^2,\qquad H^4+3A^2B^2=((3A^2+B^2)/2)^2

$$
give $C_0=9(3A^2+B^2)/(2\delta^2)$. Thus the two positive coprime ordered factors from the cited (4) are

$$
 \frac{C_0+A_0^2}{3^{2t}}=\frac{27 A^2}{3^{2t}\delta^2}=3^j X^{4p},
 \qquad
 \frac{C_0-A_0^2}{3^{2t}}=\frac{9 B^2}{3^{2t}\delta^2}=Y^{4p},
 \qquad j=5-4t=1+4e_3 .

$$
All quantities being positive where roots are taken, this yields

$$
 X^{2p}=\frac{A}{2^{e_2}3^{2e_3}},\qquad
 Y^{2p}=\frac{|B|}{2^{e_2}},\qquad z/Y^{2p}=|H/B|.

$$
Since $Y^{2p}=1\bmod3$ and $H/B=1\bmod3$, the **rational** twisting parameter $e=(z/3)$ of R2117 equals the real sign $\operatorname{sgn}(H/B)$. So $ez/Y^{2p}=H/B$ exactly in $\mathbf Q$.

Write $F:y^2=x^3+4zx^2+2\cdot3^jX^{4p}x$. By R2117 $F^{(e)}[p]\simeq E_*[p]$. Twist by $e$ first and use the rational scaling $(x,y)=(Y^{2p}x',Y^{3p}y')$. Using $H+2B=3L$ and $A^2=3B^2-8BL+6L^2$, we obtain precisely

$$
 \begin{split}
 w&=L/B=\pm3^{e_3}(a/Y^2)^p,\\
 F(w):\quad y^2&=x^3+(-8+12w)x^2+(18-48w+36w^2)x .
 \end{split}                                                        \tag{3}

$$
At $w=0$ this is $E_\sharp$, with $j(E_\sharp)=-8000/81$. Every $q\mid a$ has $v_q(w)=p\,v_q(a)$, and all denominators in (3) are units modulo $a$. Thus the same model is congruent to $E_\sharp$ modulo $a^p$. Equating the $x$ coefficient with $2\cdot 3^j(X/Y)^{4p}$ gives the congruence in (1). Its exponent $j-2$ is either $-1$ or $3$, coprime to $4p$. Bézout in the unit group yields the stated $4p$-th power condition even for a composite modulus.

In (3) the expression $a_2^2-4a_4$ is identically $-8$, so

$$
 j(w)=-32\,\frac{(10-48w+36w^2)^3}{(18-48w+36w^2)^2},\qquad
 j'(0)=\frac{2^9\cdot5^2\cdot17}{3^5}.

$$
At each original $q\mid a$, $q\ge 2p-1> 17$ by the Tate condition. The derivative is a unit and the displayed function is integral in its Taylor expansion at zero there. This proves the equality of valuations in (1). Both curves are good, so (3) and the global $p$-module comparison give the signed trace congruence. No local comparison of unrelated choices of a square root occurs.

## 2. Small actual poles have equal integer traces on the two fixed curves

The identity $L=c^2-3d^2$ and $(c,d)=1$ show that $3$ is a square at each $q\mid a$; this also follows from (1). Thus $q=1,11,13,23\bmod24$. In the following elementary two-primary check, work first with $E_\sharp,E_*$. Both have rational two-point $(0,0)$; both full two-division fields are $\mathbf Q(\sqrt{-2})$. For the partner isogenous by that point the two fields are respectively $\mathbf Q(\sqrt2)$ and $\mathbf Q(\sqrt6)$, as follows from the isogeny formula $(a_2,a_4)\mapsto(-2a_2,a_2^2-4a_4)$. At the given $q$, $\sqrt2$ and $\sqrt6$ have the same splitting sign. If either two-division slot splits, both finite group orders are divisible by four, using the isogenous partners where appropriate. If neither splits, each curve has a unique rational two-point and this point has no rational half. For a half $(x,y)$, doubling to the point with abscissa zero requires $(x^2-a_4)^2=0$; here $18$ and $6$ are both nonsquares. The group orders in this case are both two modulo four. In every case their difference is $0\bmod4$. Consequently $4p\mid u_q$.

If $q\ne13\bmod24$, at least one of $(-2/q),(6/q)$ is $+1$. Use the marked fourth-division comparison from [R2117, Part II, “The two fourth-division comparisons”](R2117-the-two-squarefree-pole-factors-and-the-fixed-five-isogeny.md). On $G_{\mathbf Q(\sqrt{-2})}$ the original $F$ and $E_*^{(e)}$ have identical matrices modulo four in corresponding bases; on $G_{\mathbf Q(\sqrt6)}$ the identical statement holds for their designated two-isogenous partners. Twisting both sides by the same $e$ preserves it. In whichever slot splits at $q$, the two Frobenius matrices are the identity modulo two. For $g=I+2m$ of determinant $q$, the identity

$$
                       \operatorname{tr}g=1+q-4\det m

$$
shows that equality of the matrices modulo four implies equality of traces modulo eight. The model in (3) and its two-partner reduce to $E_\sharp$ and its partner modulo $q$. Trace is unchanged by the isogeny. This proves $8p\mid u_q$ in the indicated three residue classes. Hasse gives $|u_q|\le4\sqrt q$. For nonzero $u_q$ these divisibilities give the thresholds in the theorem; a rational prime cannot equal $p^2$ or $4p^2$.

The actual eigenvalue $c(q)\bmod5$ on the rational cyclic kernel of $E_*$ is supplied explicitly by R2117. Its values on $\{1,7\},\{3,5\},\{9,15\},\{11,13\}\bmod16$ are $1,3,4,2$, respectively. Whenever the threshold forces $u_q=0$, Frobenius on $E_\sharp[5]$ has characteristic polynomial

$$
                (T-c(q))(T-q/c(q))\pmod5 .

$$
This is a fixed five-division test at primes of $a$, even though that five-isogeny was originally defined on $E_*$. Lastly R2117's signed original Tate condition at every $q\mid ab$ and its semisimplified multiplicative Frey comparison at $q\mid b$ prove (2).

## 3. Independence of the two fixed residual systems

For every $p>37$ the joint image on $E_*[p],E_\sharp[p]$ is the full subgroup of $\mathrm{GL}_2(\mathbf F_p)^2$ with equal determinants. In particular the first trace condition in (2) imposes a genuine extra restriction even after arbitrary compatible solvable Galois conditions. Here the latter assertion concerns Frobenius classes; it does not assert any distribution among prime factors of an individual $a$.

Indeed the two $j$-invariants are $64/9$ and $-8000/81$, so neither curve has CM. Each of the displayed fixed models is multiplicative at three, since $v_3(c_4)=0$ and the respective discriminant valuations are two and four. As $p>37$, tame inertia contains a nonidentity transvection on each residual module. Neither has a rational cyclic $p$-isogeny by Mazur's theorem for non-CM curves over $\mathbf Q$. The images are irreducible. An irreducible subgroup of $\mathrm{GL}_2(\mathbf F_p)$ containing a transvection contains $\mathrm{SL}_2(\mathbf F_p)$: conjugate the transvection to one fixing another line, and take powers of these two elementary unipotents in a basis of the fixed lines. The determinant is cyclotomic and surjective. [Mazur, *Rational isogenies of prime degree*, Theorem 1 and the exceptional CM cases](https://www.math.columbia.edu/~goldfeld/Mazur-Goldfeld1978.pdf#page=2).

Let $J$ be the joint image. Its commutator maps onto both $\mathrm{SL}_2(\mathbf F_p)$. If this subdirect product were proper, Goursat's lemma and the simplicity of $\mathrm{PSL}_2(\mathbf F_p)$ would identify the two projective special-linear factors by an automorphism. Indeed the only proper normal subgroups of $\mathrm{SL}_2(\mathbf F_p)$ are central, and an isomorphism of nontrivial common quotients identifies their simple quotients. Every automorphism of $\mathrm{PSL}_2(\mathbf F_p)$ is conjugation by a projective matrix for prime $p$. After that conjugation the projectivization of the commutator would be the diagonal $\mathrm{PSL}_2$. Its normalizer in $\mathrm{PGL}_2(\mathbf F_p)^2$ is contained in the diagonal $\mathrm{PGL}_2$, because the centralizer of $\mathrm{PSL}_2$ there is trivial. Thus the two projective representations of the full group $J$ would be conjugate. At five, however, the trace is $-2$ on $E_*$ and zero on $E_\sharp$. For the latter its reduced cubic is $x^3+2x^2+3x\bmod5$, with six points including infinity. The invariant $\operatorname{tr}^2/\det$ differs modulo every $p>37$. This proves the claim about the commutator and then about $J$, by the common cyclotomic determinant.

The same prime shows that the two curves are not geometrically isogenous: $E_\sharp$ has supersingular reduction at five and $E_*$ has ordinary reduction there. Any solvable quotient of $J$ kills the perfect $\mathrm{SL}_2^2$ just found. Equivalently, in any compatible Frobenius fiber in an auxiliary solvable Galois extension, after the common determinant is fixed, the two special-linear factors remain independent. For instance at either possible determinant $d=1,-1\bmod p$ prescribed for an opposite-endpoint prime, the exact fraction of the determinant fiber satisfying the new equal trace is

$$
                 \frac{p^3-p-1-(d/p)}{(p^2-1)^2}.

$$
To verify the count, the number of matrices of determinant $d$ and trace $t$ is $p(p+(\frac{t^2-4d}{p}))$, including when the discriminant vanishes. Sum its square over $t$, using $\sum_t(\frac{t^2-4d}{p})=-1$ and $1+(d/p)$ zeros of the discriminant. The residue test and the integer bounds in §§1–2 concern every actual prime of the endpoint, independently of this group count.

For comparison, the degree-two $\mathbf Q$-curve over $\mathbf Q(\sqrt{-2})$ attached to $Y^{4p}+2z^2=3^j X^{4p}$ by the usual $(4,2,p)$ construction has a retained multiplicative prime at three. Both $X=Y=1$, $z=1$ and $X=Y=1$, $z=11$ solve the corresponding equations before requiring $X,Y>1$. In each case the associated curve $y^2=x^3+4x^2+2(1+\sqrt{-2}\,z)x$ is potentially multiplicative at three: above three, the two factors $1\pm\sqrt{-2}\,z$ are relatively prime with product $3^j$, and the standard $c_4$ is a unit at each place where the discriminant is not. Thus the coefficient-one modular argument eliminating the lower-level possibilities at three does not itself discard these non-CM reference systems. The signed second curve (3) instead uses the square endpoint of the actual half. [Bennett–Ellenberg–Ng, §2, (4) and Lemma 2](https://www.cs.uleth.ca/~nathanng/RESEARCH/BeElNgdraftFINAL.pdf).
## 4. The scalar test and the ordered factor at a split pole

These refinements retain the same global model (3). Write $[c]_q$ for the class of a nonzero $q$-adic number in the multiplicative group modulo $p$-th powers, written additively. For $q\mid ab$ split in $M$, one has $q=1\bmod p$ and

$$
                           4[2]_q+3[3]_q=0.                           \tag{4}

$$
Indeed the *original* curve has $j(C)=-432(u^2-v^2)^2/(uv)^2$. At $q$ it is a Tate curve after removing a quadratic sign. The decomposition group preserves the linear Cartan because $q$ splits in its quotient field $M$. The Cartan preserves the rational Tate line locally only through scalars: a Cartan element with an $\mathbf F_p$-eigenline is a scalar. After the sign is removed the Tate quotient is trivial, so the entire local representation is trivial, including at the inertia subgroup. Consequently its Tate parameter is a $p$-th power in $\mathbf Q_q$. The parameter is $j(C)^{-1}$ times an element of $1+q\mathbf Z_q$, a group on which taking $p$-th powers is bijective. For $q\mid a$ use $u^2-v^2\equiv-v^2$ up to such a principal unit, and for $q\mid b$ use $u^2$ instead. The factors $u,v,-1$ are $p$-th powers. This gives (4). In particular, at a split $q\mid a$, both $2$ and $3$ are $p$-th powers by (1). At an inert $q\mid ab$ rational unit residues have order prime to $p$, so this latter observation about units adds no test there.

For the rational Frey curve $F$, put $r=Y^{4p}/(3^jX^{4p})$. Its invariant is $j(F)=-64(1-4r)^3/r$, unchanged by the global twist. Let $t_F$ be its Tate parameter at a $q\mid b$, after removing its unramified split/nonsplit sign. Using (4) at a split $q$ now gives

$$
 [t_F]_q=
 \begin{cases}
 -12[2]_q+2j[3]_q=(9+2j)[3]_q,&q\mid X,\\
 -6[2]_q-j[3]_q=(9-2j)[3]_q/2,&q\mid Y .
 \end{cases}                                                        \tag{5}

$$
For the first line, $r^{-1}$ has positive valuation and $j(F)^{-1}$ equals $2^{-12}r^{-2}$ times a principal unit. For the second, $r$ has positive valuation and $j(F)^{-1}$ equals $-2^{-6}r$ times a principal unit. The contributions of $X,Y$ are $p$-th powers even when they are not units. The multipliers in (5) are all nonzero modulo $p>37$.

The fixed Frobenius $g_q$ of $E_*[p]$ at a split $q\mid b$ has repeated eigenvalue $\varepsilon_q=t_q(E_*)/2\bmod p$ in $\{1,-1\}$, by the original rational Frey comparison at this endpoint. After the unramified twist with Frobenius sign $\varepsilon_q$, the local mod-$p$ representation is precisely the split Tate representation for $t_F$. The $p$-th roots of unity are rational at $q$, so it is trivial exactly when $t_F$ is a $p$-th power. Equations (4)–(5) prove the exact equivalence

$$
 g_q=\varepsilon_q I\quad\Longleftrightarrow\quad
 3\in\mathbf F_q^{\times p}\quad\Longleftrightarrow\quad
 2,3\in\mathbf F_q^{\times p}.                                      \tag{6}

$$
In the scalar case the good reduction of the fixed unramified twist has all its $p$-torsion rational. Thus $p^2\mid q+1-\varepsilon_q t_q(E_*)$ and $(\sqrt q+1)^2\ge p^2$. As $q$ is prime, $q>(p-1)^2$. Hence at **every** split prime $q\mid ab$ below $(p-1)^2$, $3\in\mathbf F_q^{\times p}$ precisely when $q\mid a$. This reads the actual endpoint from the residue of the single rational unit $3$.

The squareclass of the Weil multiplier of any global identification $F^{(e)}[p]\to E_*[p]$ is $j$ in $\mathbf F_p^\times/\mathbf F_p^{\times2}$. At three both curves are split multiplicative: on $F^{(e)}$ the nodal coefficient has been multiplied by $e=(z/3)$, and on $E_*$ it is split. The respective minimal discriminant valuations are $2j,2$. On a common tame generator in compatible oriented Tate bases, inertia is given by the shears with these two entries, up to the same nonzero scalar. An intertwiner is upper triangular and has diagonal entries $A,D$ with $A(2j)=D(2)$. Its determinant has the claimed squareclass. In these Tate bases a common change of the convention for the Weil pairing affects neither multiplier. At every $q\mid a$ the identification of the integral model (3) with $E_\sharp$ on the residue fiber preserves the Weil pairing. The two fixed Frobenius matrices there are therefore actually conjugate with this **one** determinant squareclass. In particular a scalar matrix cannot be paired with a nontrivial Jordan block of the same trace.

There is a signed test also distinguishing the original ordered factors $X,Y$. For a split $q\mid b$ with $3\notin\mathbf F_q^{\times p}$, consider the local split Tate curve with parameter $q^p 3$, and the fixed good curve $E_*$ twisted locally by the unramified sign $\varepsilon_q$. Their $p$-modules are unramified with nonidentity unipotent Frobenius, so they are isomorphic as local representations. All such isomorphisms **from the auxiliary Tate module to the twisted $E_*[p]$** have the same Weil multiplier squareclass $c_q$: the centralizer of a nonidentity unipotent has square determinants. This is a test using only $p,q,3$ and the fixed curve. In particular it does not need the point that supplied the original half.

The two local split Tate modules with parameters $q^p 3,t_F$ have unipotent entries in the ratio $1:k$, where $k$ is the coefficient of $[3]_q$ in (5). This follows from the usual bases consisting of a $p$-th root of unity and a $p$-th root of the parameter; the Kummer map on the cyclic unit residue quotient is linear and detects the unramified Frobenius. The compatible Weil pairing in these two bases again makes the determinant squareclass of their intertwiner equal to $k$. Composing with the global identification, twisted on both sides by the same local sign, gives

$$
 c_q=
 \begin{cases}
 [\,j(9+2j)\,],&q\mid X,\\
 [\,j(9-2j)/2\,],&q\mid Y
 \end{cases}
 \quad\text{in }\mathbf F_p^\times/\mathbf F_p^{\times2}.           \tag{7}

$$
The classes in (7) differ if and only if $(154/p)=-1$ for $j=1$, or $(-38/p)=-1$ for $j=5$. Under the respective condition a *single* local computation at $q$ identifies the actual factor of $b$ that it divides, hence whether the order of the fixed lift $H=(6,12)$ doubles that of $G=(1,2)$ there (the $X$ case) or equals it (the $Y$ case). This applies in particular to every split $q\mid b$ below the preceding threshold. Equations (4)–(7) impose necessary conditions on the original parameters; arbitrarily large split primes and primes at which the two integer traces agree are included.
