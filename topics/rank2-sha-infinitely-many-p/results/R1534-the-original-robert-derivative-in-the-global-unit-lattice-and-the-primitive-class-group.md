# R1534 — 原Robert导数的全局单位饱和与本原类数

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-global-saturation-of-the-robert-derivative-and-a-primitive-class-number-quotient-at-inert-primes.md)。以下保留全部证明正文。

# The global saturation of the Robert derivative and a primitive class-number quotient at inert primes

Let $E/\mathbf Q$ be $y^2=x^3+225$ and let $K=\mathbf Q(\sqrt{-3})$. Fix the data of [the first global derivative](../notes/2026-12-09-the-first-global-derivative-of-the-twisted-elliptic-unit-and-the-two-mordell-weil-division-fields.md). For a sufficiently large good inert prime $p$, let $\mathcal O=\mathcal O_{K_p}$, let $\psi_p$ act on $T_pE$, and put $\chi=\bar\psi_p^{-1}$. Write $D_n$ for the degree $p^n$ layer of the anticyclotomic extension. Use the fields
$$
 L_n=K(\mathfrak f p^{n+1}),\qquad F_n=K(E[p^n])D_n,\qquad n\ge1,
$$
where $\mathfrak f$ is the conductor of $\psi$. Put $G=\operatorname{Gal}(F_n/K)=D\times B$, with $D$ of order prime to $p$ and $B$ the Sylow $p$-subgroup. Set $M=p^n$. The field $F_n$ is cut out in $L_n$ by the pair $(\chi\bmod M,j)$, where the surjection $j:G\to\mathbf Z/M$ records the chosen anticyclotomic generator. Indeed conjugation and inversion preserve the kernel of the action on $E[M]$. The restriction of $\chi$ to $D$ is faithful, and its Teichmüller lift gives an $\mathcal O$-valued character. In particular $D$ is cyclic. Its order $d=p^2-1$ follows from the full tame Lubin–Tate inertia action at $p$ and the description of $F_n$ by the pair above.

For $a\mid d$, let $F_{a,n}$ be the subfield of $F_n$ fixed by the subgroup of $D$ of order $d/a$. The full wild group $B$ occurs in every one of these subfields. Write $h(J)$ for the ordinary ideal class number of $J$. Put
$$
 k_n=\sum_{a\mid d}\mu(d/a)v_p(h(F_{a,n})).
$$
Let $Z_0=d_p e^*$ be the global first derivative in the primitive strict Mordell–Weil line, with integral $d_p\in\mathcal O$ as in the first global derivative, after its equation (9). Use $v_p(0)=+\infty$. We prove
$$
 k_n\ \ge\ 2\bigl(n+\min(n,v_p(d_p))\bigr).                         \tag{1}
$$
Hence a single $n$ with $k_n<4n$ proves that the whole usual group $\Sha(E/\mathbf Q)[p^\infty]$ is finite, and gives $v_p(d_p)\le\lfloor k_n/2\rfloor-n$. This uses the proved implication from $d_p\ne0$ to finiteness, with the finite valuation allowed by the [supersingular regulator comparison](../notes/2026-12-09-the-supersingular-mixed-regulator-and-the-signed-bockstein-of-the-coefficient-225-curve.md). The proof identifies two different divisibilities in the group of global units. 

## A unit on the smaller field

Choose once a split prime ideal $\lambda$ of $K$ away from $6\mathfrak f$, let $s=N\lambda$, and exclude the primes of this smoothing. Use the reciprocal standard Robert unit $u_n={}_\lambda\theta_{\mathcal E}(\alpha)^{-1}$ of the canonical CM pair of modulus $\mathfrak f p^{n+1}$, and put $v_n=N_{L_n/F_n}u_n$. These are global units since the modulus has more than one prime divisor. Replacing another fixed smoothing by $\lambda$ preserves $v_p(d_p)$ for all sufficiently large $p$. Indeed Kato's smoothing relation gives the quotient of the two multipliers at augmentation, each of the form $N\mathfrak a-\bar\psi(\mathfrak a)$, whose norm is a fixed nonzero integer up to a fixed denominator. This change does not depend on $n$.

Let
$$
 \eta=(\chi|_D)^{-1},\qquad e=e_\eta=|D|^{-1}\sum_{c\in D}\eta(c)^{-1}[c].
