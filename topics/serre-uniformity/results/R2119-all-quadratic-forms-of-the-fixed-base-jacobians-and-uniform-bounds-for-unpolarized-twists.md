# All quadratic forms of the fixed-base Jacobians and uniform bounds for unpolarized twists

**Theorem (proved).** For an abelian variety $A/F$ and a finite extension $L/F$ let $\mathscr T(A,L/F)$ be the set of $F$-isomorphism classes of abelian varieties $B/F$ with $B_L\simeq A_L$. Isomorphisms preserve the origin and **no polarization is marked**.

In the [fixed-base classification](R2119-the-entire-large-prime-principally-polarized-isogeny-class-over-two-fixed-fields.md) take any $A=A_a$ of level $n>1$, and $L=FK$. Then $\mathscr T(A,L/F)$ is **exactly** that whole $n$-th Gaussian ring class torsor. Thus
$$
                 |\mathscr T(A,L/F)|
                    =\frac n2\prod_{p\mid n}\left(1-\frac{(-1/p)}p\right).
                                                                  \tag{1}
$$
Every one of these forms is simple over $F$ and is a smooth genus-two Jacobian over $F$ with unique principal polarization homomorphism there. This statement concerns a single quadratic extension of a single base for all the forms in (1). The two bases are used to cover every possible original Cartan field.

The following assertions are equivalent.

1. Serre uniformity for rational non-CM elliptic curves.
2. There is an absolute bound for $|\mathscr T(A,L/F)|$ for $F=\mathbf Q(i)$ or $\mathbf Q(\sqrt{-2})$, $L/F$ quadratic and $A/F$ a simple genus-two Jacobian geometrically isogenous to the square of a rational non-CM elliptic curve. One may even count only the forms that are themselves such Jacobians.
3. For every fixed $g,d,r$ there is a bound depending only on them for $|\mathscr T(A,L/F)|$ when $[F:\mathbf Q]\le d$, $[L:F]\le r$ and $A_{\overline F}$ is isogenous to $E^g$ for some non-CM $E/\mathbf Q$.

For the split rational form problem over $\mathbf Q$ itself compare [the two integral involution families](R2119-one-unpolarized-surface-all-its-principal-polarizations-and-the-rational-isogeny-distances.md). Here an order-four action on the two-column lattice is essential.

## 1. The entire form set over the quadratic extension

First all parameters at level $n$ give isomorphic varieties over $L$. On the source $W$ the descent action over $L$ differs from ordinary Galois action by scalar signs, so every integral change of basis descends there. At $p^s\parallel n$, the two nonscalar parameters are related by an invertible fractional linear transformation over $R=\mathbf Z/p^s$. Indeed $b=x+ya$ with $y\in R^\times$, by the basis $1,a$ in the unramified quadratic algebra. The stabilizer of the graph contains the multiplication matrices of that algebra in graph coordinates, with determinant its surjective norm. Explicitly for a first row $(u,v)$ take second row the coefficients of $a(u+va)$ in the basis $1,a$; the determinant is the norm of $u+va$. Correcting the determinant, combining by Chinese remaindering and lifting $\mathrm{SL}_2(\mathbf Z/n)$ to $\mathrm{SL}_2(\mathbf Z)$ gives the required isomorphism.

Now suppose $B_L\simeq A_L$. Let $\Lambda_B=\operatorname{Hom}_{\overline F}(E,B)$, a free rank-two lattice with Galois action. Over $L$ this action is exactly the scalar character given by $J^\lambda$ on $G_L$, since an $L$-isomorphism identifies the lattices and the graph quotient gives a column basis for $A$. For $g_0\in G_F$ with $\lambda(g_0)=1$, its action $U$ on $\Lambda_B$ satisfies $U^2=-I$ because $g_0^2\in G_L$. The lattice is therefore a torsion-free rank-one $\mathbf Z[i]$-module, hence free. In a Gaussian basis the entire Galois action on $\Lambda_B$ is $J^\lambda$.

The canonical evaluation $E\otimes\Lambda_B\to B$ in that basis is thus an isogeny over $F$ from $W$. Under the isomorphism over $L$ its kernel is an integral change of basis of the original graph of level $n$. In particular each primary parameter still has nonscalar residue, since an invertible fractional linear substitution preserves the complement of the rational projective line. The field $K$ is the actual sign at every prime of $n$. The graph stability identity $g_0 b g_0^{-1}=-b^{-1}$ in original coordinates therefore forces norm $-1$ in every component, exactly as in the fixed-base classification. This shows that **no further forms** occur even though we did not require principal polarizability or an isogeny from $W$ in the definition of $\mathscr T$. Formula (1) follows. Taking $n=p$ for each exceptional prime proves $2\Rightarrow1$.

