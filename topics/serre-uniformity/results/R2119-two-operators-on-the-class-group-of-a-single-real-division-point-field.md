# Two operators on the class group of a single real division-point field

**Theorem (proved).** Use $B,p,e,R,V,L,G$ of the [top-field reconstruction theorem](R2119-recovering-the-whole-selmer-tower-from-one-class-module-and-the-root-number.md). There is a point $P\in B(\mathbf R)$ of exact order $p^e$ such that $F=\mathbf Q(P)$ has $[L:F]=2$. For integral $j$ put $A_F=\operatorname{Cl}(F)/p^e$ and similarly $A_L$. Write $\iota:A_F\to A_L$ for extension of ideals and $N$ for norm. We construct a scalar automorphism $s$ of $F$ and a rotation $z$ on $L$, with $s$ also denoting its scalar in $R^\times$. Then the kernel of localization at $p$ in $\operatorname{Sel}_{p^e}(B/\mathbf Q)$ is isomorphic to
$$
     \operatorname{Hom}\left(
       \frac{A_F}{(s_*-s)A_F+(Nz\iota-\operatorname{tr}(z))A_F}, R
                        \right).                                  \tag{1}
$$
Here $s_*$ is the action on ideals and $\operatorname{tr}(z)$ is the matrix trace on $V$. The two endomorphisms of $A_F$ have explicit definitions on ideal classes. The resulting elementary divisors and the root sign give all Selmer groups up to the top level by (3) of the reconstruction theorem. Below we give the additional relations for arbitrary $j$.

## The real point and two generators

Identify the actual Cartan algebra with the unramified quadratic algebra $\mathcal O$ over $R$, with conjugation denoted by a bar. The module $V$ is free of rank one over $\mathcal O$. Complex conjugation $\tau$ has determinant $-1$ and square one. Its two eigenlines are free of rank one over $R$, and it acts on the Cartan algebra by the bar involution, since its reduction is outside the nonsplit Cartan. Take $P$ generating the positive eigenline. Its reduction in $V/pV$ is nonzero, so it is an $\mathcal O$-basis. In this basis $\tau$ acts by the bar involution itself. No nonidentity rotation fixes $P$, and the stabilizer is exactly $\langle\tau\rangle$. This proves the degree assertion and specifies a real embedding, without asserting that $F$ is totally real.

Write $C=G\cap\mathcal O^\times$ and $S=C\cap R^\times$. We have $G=C\rtimes\langle\tau\rangle$. Choose $s$ generating the cyclic group $S$ and $z$ representing a generator of $C/S$. This last group embeds in $\mathcal O^\times/R^\times$, which is cyclic. Indeed the residue quotient is cyclic of order $p+1$ and the principal part, by the odd-prime logarithm in the unramified ring before reduction, is cyclic of order $p^{e-1}$. The residual projective rotations have order at least $(p+1)/3$ by the nonsplit alternatives used in the [adelic theorem](R2119-the-entire-adelic-kummer-defect-is-bounded-by-the-actual-cartan-depth.md). Thus $z$ is nonscalar modulo $p$, and $1,z$ is an $R$-basis of $\mathcal O$. In particular $z-\bar z$ is a unit. Write $t=z+\bar z$, $d=z\bar z\in S$. The scalar $s$ commutes with $\tau$ and induces an automorphism of $F$.

## Recovering the vector homomorphism

Use additive ideal notation. One has $N\iota=2$ and $\iota N=1+\tau$. As $2$ is a unit, $N$ identifies scalar functionals $h:A_F\to R$ with $\tau$-invariant functionals $g=hN$ on $A_L$. If $f:A_L\to V=\mathcal O$ is $G$-equivariant, put $g=\operatorname{Tr}_{\mathcal O/R} f$. It is invariant under $\tau$, satisfies $g(sx)=s g(x)$, and
$$
                     g(zx)+g(\bar z x)=t g(x).                    \tag{2}
$$
These are precisely the two relations of (1) on the corresponding $h$. In detail,
$hNz\iota Nx=g(zx)+g(z\tau x)=g(zx)+g(\bar z x)$, and $N$ is onto.

Conversely let $h$ satisfy those two relations. For each $x$ recover a unique $f(x)\in\mathcal O$ by
$$
        \operatorname{Tr}f(x)=g(x),\qquad
        \operatorname{Tr}(z f(x))=g(zx).
$$
The trace pairing on $1,z$ is perfect since its determinant is $(z-\bar z)^2$. The construction is additive and scalar-equivariant for $S$. Applying (2) to $zx$ gives
$$
                     g(z^2x)=t g(zx)-d g(x)
$$
since $d\in S$. The quadratic equation for $z$ now gives $f(zx)=zf(x)$ by both trace tests. Also $g(z\tau x)=g(\bar z x)=t g(x)-g(zx)$, proving $f(\tau x)=\overline{f(x)}$. These are all the generators. The construction inverts the original map, so (1) follows from the reconstruction theorem. The argument works integrally even when $p$ divides the rotation group order.

## Poles

For nonintegral $j$, take both $A_F,A_L$ to be the corresponding ray class groups modulo $p^e$, using the squarefree products of primes above poles. Norm and extension on ideals prime to the moduli are well defined because local units congruent to one remain such on extension and on taking norms. The identities for these maps hold on ideal classes also at ramified extensions. The preceding two-operator proof therefore applies without change before imposing the local lines.

At each prime $w$ of $L$ above a pole, choose $a_w,b_w\in R$ so that $a_w+b_wz$ generates the annihilator of $T_w\subset\mathcal O$ under the trace pairing. In the denominator of (1) include also, for each such $w$, the subgroup
$$
                 \{a_w Nx+b_w N(zx):x\in J_w\}.
$$
Here $J_w$ is the image of the local multiplicative group in $A_L$. Indeed the value of $h$ on this expression is exactly $\operatorname{Tr}((a_w+b_wz)f(x))$. Vanishing is equivalent to $f(x)\in T_w$ since $T_w$ is a direct summand and the trace pairing is perfect. This gives (2) of the reconstruction theorem on the single-point field. The formula isolates a specific quotient of a class group of growing degree, for which uniform size control is still required.