$$
Write $U(J)=\mathcal O_J^\times/\mu(J)$ and $\mathcal U=U(F_n)\otimes_{\mathbf Z}\mathcal O$. Let $\mathcal C=\mathcal O[G]v_n\subset\mathcal U$, in additive notation. The finite conductor of $\psi$ at $2,3,5$ survives in $\eta$. This follows by varying the local unit at each of these primes while fixing the $p$-part in CM reciprocity. Its values there have order dividing six, and none of these three inertia restrictions is trivial. The conductors at $2$ and $3$ and the character at $5$ were computed for this curve in [the fixed Hamilton–Robert comparison](../notes/2026-12-09-a-fixed-hamilton-shell-whose-isogeny-norm-gives-the-original-robert-function-on-the-curve-with-coefficient-225.md). At $p$, $\eta$ is nontrivial already on tame inertia. Consequently every complex character of $G$ faithful on $D$ is ramified at each prime dividing $\mathfrak f p$. Wild characters cannot cancel these prime-to-$p$ inertia characters.

For any such complex character $\nu$, the archimedean logarithmic Fourier coefficient of $v_n$ is nonzero. Norming to $F_n$ just collects the terms of the formula on $L_n$ over their cosets. Kato's formula gives the derivative $L'(0,\nu)$ multiplied by $s-\nu(\lambda)^{-1}$, using its Artin convention and the corresponding squared absolute value. Using the ordinary complex absolute value can instead contribute a factor of two. All Euler primes in the modulus are already in the conductor support. A nontrivial primitive finite-order Hecke character of an imaginary quadratic field has exactly a simple zero at zero by its functional equation and nonvanishing at one. In particular the group-ring map sending $1$ to $v_n$ is injective on the rational idempotent for all characters faithful on $D$, also after extending coefficients to $\mathcal O$. On the individual idempotent $e$ it gives
$$
                         e\mathcal O[G]\ \simeq\ e\mathcal C .        \tag{2}
