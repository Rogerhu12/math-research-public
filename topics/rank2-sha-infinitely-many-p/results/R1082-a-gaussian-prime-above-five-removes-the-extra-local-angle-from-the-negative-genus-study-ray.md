# A Gaussian prime above five removes the extra local angle from the negative-genus study ray

**已证明。** 在 $(137/p)=(-7/p)=-1$ 的一条正密度研究素数射线上，完整标记读数的有理平移仍可取范数恰为 $p$。构造先在 $K$ 中乘入一个固定的 $5$ 上素理想，再在四元数代数中右除一个固定的高斯素数。两因子在 $5$ 的模核相同，因此该处的平移为整单位。在移动的 $\ell$ 处，右除的高斯单位逐字固定尖型输入。这样 $p$ 仍是唯一移动 Bruhat--Tits 树顶点的位置。

Take the maximal order of $B=(-1,-7)$, $I=\mathbb Q(i)$, $K=\mathbb Q(\sqrt{-959})$ and
$$
 A=28i+(3+4i)j,\qquad \iota_A(\sqrt{-959})=A .
$$
Use [the full marked cuspidal cubic](R1082-a-third-angular-coefficient-in-the-full-marked-cm-divisor-with-both-slots-in-the-genuine-cuspidal-type.md) and [the positive-ray rational translation](R1082-a-study-prime-principal-generator-realizes-the-complete-marked-cubic-by-a-global-translate-with-only-tame-study-angles.md) for the definitions of the two $32$ flags, the unique $137$ line, the two $7$ evaluations and the finite-type vector $w$ fixed by the split Gaussian torus at $\ell$.

### The two actual degree-five kernels

The prime $5$ splits in both $K$ and $I$. On the two $i$-eigenlines in the split quaternionic lattice at $5$, $j$ exchanges the lines with unit factors since $j^2=-7$ is a unit. The two off-diagonal entries of $A$ are these units times the two evaluations of $3+4i=(2+i)^2$. At exactly one of the primes of $I$ over $5$ this element has valuation two, and at the other it is a unit. The matrix of $A\bmod5$ is therefore triangular with precisely one nonzero off-diagonal entry. Its diagonal entries $28i$ and $-28i$ are distinct modulo $5$. Exactly one of the $i$-eigenlines is also an $A$-eigenline; denote it by $L_5$.

Select the split prime $\mathfrak r\mid5$ of $K$ corresponding to this eigensummand: an element with valuation one at $\mathfrak r$ and zero at its conjugate has kernel $L_5$ on reduction modulo $5$ in the maximal local lattice. Select $v\in\{2+i,2-i\}$ with the same kernel. Its norm equals $5$. Both selections are fixed once $A$ and the Gaussian frame are chosen.

### A ray of actual study primes

By the Chinese remainder theorem prescribe an invertible residue $b\in\mathcal O_K$ whose two split $2$-coordinates are $(1,3)$ modulo a sufficiently large fixed power of $2$, and with $b=1$ at fixed sufficiently deep levels over $7$ and $137$. Choose degree-one primes $\mathfrak p$ in the ray class $[(b)\mathfrak r^{-1}]$, away from the finitely many exceptions. The prime ideal theorem in the ray class field gives a positive-density set: degree-two prime ideals have density zero in the count by absolute norm, and at most two degree-one primes lie over a rational prime. There is an actual integral generator
$$
 (\pi)=\mathfrak p\mathfrak r,\qquad \pi\equiv b,\qquad N_{K/\mathbb Q}(\pi)=5p .
$$
It follows that $p\equiv7\bmod8$ and $p\equiv5^{-1}\bmod7,137$. As $(5/7)=(5/137)=-1$, quadratic reciprocity gives $(-7/p)=(137/p)=-1$. The research prime splits in $K$ and is inert in $I$.

In particular the study value of any fixed unramified quartic class character $\nu$ with $\nu^2=\chi_{137}\circ N_K$ is the constant $\nu(\mathfrak r)^{-1}=\pm i$. This follows from principality of $\mathfrak p\mathfrak r$, not from a congruence on complex absolute values. For an angular character $Z$ normalized by $d_\ell(\mathfrak p)=1$, the two local roots of the unramified weight-one theta series of $\nu Z^{d_\ell/2}$ are $\nu(\mathfrak r)^{-1} Z^{1/2}$ and its inverse, with $1/2$ taken in $\mathbb Z/p^a$. They remain distinct modulo the maximal ideal at each odd study prime in this range.

Set
$$
 g=\iota_A(\pi)v^{-1}\in B^\times(\mathbb Q).
$$
At $5$ each matrix $\iota_A(\pi),v$ has elementary divisors $(1,5)$ and the same kernel on reduction. Indeed the first has the prescribed valuations at the two split primes of $K$. For the lattice $L$ at $5$, $v^{-1}L$ is $L$ together with $5^{-1}$ times lifts of $\ker(v\bmod5)$. The first matrix sends this entire lattice into $L$. Hence $g\in\operatorname{End}(L)$, and $\det(g)=p$ is a $5$-unit, so $gL=L$. At $p$ it has elementary divisors $(1,p)$. It is an integral unit at all other finite places, and $\operatorname{nrd}(g)=p$ globally.

### The two Artin coordinates at the same moving prime

