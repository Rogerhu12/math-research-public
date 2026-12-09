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
