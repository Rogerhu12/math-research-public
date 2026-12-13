# R2970 — A primitive cubic-twist point inside the original division fields and vanishing of the whole class group on their native cubic wild tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-primitive-cubic-twist-point-inside-the-original-division-fields-and-vanishing-of-the-whole-class-group-on-their-native-cubic-wild-tower.md)。以下保留全部证明正文。

# A primitive cubic-twist point inside the original division fields and vanishing of the whole class group on their native cubic wild tower

Let $K=\mathbf Q(\zeta_3)$, $E:y^2=x^3+225$, and $D_a=K(E[p^a])$. There are $\gg_\epsilon X^{2/3-\epsilon}$ primes $p\le X$, all $-1\bmod9$, for which the following hold simultaneously.

1. The unique cubic subfield of $D_1/K$ is $J=K(\sqrt[3]p)$. On $E$ there is a nontorsion point $B$ in its real cubic subfield $F=\mathbf Q(\sqrt[3]p)$. It is a cubic eigenvector over $J$ and its formal parameter at $p$ is a uniformizer of that tame cubic extension. The corresponding rational point on $E_p:y^2=x^3+225p^2$ is explicit. The two curves have the **same division field at every depth**. The Kummer extension of $B$ over $D_a$ has the whole translation group $E[p^a]$, and is totally ramified at the study prime.
2. Put $\Delta=(\mathcal O_K/p)^\times$, embedded by Teichmüller lifts in the Cartan at all levels, and let $\Delta'$ be its index-three subgroup. At **every** $a\ge1$ the native field $U_a=D_a^{\Delta'}$ has trivial entire $p$-class group, hence no nontrivial everywhere unramified pro-$p$ extension. Equivalently the $\Delta'$-invariant part of $\operatorname{Cl}(D_a)[p^\infty]$ vanishes. In particular the trivial and the two cubic tame characters all vanish in every wild layer. No external radical has been added to $D_a$.

The original weight-one elliptic character is nontrivial on $\Delta'$, so this upper bound does not yet include the component that controls the original usual primary group.

## A point of exact local depth one in the tame cubic field

The prime-value theorem of Heath-Brown and Moroz used in R2966 gives primes
$$
             p=A^3+30B_0^3,\qquad p\equiv-1\bmod9,
             \qquad A,B_0\asymp p^{1/3}.
$$
For example take $A\equiv-1\bmod9$, $B_0\equiv0\bmod9$ in their positive box. The form is primitive and irreducible; there is no fixed prime divisor on this progression, since it is a unit at three and $(1,0)$ can be realized modulo every other prime. Theorem 2 of their 2004 paper gives distinct primes $\gg V^2/(\log V)^C$ with the two variables of order $V$ and $p\asymp V^3$. Neither variable is divisible by $p$. The identity
$$
    P_p=(-30AB_0,\ 15(A^3-30 B_0^3))\in E_p(\mathbf Q)
$$
follows by squaring and substituting $p=A^3+30B_0^3$. Set $\varpi=\sqrt[3]p$ real. Untwisting by $(x,y)\mapsto(x/\varpi^2,y/p)$ gives a point $B\in E(F)$ with
$$
 t(B)=-x(B)/y(B)=\frac{2AB_0\varpi}{A^3-30 B_0^3}.
$$
This has valuation one in the uniformizer $\varpi$ since the denominator reduces to $-60B_0^3\bmod p$. An automorphism taking $\varpi$ to $\zeta_3\varpi$ acts on $B$ by $(x,y)\mapsto(\zeta_3 x,y)$. Over $J$ at the place above $p$, the local ramification index is three, the residue degree is two, and $\#E(\mathbf F_{p^2})=(p+1)^2$ since the inert CM trace is zero. For large $p$ the formal logarithm is an isometry on the maximal ideal of this local field ($3<p-1$). The point is nontorsion and nondivisible by $p$ there.

For large inert $p$ the CM Cartan over $K$ is the full group $(\mathcal O_K/p^a)^\times$. Its local action at $p$ is already full and totally ramified. This also follows by applying the supersingular height-two formal multiplication series at $p$: a primitive $p^a$-torsion parameter has valuation $1/((p^2-1)p^{2(a-1)})$ in the normalization $v_p(p)=1$. At depth one this is the nonzero slope for the height-two series, and at successive depths the inverse parameter has valuation divided by $p^2$. This gives the full possible Cartan order as ramification index. Away from $p$ the only inertia image on the division fields is contained in the old CM unit group $\mu_6$, by the CM character over $K$ and potentially good reduction.