For each prescribed $d=p^a$, select a regular ring prime $\ell$ with the original splitting and Euler-unit conditions and impose $d_\ell(\mathfrak p)=1$, $d_\ell(\mathfrak r)=0$. In the original class-group Kummer construction one adds the ratio $\beta_r/\bar\beta_r$ with $\mathfrak r^{h_K}=(\beta_r)$ to the list of radicals whose symbol is trivial. All these old ratios are units at the two primes over $p$. The primitive study ratio has opposite valuations $1,-1$ there prior to adjoining $\mu_d$. The injection of $K^\times/K^{\times d}$ into $K(\mu_d)^\times/K(\mu_d)^{\times d}$ used in the original proof follows by inflation and the nontrivial prime-to-$p$ scalar acting on $\mu_d$. Thus one may prescribe the study rotation and fix this additional radical. In the resulting class-group quotient $h_K$ is a $p$-unit, so $d_\ell(\mathfrak r)=0$. The auxiliary fixed quadratic fields and exact cyclotomic depth are kept by the same original commutator argument. Regularity on $E_{137}[p]$ at $\ell$ uses $\ell$ split in $I$ and $\ell=-1\bmod p$, independently of the genus of the study prime.

One can additionally impose a primitive norm-one symbol of $\rho_{28}=(28+\sqrt{959})/(28-\sqrt{959})$. The argument of [the primitive-endpoint joint prescription](R1082-the-primitive-horizontal-endpoint-and-the-full-usual-selmer-prescription-at-one-regular-prime.md) applies even to the new ratio supported above $5$. Over the same $K$-prime the two primes of $KI$ give equal valuations on every element of $K^\times$ and valuations $2,-2$ on $\rho_{28}$. The torsion and cyclotomic base is unramified there by good reduction at $5$. Subtraction gives $d\mid4n$ for any relation involving $\rho_{28}^n$, so its entire Kummer direction is independent. The two inversions by rational Frobenius again let its square prescribe twice any desired translation.

If applying the usual first-order Selmer prescription, first choose this preliminary $\ell_0$ and then use the genuine mixed commutators which preserve all these abelian-over-$K(E[d])$ coordinates. Its local argument on the study primes uses the actual rational curve $E_{137}$, which still has good supersingular reduction. Over the unramified degree-$d$ extension the logarithm and integral normal basis give the same free local finite module. The unramified quadratic twist at $p$ is already part of this rational curve; if one transports to the Gaussian model its unramified quadratic field is disjoint from the degree-$d$ ring layer, and the square of study Frobenius has trivial genus sign. The original fixed negative eigenspace is the same curve of congruent number $7$. No rank-one period on a different curve is substituted here.

At $\ell$, the finite reduction of $v$ is a split Gaussian torus unit, so **in the actual common cuspidal frame**
$$
 M(g_\ell)w=M(\iota_A(\pi)_\ell)w .
$$
This holds at each nontrivial character and in the original truncated matrix ring. The second factor in $g$ was placed on the right for this reason. The angular label of the first factor is $t=\pm d_\ell(\mathfrak p\mathfrak r)=\pm1$ by the principal-ideal gluing convention. At the opposite parent the label changes sign. Thus if $k$ is the primitive endpoint angle just prescribed, the full marked cubic coefficient is again $2\gamma(A)h(h^2-1)k^2t$ up to the same common unit mass. Choosing $h=2$ gives a unit.

### Actual changes to the two evaluations at seven

In the right-translation identity at $x=1$ or $x=\jmath_7$, the inverse multiplier at $7$ is $x_7^{-1}v_7\iota_A(\pi)_7^{-1}x_7$. The ray makes the last factor, after conjugation, lie in the fixed normal congruence kernel. The torus unit from $v_7$ or $\bar v_7$ acts by the actual prescribed character on its line. At $137$ the same argument leaves $v_{137}$ in the split Gaussian unit torus, acting by its true unit character. These factors are $p$-units; their two $7$-marked values need not agree. At $5$ the entire multiplier fixes the spherical vector, by the common-kernel proof above.

At $2$ the tuple $(1,3)$ equals $(1,-1)$ modulo $4$. Hence $\iota_A(\pi)_2$ agrees modulo $4$ with a scalar unit times $A$, and $A=3j\bmod4\mathcal O_{B,2}$. Since $v_2\in\mathcal O_{I,2}^\times$, the right inverse multiplier sends the original $H_2$ toric line to its conjugate $H_2^c$ line. Here $1+4\mathcal O_{B,2}$ fixes the prescribed induced vector, as shown in the positive-ray calculation. Retain its actual translation scalar. It is a $p$-unit in the induced normalization: the compact Gaussian unit contributes a finite unit character, and the Iwasawa evaluation of the fixed $j$ at $2$ contributes only unit character values, powers of $2$ and the unramified values on the uniformizer. The latter for these theta characters are algebraic $p$-units at $2$.

The remaining changes are the one-neighbor translate at $p$ and the literal archimedean action of $g_\infty^{-1}$ at weight $\kappa-1$. The former decomposes by all $p+1$ characters of $\mathbb F_{p^2}^\times/\mathbb F_p^\times$ with denominator $p+1$. For the latter use the actual entries of $\iota_A(\pi)v^{-1}$, including $v^{-1}$ in the Gaussian diagonal and the common factor $p^{-(\kappa-1)/2}$ in the determinant-normalized symmetric power. Thus this negative ray has the same two changing types as the positive-ray transport, with a fixed conjugate compact line at $2$ and the explicit unit factors at $7,137$. Identification of a complete marked coordinate with the global Hecke projection remains a separate arithmetic question.