$$
Here the target is the integral span of the specified conjugates. No saturation in $\mathcal U$ is used to establish (2). [Kato, §15.5, (15.5.1)](https://smf.emath.fr/system/files/filepdf/AST_2004__295__117_2.pdf#page=138). [Oukhaba, §2.3, (2.3)–(2.4)](https://doi.org/10.1023/A:1023667807218).

## Two vectors with different Kummer images

Write $S=\mathcal O/M$. Inside $eS[G]$ take
$$
 X=\sum_{g\in G}\chi(g)[g],\qquad Y=\sum_{g\in G}j(g)\chi(g)[g],
$$
using the actual characters and exponents modulo $M$. Both belong to the stated idempotent since $c$ acts on each by $\chi(c)^{-1}$ for $c\in D$. Their coefficient columns at $1$ and any $g$ with $j(g)=1$ have unit determinant. In particular they give a free direct summand $SX\oplus SY$ at the level of $S$-modules, and this remains true in $e\mathcal C/M$ by (2). Translation of $Y$ by a lift of $1\in\mathbf Z/M$ gives a unit multiple of $Y-X$.

Under multiplication by $v_n$ followed by reduction in $e\mathcal U/M$, $X$ maps to zero and $Y$ has exact order $p^{n-h}$, where $h=\min(n,v_p(d_p))$. To see this, expand corestriction and restriction of the original twisted unit. After inclusion into $L_n$ the $X$-expression is the restriction of the level-zero specialization of $z$, and this specialization is zero since $z=(\gamma-1)Z$ integrally. The negative $Y$-expression is the restriction of $Z_0\bmod M$ by (8)–(9) of the first global derivative. Indeed both $\chi(g)$ and $j(g)$ modulo $M$ are constant on a coset of $\operatorname{Gal}(L_n/F_n)$, so summing the conjugate units in each coset gives exactly $v_n$. Under the chosen basis of the Tate twist, the sum in $S$ records both integral coordinates of (9). There is no division by the number of elements of the kernel. The restriction of $Z_0\bmod M$ to $L_n$ has order $p^{n-h}$ by primitivity of $e^*$ and injectivity of restriction in that result.

These zero and order statements hold over $F_n$ itself. The field contains $\mu_M$. For $H=\operatorname{Gal}(L_n/F_n)$, inflation–restriction puts the kernel of restriction for ordinary Kummer classes in $\operatorname{Hom}(H,\mu_M)$. The $D$-action there is cyclotomic, because the full Galois group over $K$ is abelian. The old inertia at $2$ is trivial on $\mu_M$ and nontrivial under $\eta$, so application of $e$ kills this kernel. It also kills the $p$-power roots of unity in either field. Thus the use of units modulo roots of unity agrees with the two Kummer readings.

It follows that the kernel on $SX\oplus SY$ is exactly $SX\oplus p^{n-h}SY$. Division by $M$ in the torsion-free module $e\mathcal U$ identifies $(e\mathcal C\cap M e\mathcal U)/M e\mathcal C$ with $(e\mathcal U/e\mathcal C)[M]$. In particular
$$
 (\mathcal O/p^n)\oplus(\mathcal O/p^h)
              \ \lhook\joinrel\longrightarrow\
                      (e\mathcal U/e\mathcal C)[p^n].                 \tag{3}
$$
The first summand occurs even when $d_p$ is a unit. The length of the second inside this prescribed two-vector module is exact. 

## The rational tame projection of the ordinary class group

Let $P$ denote the rational idempotent on $D$ for characters of exact order $d$. It is a sum, with Möbius coefficients, of averaging idempotents for the subgroups of $D$. In particular $P\in\mathbf Z_{(p)}[D]$. Put $A(J)=\mathrm{Cl}(J)[p^\infty]$. For any subgroup $H\subset D$, restriction identifies $A(F_n^H)$ with $A(F_n)^H$, by the two norm–restriction identities and $p\nmid|H|$. Splitting the $\mathbf Z_p[D]$-module by exact tame orders and taking Möbius inversion therefore gives
$$
                        k_n=v_p\#P A(F_n).                            \tag{4}
$$
There is an exact equality of indices over $\mathbf Z_p$,
$$
 k_n = v_p[P(U(F_n)\otimes\mathbf Z_p):
                      P\mathbf Z_p[G]v_n].                           \tag{5}
$$
We give the determinant argument since $p$ divides the wild degree.

For $J/K$ one of the subfields, use the degree-zero lattice $W_J=\ker(\mathbf Z[\operatorname{Gal}(J/K)]\to\mathbf Z)$ at the complex places above the chosen embedding of $K$. The log map has coordinates $\log|\sigma u|^2$ ordered by $\sigma^{-1}$. Its determinant on $U(J)$ in a lattice basis of $W_J$ is the usual regulator, with the usual absolute sign. For $H\subset D$ the inclusion $W_{F_n^H}\to W_{F_n}^H$ repeats each coordinate $|H|$ times and is an integral isomorphism. The same inclusion on units modulo roots of unity becomes an isomorphism onto invariants over $\mathbf Z_{(p)}$, by the norm and $p\nmid|H|$. These inclusions intertwine the logarithm maps exactly. Choose lattice bases for the exact tame-order summands after localization at $p$ and use the same bases for the corresponding summands of every fixed space. Changes from these bases to integral bases have rational determinants that are units at $p$. Accordingly the regulator determinant on $P$, relative to $PW_{F_n}$, equals
$$
                \prod_{a\mid d}\operatorname{Reg}(F_{a,n})^{\mu(d/a)}
$$
up to a positive rational $p$-unit. Only subgroups of $D$ have been averaged. In particular the repeated coordinates and basis changes introduce no division by $|B|$.

The analytic class number formula at zero, applied to all $F_{a,n}$ and combined with the same Möbius coefficients, identifies the absolute product of $L'(0,\nu)$ for all $\nu|_D$ faithful with
$$
                \prod_{a\mid d}
        \left(\frac{h(F_{a,n})\operatorname{Reg}(F_{a,n})}
                        {|\mu(F_{a,n})|}\right)^{\mu(d/a)} .
$$
The factors from $K$ cancel since $d>1$. The roots-of-unity product is a $p$-unit since its $p$-primary module has trivial old inertia at $2$ and its faithful tame projection is zero. One can also see this by applying the subgroup invariant calculation to the finite module of $p$-power roots.

On $P$ we have $P W_{F_n}=P\mathbf Z_{(p)}[G]$ after localization, since $P$ kills augmentation. Multiplication by the logarithm vector of $v_n$ on this regular summand has determinant the product of its Fourier coefficients. All its smoothing factors are units at $p$, on the entire rational projection: $\eta(\lambda)$ reduces, up to the choice of inverse character, to $\bar\psi(\lambda)$ or its inverse. The Frobenius of a split $\lambda$ is nonreal; hence for all sufficiently large inert $p$ its reduction lies outside $\mathbf F_p^\times$. Raising it to any exponent coprime to $d$ preserves its nontrivial image in $\mathbf F_{p^2}^\times/\mathbf F_p^\times$. The wild character reduces to one, whereas $s$ reduces to $\mathbf F_p^\times$. Thus no difference $s-\nu(\lambda)^{-1}$ in the full determinant is divisible by $p$. Comparing the two determinants proves (5). This comparison uses a single rational tame projection, without asserting a character-by-character Gras formula in a wildly ramified group.

The characters $\eta$ and $\eta^p$ form a two-element orbit over $\mathbf Q_p$ since tame inertia has order $p^2-1$. Their joint integral idempotent over $\mathbf Z_p$ has coefficient ring $\mathcal O$. Extending scalars to $\mathcal O$ splits it into two conjugate factors, one equal to $e$. Thus the $\mathbf Z_p$-length contributed by this orbit in (5) is twice the $\mathcal O$-length of the $e$-factor in (3). This proves (1). Equality of the two total orders in (4)–(5) does not transfer the elementary divisors in (3) to the class group.

For comparison, strict Selmer classes already furnish unramified homomorphisms on division fields. A lower bound for class numbers in the case of an extra Selmer dimension alone need not distinguish the Robert derivative. Here the specific classes $X,Y$ distinguish its valuation even in the finite-primary case. An upper bound $k_n<4n$ for an unbounded set of study primes has not been established.


## 补证：原Robert角色的实际类群Fitting线性系数

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-linear-coefficient-of-the-class-group-fitting-ideal-at-the-original-robert-character.md)。以下保留全部证明正文。