Since $6\mid(p^2-1)/3$, the cubic quotient of the Cartan kills all old inertia. Its conductor divides $(p)$ since its local degree at $p$ is tame. The class number of $K$ is one, and the ray group of conductor $(p)$ is $(\mathcal O_K/p)^\times/\operatorname{im}\mathcal O_K^\times$, cyclic and possessing a unique cubic quotient. The extension $J/K$ is cubic Kummer, totally ramified at $(p)$ and unramified elsewhere: at three already $p$ is a cube in $\mathbf Q_3$, as $p\equiv-1\bmod9$. Thus $J$ is the specified native cubic subfield.

On the Cartan of $E$ the cubic correction from the twist changes the tame character $\psi$ to $\psi^{1\pm(p^2-1)/3}$ on $\Delta$, with the sign depending on the CM action convention. The action on the wild units is unchanged. Each possible exponent is prime to $p^2-1$, since it is prime to $(p^2-1)/3$ and $9\mid p^2-1$. This proves equality of kernels at every level over $K$ and equality of the division fields (also over $\mathbf Q$ since the large-prime torsion fields contain $K$).

The local Kummer extension of $B$ over $D_\infty$ has full integral image. Over the completion of $J$ its residual Kummer class is nonzero as shown above. Over $D_1$ it remains nonzero since the residual relative degree is prime to $p$. Its image on restriction is a $\Delta'$-stable subspace of $E[p]$, which is irreducible for $\Delta'$: this subgroup of size $(p^2-1)/3$ is larger than $\mathbf F_p^\times$. Higher torsion does not shrink that image, since $\Delta'$ contains the scalar $-1$ and acts trivially on the abelian linear tower, while that scalar acts on the translations by negation. Nakayama gives all higher translations. At finite level the maximal unramified quotient of the resulting local translation group has trivial conjugation action by the tame Cartan, since unramified extensions base change from the unramified local tower and the division extension is totally ramified. The scalar $-1$ eliminates that quotient. The full global Kummer group therefore occurs as inertia at $p$.

## The class number of the native cubic field

We give the horizontal analytic estimate because a crude individual bound for the residue of the cubic field's zeta function would not suffice. The field $F$ has signature $(1,1)$ and absolute discriminant at most $27p^2$ and at least $p^2$ by tame total ramification at $p$. Let $\varepsilon>1$ be a fundamental unit in its real embedding, after changing sign or taking the inverse if necessary. Its other two conjugates have absolute value $\varepsilon^{-1/2}$. As $F$ has prime degree, this nontorsion unit generates $F$, and the product of squared conjugate differences gives
$$
 |\operatorname{disc}F|\le|\operatorname{disc}(\varepsilon)|\ll \varepsilon^3.
$$
In particular $R_F\gg\log p$. For either primitive cubic Hecke character $\chi_p$ of $K$ belonging to $J/K$, Artin formalism for the permutation action of $S_3$ on three letters gives $\zeta_F(s)=\zeta(s)L_K(s,\chi_p)$. Its arithmetic conductor over $K$ has norm $p^2$ and its infinity type is trivial.

For every fixed $\nu>0$, except at $O_\nu(X^\nu)$ primes $p\in[X,2X]$ under consideration, one has 
$$
                     |L_K(1,\chi_p)|\ll_\nu(\log\log X)^2.           \tag{1}
$$
Here is a proof. Thorner and Zaman, *An unconditional $GL_n$ large sieve*, Theorem 1.2 for $GL_1/K$, gives the sum of the zero counts in $\Re s>1-\lambda$, $|\Im s|\le T$, over all primitive finite order characters of analytic conductor at most $Q$, as $\ll_K(QT^{[K:\mathbf Q]})^{C\lambda}$ with an absolute constant $C$. Set $Q\asymp X^2$, $T=(\log X)^3$ and fix $\lambda>0$ sufficiently small in terms of $\nu$. The characters for different unramified-at-three $p$ have different primitive conductors. Thus outside the stated exception a zero-free rectangle with these parameters is available. A harmless shrink of $\lambda$ avoids all closed-boundary issues.

