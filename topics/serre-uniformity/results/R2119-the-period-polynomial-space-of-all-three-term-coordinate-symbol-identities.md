# The exact Steinberg space of the shallow Hilbert determinants

Let $p>37$, $n=p+1$, and work over $k=\mathbf F_p$. For every even $4\le a\le p-3$ write $b=n-a$ and put
$$
      h_a=G_bD_a-G_aD_b\pmod p,\qquad
      P(X,Y)=\sum_{a=4,6,\ldots,p-3} h_a X^aY^{n-a}.
$$
Here $G_a,D_a$ are [the two zero-digit coordinates](R2119-both-zero-digit-coordinates-and-the-divided-hurwitz-slope.md) for a good supersingular lift over $\mathbf Z_p$ (allowing a local quadratic twist). Thus $P$ is even in each variable, antisymmetric under exchange, and divisible by $X^4Y^4$. Put $U(X,Y)=(Y,-X-Y)$ and $R(X,Y)=(Y,X)$.

**Theorem (proved).** The three-term Steinberg identities of the coordinate differences give the restriction
$$
           (1+U+U^2)P\in k\,(X^pY-XY^p).                              \tag{1}
$$
The right side is a single possible Dickson polynomial defect. Conversely (1) is exactly equivalent to all those Steinberg identities on a list of shallow determinants with the other Hilbert pairings already zero. The solution space in the indicated even antisymmetric polynomials has dimension
$$
                \left\lfloor\frac{p+3}{4}\right\rfloor
                 -\left\lfloor\frac{p+1}{6}\right\rfloor-1.             \tag{2}
$$
In particular these identities alone leave a space of dimension $p/12+O(1)$. No assertion is made that all such lists can occur as functions of a supersingular curve. A global integral source must have the stronger condition $P=0$.

## 1. From the symbol to a three-variable polynomial

Use [the complete symbol calculation](R2119-the-complete-first-level-local-symbol-obstruction-on-rational-good-disks.md), including the local Miller identity and the vanishing for all other pairs. Write $e=p^2-1$, $\lambda^e=p$, $\Gamma=\overline{(\zeta_p-1)/\lambda^{p+1}}$, so $\Gamma^p=-\Gamma$. For a ratio of differences let $I_a$ denote its formal evaluation by $[v]\mapsto v^a$ and similarly $J_b$ for a second ratio. By (1)–(5) of the zero-digit calculation their coordinates are $(-G_a/a,D_a)I_a$ and $(-G_b/b,D_b)J_b$. This holds with the actual scalar $I_a$, since the translated rational pair of §3 there has nonzero $I_a$, its readings equal that factor times the displayed vector, and its translates generate the formal lattice on this orbit. In the Artin–Hasse basis the two coordinates correspond to depths $a,e+a$ and $b,e+b$. Indeed the unit $E_p([u]\lambda^a)$ has coordinates $(u,0)$ by its logarithm and $E_p([v]\lambda^{e+a})$ has $(0,v)$. The critical-depth formula of [R1267](R1267-original-integral-j-full-marked-Hilbert-pair-and-Gaussian-cancellation.md) gives, up to the common sign convention, the trace of
$$
              \frac{a(-G_a/a)D_b+(e+a)D_a(-G_b/b)}{\Gamma^p}\,I_a J_b
                       =\frac{h_a}{\Gamma^p}\, I_a J_b.
$$
There is no shallow-shallow term. In the explicit reciprocity verification of R1267, §3, the possible exponents are $p^i a+b$ and $a+p^i b$ for $i\ge0$ and none equals $p(p+1)$ here. The Artin–Hasse logarithm calculation applies directly to these positive degrees. The two deep terms are beyond the critical depth. This description uses the ordered pairs, summing over every $a$ including both partners. It also applies at $a=b$ with zero determinant.

Write
$$
    B_a(v,w)=(v+w)^a+(v-w)^a-2v^a-2w^a.
$$
Take three pairwise distinct $x$-coordinates $x_v,x_w,x_t$ for nonzero labels in $\mathbf F_{p^2}$. Apply Steinberg to $(x_v-x_w)/(x_v-x_t)$ and its complement. By bilinearity and antisymmetry, the trace vanishes on $S(v,w,t)/\Gamma^p$, where
$$
    S(v,w,t)=\sum_a h_a\left(
       B_a(v,w)B_b(w,t)+B_a(w,t)B_b(t,v)+B_a(t,v)B_b(v,w)\right).
                                                                    \tag{3}
$$
As $\Gamma^p=-\Gamma$ this says $S=S^p$ on these triples. Each variable of $S$ has degree at most $n-4=p-3$ since each monomial involves every variable to positive even degree. Hence $S-S^p$ has degree at most $p(p-3)$ in each variable. With the other two labels fixed and admissible there are at least $p^2-5$ choices. Interpolating first in one variable, then the next, then the third, proves the identity of polynomials $S=S^p$. Homogeneity of positive degree forces $S=0$.

## 2. A translation-invariant alternating defect

Define
$$
 F(x,y,z)=P(x-y,y-z)+P(y-z,z-x)+P(z-x,x-y).
