# One unpolarized surface, all its principal polarizations and rational isogeny distances

**Proved.** Fix a non-CM $E/\mathbf Q$ with an actual nonsplit normalizer prime $p>37$ and Cartan quadratic field $K$. Write $C=\mathbf F_{p^2}\subset\operatorname{End}(E[p])$ for the Cartan algebra. For $\alpha\in C\setminus\mathbf F_p$ let
$$
                 q_\alpha:E^2\longrightarrow B_\alpha=E^2/\Gamma_\alpha
$$
be the quotient by its graph. Over $K$ these are all **one unpolarized surface** $B$. The following statements hold.

* There are exactly $(p-(-1/p))/4$ classes of principal polarizations on $B_{\overline{\mathbf Q}}$ up to automorphism. All admit representatives over $K$. All have rational coarse moduli points, and **none** of these polarized objects has a real model.
* There are at least $(p-1)/2$ distinct rational forms of $B$ becoming isomorphic over $K$. In the family below the rational endomorphism ring is $\{(a,b)\in\mathbf Z^2:a\equiv b\bmod p\}$. Every rational polarization has degree $n^2$ with either $p^2\mid n$ or $(n/p)=-1$. For any $X\ge1$ at most $\sum_{n\le X}\tau(n)$ members of this family have a rational polarization of degree $\le X^2$. From each member at most the same number of members are accessible by rational isogenies of degree $\le X^2$.
* In contrast, over $K$ all these isogeny distances are one. The distinction concerns polarizations as isogenies to the dual, even before choosing any line bundle representing them.