# The linear coefficient of the class-group Fitting ideal at the original Robert character

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $p$ be a sufficiently large inert prime. Take the original CM character $\psi_p$, the twist $\chi=\bar\psi_p^{-1}$ and the generator of the anticyclotomic extension used in [the global Robert derivative](../notes/2026-12-09-the-first-global-derivative-of-the-twisted-elliptic-unit-and-the-two-mordell-weil-division-fields.md). Write $Z_0=d_p e^*$ for its integral value in the primitive strict Mordell–Weil line. We allow $d_p=0$, with valuation $+\infty$. For each $n\ge1$ put
$$
 M=p^n,\quad \mathcal O=\mathcal O_{K_p},\quad S=\mathcal O/M,\quad
 F_n=K(E[M])D_n,\quad
 \operatorname{Gal}(F_n/K)=D\times B,
$$
where $D_n$ is the degree-$M$ anticyclotomic layer, $D$ has order $p^2-1$, and $B$ is the Sylow $p$-subgroup. Write $\eta=(\chi|_D)^{-1}$ with its Teichmüller lift, $e=e_\eta$, $R=\mathcal O[B]$ and
$$
 A_n=e\bigl(\mathrm{Cl}(F_n)\otimes_{\mathbf Z}\mathcal O\bigr).
$$
Here $\mathrm{Cl}$ is the ordinary ideal class group. Let $j:B\to\mathbf Z/M$ give the exponent in $\operatorname{Gal}(D_n/K)$, and put $\zeta=\chi|_B\bmod M$. In the dual-number specialization
$$
 T=S[\epsilon]/(\epsilon^2),\qquad
 \Theta:R\longrightarrow T,\qquad b\longmapsto
                 \zeta(b)^{-1}(1+j(b)\epsilon),
$$
one has the exact equality
$$
 \operatorname{Fitt}^0_T(A_n\otimes_{R,\Theta}T)
        =(p^{\min(n,v_p(d_p))}\epsilon).                         \tag{1}
$$
In particular the whole usual group $\Sha(E/\mathbf Q)[p^\infty]$ is finite if this specialized Fitting ideal is nonzero for one $n$. This follows from $d_p\ne0$ and [the supersingular regulator comparison](../notes/2026-12-09-the-supersingular-mixed-regulator-and-the-signed-bockstein-of-the-coefficient-225-curve.md). All levels are available in (1), so a finite positive valuation of $d_p$ is detected. At $n=1$ there is also a criterion expressed only in terms of the dimension of a class group over its residue field.

## The individual component at the wild finite level

Put $U=e((\mathcal O_{F_n}^{\times}/\mu(F_n))\otimes_{\mathbf Z}\mathcal O)$. Choose a fixed split prime ideal $\lambda$ away from $6\mathfrak f$ for smoothing, where $\mathfrak f$ is the CM conductor, and set $s=N\lambda$. Write $v$ for the $e$-projection of the norm to $F_n$ of the reciprocal standard Robert unit of modulus $\mathfrak f p^{n+1}$. Use additive notation in $U$. Then
$$
 J=\operatorname{Fitt}^0_R(A_n)
       =\{f(v): f\in\operatorname{Hom}_R(U,R)\}.                  \tag{2}
$$