For clarity fix such a character and the analytic branch of $\log L_K(s,\chi_p)$ continuing its Euler series. Within $\Re s\ge1-\lambda/2$, $|\Im s|\le T-2$, up to $\Re s=2$, this logarithm is $O_\lambda(\log X)$ by Borel–Carathéodory on disks centered at $2+it$ contained in the larger zero-free rectangle. The real part has the necessary upper bound there from the ordinary fixed-degree convexity bound, and the logarithm at the center is bounded by absolute convergence. Mellin inversion with the exponential weight at $Y=(\log X)^{12/\lambda}$ now approximates $\log L_K(1,\chi_p)$ by
$$
 \sum_{\mathfrak l,\;j\ge1}
      \frac{\chi_p(\mathfrak l)^j}{j(N\mathfrak l)^j}
           \exp(-(N\mathfrak l)^j/Y)
$$
with error $O_\lambda(1)$. Indeed shift the integral of $\log L_K(1+z,\chi_p)\Gamma(z)Y^z$ from $\Re z=1$ to $-\lambda/4$ up to height $T-3$. The pole at zero supplies the desired value, the new vertical integral is $O_\lambda(Y^{-\lambda/4}\log X)$, and exponential gamma decay handles the horizontal and tail integrals. The absolute prime sum is at most $2\log\log Y+O(1)$ by the rational prime Mertens estimate, since the field has degree two (higher powers and the exponentially weighted tail are bounded). This proves (1).

The class number formula therefore gives $h(F)\ll_\nu p(\log\log p)^2/\log p<p$ at all sufficiently large nonexceptional primes. Use, for example, $\nu=1/4$ to discard the analytic exceptions from the cubic-form count. This is legitimate even within the short dyadic boxes of the prime-value theorem, since the number discarded in a whole comparable dyadic interval is smaller than the box's main lower bound.

To pass to $J$, suppose its $p$-class group were nonzero. Its reduction mod $p$ is semisimple for $S_3$ since $p>3$. Every irreducible has invariants under complex conjugation or under the cubic subgroup: the standard representation has a conjugation-fixed line, and the one-dimensional representations are trivial on the cubic subgroup. But by extension and norm each such invariant class comes from the corresponding fixed subfield, as the relevant degrees are invertible on $p$-groups. These subfields are $F$ and $K$, both $p$-class-free. Exactness of invariants in prime-to-$p$ order gives a contradiction. Hence $\operatorname{Cl}(J)[p^\infty]=0$.

## Propagation all the way up the native wild tower

The abelian extension $U_a/J$ is a $p$-extension of order $p^{2(a-1)}$. There is a single prime over $p$, totally ramified throughout, and no other prime ramifies. Indeed the old CM unit inertia is contained in $\Delta'$, and the local torsion ramification at $p$ was computed above. In a cyclic step of degree $p$ with one totally ramified prime, the $p$-class group remains zero if it is zero below. For instance the ambiguous class number formula shows that the order of the invariant class group divides the base class number, because the unique ramification index cancels the extension degree. A nonzero finite $p$-group acted on by a cyclic $p$-group has nonzero invariants. Apply this successively along a cyclic filtration. It follows that $\operatorname{Cl}(U_a)[p^\infty]=0$ at all depths, which also rules out any nontrivial unramified pro-$p$ extension. The equivalent statement in $D_a$ follows again by transfer and the prime-to-$p$ degree $|\Delta'|$.

In R2626 and R2630 vanishing of elliptic Selmer groups of other twists is deduced from isolated descent conditions. Here an explicit point is present on the native cubic twist, whose division fields equal the original ones, while the entire ordinary ideal $p$-class group of the cubic tame quotient and all of its two-dimensional wild layers vanishes. The primitive point generates a totally ramified Kummer line over the original division fields, so these two conclusions are compatible.

Primary sources: D. R. Heath-Brown and B. Z. Moroz, [On the representation of primes by cubic polynomials in two variables](https://doi.org/10.1112/S0024611503014497), Theorems 1 and 2. J. Thorner and A. Zaman, [An unconditional $GL_n$ large sieve](https://doi.org/10.1016/j.aim.2020.107529), Theorem 1.2.