$$
This is translation-invariant and alternating, by the parity and antisymmetry of $P$. The identity $S=0$ is equivalent to the assertion that $F$ has no monomial with all three exponents positive and even. To see this, average $F$ over independent signs on its three variables. Four times this average agrees with (3) in every term involving all three variables. Indeed the two translated powers in each $B_a$ give that sign average. On replacing one power by a pure term $-2x^a$ or $-2y^a$, an apparent term with all three variables cancels against the corresponding term in the neighboring cyclic summand by antisymmetry. Replacing both by pure terms uses at most two variables. Since every term of (3) involves all three variables, the assertion follows.

For $i,j,k'<p$ let $f_{i,j,k'}=i!j!k'![x^i y^j z^{k'}]F$. Translation invariance gives
$$
             f_{i+1,j,k'}+f_{i,j+1,k'}+f_{i,j,k'+1}=0             \tag{4}
$$
when these indices lie below $p$. We show $f_{i,j,k'}=0$ whenever all indices are at least two. The only unsettled possibility up to permutation is $i,j$ odd at least three and $k'=r-1$ even at least two. Thus $i,j,r$ are all odd at least three and $i+j+r=p+2$. Put $c_{ij}=f_{i,j,r-1}$, with the remaining index $r$ understood. Applying (4) at $(i,j-1,r-1)$ gives $c_{ij}=c_{ir}$: the first term has three positive even indices and the last term is $-c_{ir}$ by alternation. These equalities and $c_{ij}=-c_{ji}$ give $c_{ij}=c_{ir}=-c_{ri}=-c_{rj}=c_{jr}=c_{ji}=-c_{ij}$. All indices in these uses of (4) are below $p$. This proves the claim.

It follows that $\partial_x^2\partial_y^2\partial_z^2 F=0$. For $f(x,y)=F(x,y,0)$ define $g=\partial_x^2\partial_y^2 f$. Since $F(x,y,z)=f(x-z,y-z)$, we get $(\partial_x+\partial_y)^2g=0$. The degree of $g$ is $p-3<p$, and it is antisymmetric. In the coordinates $x+y,x-y$ this implies
$$
                             g=c(x+y)(x-y)^{p-4}.
$$
But the coefficient of $x^2y^{p-1}$ in $f$ is zero. In fact only $P(x-y,y)$ contributes, with coefficient $\sum_a\binom a2 h_a=0$ since $\binom a2=\binom{p+1-a}2\bmod p$. Thus the coefficient at $y^{p-3}$ in $g$ is zero, forcing $c=0$. All mixed terms of $f$ with both exponents at least two now vanish, since the only possible such exponents are below $p$. The pure terms vanish by alternation of $F$. This proves $f=c'(x^p y-xy^p)$. Conversely this form gives no all-even positive monomials in $f(x-z,y-z)$ by Frobenius. Finally substitute $X=x-y$, $Y=y-z$ to obtain precisely (1).

## 3. The dimension

Let $V=k[X,Y]_n$ be the space of homogeneous polynomials of degree $n$. The target $V^{U=1,R=-1}$ has dimension $\lfloor n/6\rfloor$. Indeed over a splitting field the two eigenvalues on linear forms of $U$ are the primitive cube roots. The invariant monomials have indices congruent to $n/2$ modulo three. The involution $R$ swaps the noncentral pairs since $RUR=U^{-1}$, and the central monomial has positive sign. The Dickson line belongs to this target by its determinant transformation. The unrestricted even antisymmetric domain has dimension $\lfloor(p+3)/4\rfloor$ by pairing opposite even exponents, the two restrictions at $0$ and $2$ remove two dimensions.

It suffices to show that $1+U+U^2$ maps this restricted domain onto the target modulo the Dickson line. Any functional annihilating its image extends to a functional $\phi$ on $V$ invariant by $U$ and negated by $R$, using the commuting projectors $(1+U+U^2)/3$ and $(1-R)/2$. It kills the Dickson line. Write $u_i=\phi(X^iY^{n-i})$. Then $u_{n-i}=-u_i$ and $u_1=u_p=0$. Invariance under $U$ gives $u_n=u_0$ and $u_{n-2}=u_0+2u_1+u_2$, hence $u_0=u_2=0$. Annihilation of the restricted domain gives $u_i=0$ at all remaining even indices.

Now $\phi$ is invariant by $S_0(X,Y)=(Y,-X)$ as well, by the parity just obtained and antisymmetry. The transformations $S_0,U$ generate $\mathrm{SL}_2(k)$, since their composition with inversion gives an elementary shear by one and conjugation gives the opposite shear. Invariance by the diagonal torus leaves only the indices $1,n/2,p$, of which $1,p$ are already zero. Applying a shear $X\mapsto X+Y$ to $X^{n/2+1}Y^{n/2-1}$ forces $u_{n/2}=0$ too, since the coefficient $n/2+1$ is nonzero in $k$. This proves surjectivity. Subtracting the target dimension modulo its Dickson line from the restricted domain dimension proves (2).