Apply Burns, Sakamoto and Sano with their tame extension $L=K(E[p])$, their abelian $p$-extension $F=F_n^D$ and tame character $\eta$. Their composite is $F_n$. The coefficient ring generated by $\eta$ is $\mathcal O$ by full tame Lubin–Tate inertia. Take all ramified places together with the unique complex place, so $r=1$ and the set has more than one element. At each of $2,3,5$ the CM character on inertia is of nontrivial prime-to-$p$ order. At $p$ its residue character is faithful on the tame inertia quotient of order $p^2-1$. These checks were made in [the global saturation calculation](../notes/2026-12-09-the-global-saturation-of-the-robert-derivative-and-a-primitive-class-number-quotient-at-inert-primes.md). In particular $\eta$ is distinct from the trivial and cyclotomic residue characters, and $L$ is not contained in $K(\mu_p)$, as is also seen at $2$. The extension $F/K$ can ramify only at $p$, which does not split completely in $L$. The complex place splits. This verifies Hypothesis 2.9 and the extra alternative in Corollary 3.6. One may use the maximal abelian pro-$p$ extension in the auxiliary Euler system. The class number of $K$ is one. In this imaginary quadratic case Rubin–Stark is unconditional by Remark 3.10. The finite-place permutation summands for the primes in the modulus and the $p$-power roots of unity have zero $e$-projection, so the theorem uses the ordinary units on this component. [Burns–Sakamoto–Sano, Example 2.3, Hypothesis 2.9 and Corollary 3.6(i)](https://arxiv.org/pdf/1903.09509).

Their Example 2.3(ii)–(iii) identifies the rank-one Rubin–Stark element with the norm of Kato's smoothed elliptic unit divided by $\sigma_\lambda-s$. In this formula their modulus is the conductor of $F_n$ times an ideal supported on the ramified primes with injective reduction of $\mu(K)$. We can choose that ideal with prime support exactly $2,3,5,p$. Every prime in this support is already ramified in $F_n$. Passing through a common multiple of this modulus and $\mathfrak f p^{n+1}$ gives the same norm to $F_n$ by Kato's distribution relation, since the two smaller moduli have the same prime support. Changing a primitive CM mark translates by a group element, and reciprocal conventions give the additive factor $-1$. The smoothing element is a unit in $R$: modulo $(p,I_B)$ its first term is the tame value at $\lambda$. It reduces, up to inversion according to the Artin convention, to $\bar\psi(\lambda)$ or its inverse. As $\lambda$ splits with nonreal generator, this lies outside $\mathbf F_p$ for all sufficiently large inert $p$, whereas $s$ lies in $\mathbf F_p$. Thus the projected Rubin–Stark element and $v$ generate the same $R$-submodule. This comparison works simultaneously for all $n$. [Kato, §§15.4–15.5](https://smf.emath.fr/system/files/filepdf/AST_2004__295__117_2.pdf#page=138).

The term “image” in Corollary 3.6 means evaluation against the exterior dual. Here its degree is one. More explicitly, taking the identity coefficient identifies $\operatorname{Hom}_R(U,R)$ with $\operatorname{Hom}_{\mathcal O}(U,\mathcal O)$. The inverse sends $\ell$ to
$$
 f_\ell(u)=\sum_{b\in B}\ell(b^{-1}u)b .
$$
Since $U$ is finite free over $\mathcal O$, double duality identifies the degree-one exterior bidual with $U$, and reduction modulo $M$ preserves detection of additive orders by this full family of maps. Applying the evaluation formula of Corollary 3.6(i) gives (2).

## The two coefficient vectors

In $S[B]$ put $X=\sum_b\zeta(b)b$ and $Y=\sum_b j(b)\zeta(b)b$. Their versions summed over $D\times B$ act on $U/M$ as $|D|X,|D|Y$. The factor $|D|$ is a unit. The two integral Kummer calculations of the global saturation result give
$$
 Xv=0,\qquad \operatorname{ord}_{U/M}(Yv)=p^{n-h},\qquad
 h=\min(n,v_p(d_p)).                                               \tag{3}
$$
In particular (3) includes $Yv=0$ for $h=n$. For the first equality the corestricted original twisted class specializes to zero. For the second, its finite group derivative restricts to $-Z_0\bmod M$, retaining both integral coordinates. Both characters are constant on the group of the original ray field over $F_n$, so collecting conjugates gives precisely the norm used in $v$. On $e$ the kernel of subsequent restriction vanishes because its possible $\mu_M$-valued homomorphisms are cyclotomic on old inertia. This is the point at which the Mordell–Weil coefficient enters (1).

Write $\Theta(r)=\rho(r)+\partial(r)\epsilon$. Translating the two finite sums gives in $S[B]$
$$
 rX=\rho(r)X,\qquad rY=\rho(r)Y-\partial(r)X.                     \tag{4}
$$
The identity coefficient of $X$ is one. For every $f\in\operatorname{Hom}_R(U,R)$ the first equality in (3) gives $\rho(f(v))=0$. The second identity in (4) now gives $f(Yv)=-\partial(f(v))X\bmod M$. The duality above detects the full additive order of $Yv$; conversely every $f(Yv)$ has order dividing that of $Yv$. Thus the coefficients $\partial(f(v))$ generate exactly $p^h S$ by (3). It follows that $\Theta(J)=(p^h\epsilon)$ as an additive image and as an ideal of $T$. Zeroth Fitting ideals commute with arbitrary base change by the presentation-minors formula. This proves (1).

## The bottom anticyclotomic layer

For $n=1$ one has $F_1=K(E[p])D_1$, $B\simeq C_p$ and $\zeta=1$. Put $k=\mathbf F_{p^2}$ and choose $\gamma$ with $j(\gamma)=1$. Then $k[B]=k[t]/(t^p)$, $t=\gamma-1$, and the specialization sends $t$ to $\epsilon$. As a $k[t]$-module $A_1/p$ is a direct sum of cyclic blocks $k[t]/t^{l_i}$, with $1\le l_i\le p$. Over $k[B]$ its zeroth Fitting ideal is $(t^{\sum_i l_i})$; a length-$p$ block contributes the zero ideal, as it should for a free block. Since $\sum_i l_i=\dim_k A_1/p$, (1) gives
$$
 \dim_k A_1/p\ge1,\qquad
 \dim_k A_1/p=1\quad\Longleftrightarrow\quad d_p\in\mathcal O^\times .
                                                                    \tag{5}
$$
The tame division field alone gives the class-group bounds of De, Majumdar and Mondal for the residual Selmer rank. Their Theorem 3.2 uses $K(E[p])$. Formula (5) uses the larger field with the degree-$p$ anticyclotomic layer and measures the original derivative. A uniform estimate giving a nonzero ideal in (1) for unboundedly many study primes remains open. [De–Majumdar–Mondal, Theorem 3.2](https://arxiv.org/pdf/2412.13022).


## 补证：原division域的高阶Fitting理想与整个通常主部有限

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-first-two-higher-class-group-fitting-ideals-on-the-division-fields-and-finiteness-of-the-whole-usual-primary-group.md)。以下保留全部证明正文。

# The first two higher class-group Fitting ideals on the division fields and finiteness of the whole usual primary group

Let $E/\mathbf Q$ be $y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $p$ be a sufficiently large good inert prime. Write $\mathcal O=\mathcal O_{K_p}$, $S_n=\mathcal O/p^n$, $V_n=K(E[p^n])$ and $G_n=\operatorname{Gal}(V_n/K)$. Let $\psi_n:G_n\to S_n^\times$ give the action on $E[p^n]$ in a CM basis. Use the ordinary ideal class group of $V_n$ and form the finite $S_n$-module
$$
 C_n=S_n\otimes_{\mathbf Z[G_n],\,\psi_n}\mathrm{Cl}(V_n).
$$
These fields require only the $p^n$-division points of $E$. The [anticyclotomic tangent of the class-group Fitting ideal](../notes/2026-12-09-the-linear-coefficient-of-the-class-group-fitting-ideal-at-the-original-robert-character.md) used an extra anticyclotomic layer and a derivative of the zeroth ideal. Here the first and second higher ideals at the character value test finiteness, allowing an arbitrary finite nonzero primary subgroup.

Write $b=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$. There is a finite $\mathcal O$-module $D_p$ for which, at every $n\ge1$, the elementary divisors of $C_n$ are those of
$$
                 S_n^{\,1+b}\ \oplus\ D_p[p^n].                    \tag{1}
$$
Let $m_p$ be the $\mathcal O$-length of the cokernel of $E(K)\otimes\mathbf Z_p\to E(K_p)^{\wedge p}$, where the target denotes $p$-adic completion. If $b=0$, then
$$
        \operatorname{length}_{\mathcal O}D_p
             =m_p+\log_p\#\Sha(E/\mathbf Q)[p^\infty].              \tag{2}
$$
In particular each of the following conditions on this same $p$ is equivalent to finiteness of the whole usual primary group:
$$
\begin{aligned}
 &\exists n\ge1:\quad \operatorname{Fitt}^1_{S_n}(C_n)\ne0,\\
 &\exists n\ge1:\quad \operatorname{Fitt}^2_{S_n}(C_n)\ne0,\\
 &\exists n\ge1:\quad \operatorname{length}_{\mathcal O}C_n<3n,\\
 &\exists n\ge1:\quad \dim_{\mathcal O/p}(p^{n-1}C_n)\le2 .
\end{aligned}                                                       \tag{3}
$$
If the group is finite, the first ideal at all sufficiently large $n$ is generated by $p^{m_p+\log_p\#\Sha(E/\mathbf Q)[p^\infty]}$. In particular the first alternative in (3) accepts a strictly positive valuation.

## Class field theory at every integral depth

Put $W_n=E[p^n]$. Define $\operatorname{Sel}_{\rm str}(K,W_n)$ by imposing the usual Kummer conditions away from $p$ and zero localization at $p$. Restriction to $V_n$, followed by unramified reciprocity, gives
$$
 \operatorname{Sel}_{\rm str}(K,W_n)
     \simeq\operatorname{Hom}_{G_n}(\mathrm{Cl}(V_n),W_n)
     \simeq\operatorname{Hom}_{S_n}(C_n,S_n).                      \tag{4}
$$
For the initial descent from absolute cohomology, the $p$-adic CM character makes $G_n$ abelian and its tame inertia at $p$ contains a scalar $a$ with $a-1$ invertible on $W_n$. This element kills $H^i(G_n,W_n)$ through $a-1$ for $i>0$, so inflation–restriction gives an isomorphism with the equivariant continuous homomorphisms out of the absolute Galois group of $V_n$.

At the place over $p$, restriction of a strict class is zero. In the other direction, an equivariant homomorphism unramified upstairs factors locally through the unramified residue Galois group, on which the decomposition group acts trivially by conjugation. Its target has zero invariants under the tame scalar. Thus it vanishes locally upstairs and the same cohomological argument on the local decomposition group gives zero localization downstairs. At a place of good reduction away from $p$ the division field is unramified, so the inertia condition is unchanged by passing to $V_n$. The local Kummer image there equals the unramified subgroup: reduction has $p$-divisible formal kernel, and over the finite residue field Lang's theorem gives the unramified Kummer classes. At a bad place over $2,3,5$ a tame-order CM scalar acting nontrivially on $E[p]$ occurs in the inertia image (its order is prime to $p$, including at $3$). Hence $W_n$ and its Tate dual both have zero local invariants. The prime-to-$p$ local Euler characteristic and local duality give $H^1(K_v,W_n)=0$. This treats both directions at all bad places. These verifications prove (4), including for $n>1$ when $|G_n|$ is divisible by $p$. For the representation and the old inertia characters see [the finite division-layer calculation](../notes/2026-12-09-the-global-saturation-of-the-robert-derivative-and-a-primitive-class-number-quotient-at-inert-primes.md). At $n=1$ the corresponding CM class-group comparison and rank-parity formula are also given by [De–Majumdar–Mondal, Theorem 3.2](https://doi.org/10.1016/j.jpaa.2026.108222).

The finite strict group in (4) identifies with the $p^n$-torsion of $\mathcal S_{\rm str}$, the kernel of localization at $p$ in the discrete usual $\mathcal S=\operatorname{Sel}_{p^\infty}(E/K)$. Indeed $E(K)[p^\infty]=E(K_p)[p^\infty]=0$ by the same tame scalar. This identifies the finite- and infinite-coefficient global and $p$-local Kummer diagrams on $p^n$-torsion. At every other place, the kernel of the map in cohomology caused by local torsion is included in the finite Kummer image by the Kummer exact sequences. Consequently the preimage of the infinite Kummer condition is precisely the finite one.

## The local index and the finite elementary divisors

The Mordell–Weil group has $\mathcal O$-rank two after tensoring with $\mathbf Z_p$. The rational curve has rank two, and the $-3$ quadratic twist is rationally $3$-isogenous to $E$. Complex conjugation separates the two rational summands, and the CM action pairs them. At the unique place above $p$ the completed local group is free of $\mathcal O$-rank one: $\#E(\mathbf F_{p^2})=(p+1)^2$ and the formal logarithm identifies the formal points with a rank-one $\mathcal O$-lattice for $p>3$. A nontorsion global point has nonzero local logarithm, so $m_p$ is finite. These statements also occur in [the first global Robert derivative](../notes/2026-12-09-the-first-global-derivative-of-the-twisted-elliptic-unit-and-the-two-mordell-weil-division-fields.md).

For the usual primary group, restriction and corestriction decompose $\Sha(E/K)[p^\infty]$ as a $\mathbf Z_p$-module into the primary groups over $\mathbf Q$ of $E$ and its quadratic twist by $-3$. This follows from the two idempotents for $\operatorname{Gal}(K/\mathbf Q)$ and compatibility with the local conditions. The degree-three isogeny identifies the two groups for $p>3$. Their orders at every finite truncation are therefore the same. In particular the $\mathcal O$-corank over $K$ is $b$, and when finite its $\mathcal O$-length is $\log_p\#\Sha(E/\mathbf Q)[p^\infty]$.

By the global Kummer exact sequence $\mathcal S$ has $\mathcal O$-corank $2+b$. The image of its Mordell–Weil divisible subgroup under localization is the full divisible local Kummer line, since the integral local image has finite index. Hence $\mathcal S_{\rm str}$ is cofinitely generated of $\mathcal O$-corank $1+b$. Define $D_p$ to be its quotient by its maximal divisible subgroup. Over this discrete valuation ring the divisible subgroup is injective, so the elementary divisors of its $p^n$-torsion are those on the right of (1). The duality over $S_n$ in (4) preserves these elementary divisors, proving (1).

When $b=0$ the kernel on the Mordell–Weil divisible subgroup has one divisible summand and a finite summand of length $m_p$: in integral bases the local row is $(p^{m_p},0)$ up to a unit. Surjectivity onto the divisible local line gives an exact sequence from this kernel to $\mathcal S_{\rm str}$ with quotient $\Sha(E/K)[p^\infty]$. A divisible subgroup mapping to a finite group is zero in that group, so the two maximal divisible subgroups coincide. Passing to the finite quotients proves (2). At every $n$, without assuming finiteness, one also gets directly from finite Kummer and the local image
$$
 n+\log_p\#\Sha(E/\mathbf Q)[p^n]
 \ \le\ \operatorname{length}_{\mathcal O} C_n
 \ \le\ n+\min(m_p,n)+\log_p\#\Sha(E/\mathbf Q)[p^n].
                                                                    \tag{5}
$$

Finally the $p$-parity theorem for elliptic curves over $\mathbf Q$ gives even $p^\infty$-Selmer corank here because the root number is $+1$. Thus $b$ is even. If $b>0$, at least three full $S_n$-summands occur in (1) at every $n$; they force the four alternatives in (3) to fail. If $b=0$, one full summand remains and the sum of the lengths of all the others is bounded by (2). Taking $n$ greater than this sum gives all four strict tests in (3). The presentation by elementary divisors gives the specified eventual value of the first higher ideal. This proves (3). [Dokchitser–Dokchitser, Theorem 1.10 with base field $\mathbf Q$](https://arxiv.org/pdf/0906.1815).

## The Euler-system ideals measured by the two tests

Write $D$ and $B$ for the prime-to-$p$ and $p$-primary factors of $G_n$, take the Teichmüller lift $\eta'$ of $\psi_n|_D$, and put $R=\mathcal O[B]$. Let $A=e_{\eta'}(\mathrm{Cl}(V_n)\otimes\mathcal O)$. Then $C_n=S_n\otimes_R A$, with the scalar map $b'\mapsto\psi_n(b')$. Fitting ideals commute with this specialization in every index. The rank-one Burns–Sakamoto–Sano theorem identifies $\mathrm{Fitt}^i_R(A)$ with their $I_i$ of the regulator preimage of the derived elliptic Rubin–Stark system, for $i=1,2$. Here one uses $L=K(E[p])$, $F=V_n^D$, and the data checked for the anticyclotomic tangent above, with the coefficient conjugate $\eta'$ and without the extra anticyclotomic layer. The nontrivial old inertia and the full tame inertia at $p$ again verify Hypothesis 2.9, $|S|>1$ and $L\not\subset K(\mu_p)$. Example 2.3 and Remark 3.10 identify the original elliptic system unconditionally. Therefore the first two alternatives in (3) apply to these global higher ideals after the actual character specialization. Their definition uses all the auxiliary components in the indicated order. Producing a nonzero specialization for an unbounded set of study primes, or independently bounding the large elementary divisors of $C_n$ on such a set, remains open. [Burns–Sakamoto–Sano, Corollary 3.6(i)](https://arxiv.org/pdf/1903.09509).