## 2. Uniform integral control assuming Serre uniformity

Assume 1 and let $A,F,E$ satisfy the hypotheses of 3. Put $\Lambda=\operatorname{Hom}_{\overline F}(E,A)$, of rank $g$. The finite image of $G_F$ on $\Lambda$ has order bounded in terms of $g$, for instance by reduction modulo three since the principal kernel is torsion-free. Let $F_0/F$ be the field trivializing this action. Its absolute degree is bounded by a constant $D$ depending only on $g,d$. The evaluation isogeny $E^g\to A$ in any lattice basis has a kernel $H$ invariant under the ordinary diagonal action of $G_{F_0}$.

There is an integer $M$ depending only on $D$ and the absolute uniformity bound such that at **every** prime $\ell$ the algebra on $T_\ell E$ generated over $\mathbf Z_\ell$ by $G_{F_0}$ contains $M M_2(\mathbf Z_\ell)$. Here are the details of the bounded-degree variation of the [single-surface algebra argument](R2119-a-single-rational-abelian-surface-and-the-global-uniformity-question.md). For $\ell>D$ with full residual image, the order-$\ell$ unipotents act trivially on the at most $D$ cosets, giving the full residual algebra and then the integral assertion by Nakayama. For the finitely many remaining primes use [Arai's fixed-prime uniform theorem](https://www.numdam.org/articles/10.5802/jtnb.614/), as in that argument, to obtain upper and lower one-parameter unipotents of uniform congruence level over $\mathbf Q$. Taking their $D!$-th powers puts them in the restricted image. Subtract the identity and multiply matrix units to obtain the assertion, enlarging $M$ only by the indicated bounded prime powers.

This implies $MH=0$. Otherwise at some $\ell$ the primary kernel has exponent $\ell^s$ with $s>v_\ell(M)$. Represent an element of that order by two rows of $g$ coordinates modulo $\ell^s$, at least one row primitive. Applying the matrix units multiplied by $M$ and then a further power of $\ell$ gives both row copies of the reduction of this primitive row inside $H[\ell]$. Equivalently $H$ contains the image of $E[\ell]$ under one column not divisible by $\ell$. The corresponding homomorphism in $\Lambda$ kills $E[\ell]$, so factors through $[\ell]$, making the column divisible by $\ell$ in the chosen basis. This contradiction proves the assertion.

Consequently the group $\Gamma=\operatorname{Aut}_{\overline F}(A)$ acting on $\Lambda$ is a subgroup of $\mathrm{GL}_g(\mathbf Z)$ containing its principal congruence subgroup modulo $M$. Indeed such a basis change fixes $H$ and descends, and evaluation is onto. The index of $\Gamma$ is uniformly bounded. Galois acts on $\Gamma$ by conjugation via its action $\rho$ on $\Lambda$.

## 3. Counting unpolarized forms

Take the compositum of $F_0$ with the Galois closure of $L/F$, and call its group over $F$ $G$. Its order is at most $|\mathrm{GL}_g(\mathbf F_3)|r!$. All the forms in question are split there, and Galois descent identifies them with a subset of $H^1(G,\Gamma)$. A cocycle $z$ gives the integral representation $s\mapsto z_s\rho(s)$ of $G$, and equivalence of cocycles is exactly conjugacy of the resulting maps by $\Gamma$. By the Jordan–Zassenhaus theorem a fixed finite group has finitely many integral representations of a fixed rank up to integral change of basis (apply the lattice theorem in each of its finitely many rational representation types of that rank). There are finitely many group tables of the bounded size. Each integral conjugacy class splits into at most $[\mathrm{GL}_g(\mathbf Z):\Gamma]$ orbits for the subgroup. The condition that a representation arise from a cocycle is stable under this subgroup. The resulting bound proves 3. Since $3\Rightarrow2$ is immediate, this completes the equivalence.

The unboundedness needed to refute 2 would have to occur as the underlying geometric endomorphism orders vary. Finiteness for a single fixed surface does not provide the required bound.