Compare G. Ţurcaş, [*On Serre's uniformity question and the Bombieri–Lang conjecture*, §4](https://arxiv.org/abs/2612.13015), which constructs many polarized classes from the graphs of norm $-1$. Here the underlying surface, the exhaustiveness of the polarization list, the real obstruction and the rational degree counts are obtained by integral matrix calculations. The assertions use no form of Bombieri–Lang.

## 1. All the homomorphisms

The graphs are defined over $K$, since $G_K$ acts through $C^\times$. A matrix in $\mathrm{SL}_2(\mathbf Z)$ acts on the slopes through its reduction modulo $p$ by fractional linear transformations. The group $\mathrm{GL}_2(\mathbf F_p)$ acts transitively on $C\setminus\mathbf F_p$ (even affine maps suffice). The stabilizer of a slope has determinant image all of $\mathbf F_p^\times$, being multiplication by elements of $C^\times$ in a suitable basis, with determinant the norm. Thus $\mathrm{SL}_2(\mathbf F_p)$ is transitive, and elementary matrices lift. This proves the first unpolarized assertion.

In fact under $f\mapsto q_\beta^{-1} f q_\alpha$,
$$
 \operatorname{Hom}_{\overline{\mathbf Q}}(B_\alpha,B_\beta)
         =\{A\in M_2(\mathbf Z): A\Gamma_\alpha\subset\Gamma_\beta\}.   \tag{1}
$$
The inverse is in the isogeny category. Since the graphs are killed by $p$ and $E$ has no CM, $pA$ is an integral matrix. Further $q_\beta(pA)=f q_\alpha[p]$ kills $E^2[p]$. Therefore the image of $pA$ modulo $p$ lies in $\Gamma_\beta$. No nonzero column $(a,b)^t$ can occur modulo $p$, since this would give $bI=a\beta$ on $E[p]$. Thus $A$ is integral. Cancel $p$ and use the quotient property to get (1) in both directions. All these maps are defined over $K$ and their degrees for invertible $A$ are $(\det A)^2$ since both quotient maps have degree $p^2$. In particular the endomorphism order is the inverse image in $M_2(\mathbf Z)$ of the nonsplit Cartan algebra stabilizing the slope.

## 2. Principal polarizations and the descent obstruction

Using the product principal polarization on $E^2$, the pullback of any polarization on $B_\alpha$ is a positive definite symmetric integral matrix $S$ (the identification with the symmetric endomorphisms). Its kernel contains $\Gamma_\alpha$, hence each row vanishes modulo $p$ by nonscalarity. Write $S=pH$. The polarization is principal precisely for $\det H=1$, by the degree formula. A positive definite integral unimodular binary form is integrally equivalent to the identity: after reduction $2|h_{12}|\le h_{11}\le h_{22}$ implies $1\ge3 h_{11}^2/4$, so $h_{11}=1$ and $h_{12}=0$. Thus $H=U^tU$ with $U\in\mathrm{GL}_2(\mathbf Z)$.

Changing coordinates by $U$ takes $\Gamma_\alpha$ into a nonscalar graph $\Gamma_\beta$ and the pullback polarization into $pI$. Descent of $pI$ to a principal polarization is equivalent to maximal isotropy of the graph for the product Weil pairing, exactly $N_{C/\mathbf F_p}(\beta)=-1$. This is the usual maximal-isotropic quotient construction, as in §4 of the cited paper. Conversely every such graph gives a polarization on the fixed $B$ by §1. Uniqueness as a homomorphism follows from injectivity of pullback under an isogeny.

By (1) isomorphisms preserving these polarizations are exactly integral orthogonal matrices carrying one graph to the other. Their action on slopes has orbits
$$
                         \beta,\ -\beta,\ \beta^{-1},\ -\beta^{-1}.
$$
All four are distinct: $\beta^2=1$ is scalar and $\beta^2=-1$ for a nonscalar would give norm $+1$. Thus the automorphism group of each polarized object is $\{\pm1\}$, and the number of classes is $(p+1-(1+(-1/p)))/4$, removing the scalar solutions of $\beta^2=-1$.

The other Galois coset sends $\beta$ to $\beta^p=-1/\beta$. Hence each coarse point is rational. As $K$ is imaginary, complex conjugation interchanges these graphs. The rational integral orthogonal matrix $(x,y)\mapsto(-y,x)$ induces an isomorphism to the conjugate. Its conjugate composed with it is $-1$. The only other isomorphism is its negative and gives the same composition. This violates the necessary descent identity for a real model. The proof applies to each geometric polarized class regardless of the rational form of the unpolarized surface.

## 3. Rational twists of the underlying surface

Choose $0\ne\eta\in C$ of trace zero, and let $d=\eta^2\in\mathbf F_p^\times$, a nonsquare. Identify $E^K$ with $E$ over $K$ by a quadratic-twist isomorphism. The sign action on this identification cancels the sign action on $\eta$ under the other Galois coset. Thus $s\eta:E[p]\to E^K[p]$ is rational for every $s\in\mathbf F_p^\times$. Let
$$
                     A_s=(E\times E^K)/\Gamma_{s\eta}
$$
over $\mathbf Q$. After base change these are the surfaces in §1. The action on matrices in (1) for rational maps between these forms is conjugation by $\operatorname{diag}(1,-1)$. Thus one has exactly
$$
        \operatorname{Hom}_{\mathbf Q}(A_s,A_t)
          =\{\operatorname{diag}(a,b):a,b\in\mathbf Z,\quad bs=at\bmod p\}.
$$
Isogenies have degree $(ab)^2$. Isomorphism is equivalent to $s=\pm t$, proving the count and the assertion about endomorphisms. If $p$ divides either entry it divides both. Otherwise the ratio $t/s$ up to sign is determined by the ordered pair $(|a|,|b|)$. This gives the asserted counting bound for $X<p^2$. For $X\ge p^2$ the count is immediate from the family size.

For a rational polarization the same sign action makes $H$ diagonal with positive entries $a,b$. The degree is $(ab)^2$. The graph must be isotropic for the commutator pairing of $pH$ restricted to the product $p$-torsion. This is the product of the Weil pairings raised to $a,b$ respectively, so
$$
                        a-bds^2=0\bmod p.                         \tag{2}
$$
This is also sufficient: the positive product polarization $pH$ descends along the isotropic subgroup over the algebraic closure by the isotropic descent criterion for ample line bundles, and uniqueness of the descended homomorphism makes it rational. In particular one can always take $b=1$ and $a$ the least positive representative of $ds^2$. If $p$ divides one entry in (2) it divides both, and otherwise $ab$ is a nonsquare modulo $p$. Each positive pair with $ab<p^2$ which can occur determines $s$ up to sign, giving the remaining count.

For example take $X=c p/\log p$ for a sufficiently small absolute $c$. Since $\sum_{n\le X}\tau(n)\le X(1+\log X)$, a positive proportion of these rational forms have no rational polarization of degree $\le X^2$, and from any given form a positive proportion are not accessible by rational isogenies of such degrees. These restrictions use the rational structure, whereas the growth of the number of geometric principal polarizations already occurs on a single surface.
