# The coefficient-prime disk removes the last two-torsion in the fixed cubic fiber

**Proved.** In [the fixed-fiber theorem](R2119-one-untwisted-zero-fiber-for-the-actual-positive-cubic-orbit.md) the conclusion is always
$$
                              \Phi_p(P')=0 .                       \tag{1}
$$
In particular there is no exception for $p+1=3\cdot2^a$ or for the two indicated rational cube classes. The same point-space vanishing hypothesis suffices, with no extra size or integrality condition. This is an exact geometric zero, not an exclusion of all non-CM points in that fiber.

We prove a more general local fact. Let $E/\mathbf Q$ be non-CM with $p>37$ an actual exceptional prime inert in $M=\mathbf Q(\zeta_3)$, and $v_p J>0$ for $J=j(E)$. Let $Y_p$, $B_0$ and $P'$ be as in that theorem. For **any** morphism $f:Y_p\to D$ over a number field, with $D$ an abelian variety having potentially good reduction at the chosen place above $p$,
$$
 f(P')-f(B_0)\text{ has the identity as reduction after good reduction}.
                                                                    \tag{2}
$$
Consequently if this difference has finite order prime to $p$, it is zero. No assumption on the actual rotation field or the choice of cube root of $J$ is imposed.

## 1. Excluding the shallow annulus

Work in $\overline{\mathbf Q}_p$ with $v(p)=1$. The family
$$
       A_z:y^2=x^3+zx+1,\qquad j(z)=\frac{6912z^3}{4z^3+27}
$$
has good reduction for $v(z)>0$ and specializes to $A_0$ of invariant zero. Choose $z=z_*$ with $j(z_*)=J$. Then $v(z_*)=v_p(J)/3$. The curve $E$ becomes isomorphic to $A_{z_*}$ over a local extension of degree at most six: first take the cube root defining $z_*$ and then an at most quadratic twist, since $J\ne0,1728$.

In the integral formal parameter $X$ at the origin with $x=X^{-2}$ and $y=-X^{-3}(1+zX^4+X^6)^{1/2}$, the invariant differential is
$$
                     (1+zX^4+X^6)^{-1/2}\,dX .
$$
This parameter exists over $\mathbf Z_p[[z]]$ by the unit square root in the usual parameter $-x/y$. Write $[p](X)=\sum_{j\ge1}c_j(z)X^j$. We have $c_1=p$, and $c_j\in(p)$ for $p\nmid j$ by pullback of the invariant differential. Modulo $(p,z)$ the formal group has height two since $p\equiv2\bmod3$. Thus every $c_j$ for $1\le j<p^2$ lies in $(p,z)$ and $c_{p^2}$ is a unit.

In addition
$$
                     c_p(z)\equiv u z\bmod (p,z^2),
                                      \quad u\in\mathbf Z_p^\times .
$$
Indeed in degree $p$ the identity $\log_{A_z}([p]X)=p\log_{A_z}(X)$ gives $c_p$ modulo $p$ equal to the coefficient of $X^{p-1}$ in the differential factor. All nonlinear terms of the logarithm on the left in this degree are divisible by $p$: the coefficients of $[p]$ of lower index are multiples of $p$, and only the degree-$p$ logarithm coefficient can lose a factor $p$. For $p=6h+5$, one has $p-1=6h+4$. In the binomial expansion the constant term in $z$ is absent and the coefficient linear in $z$ is $(h+1)\binom{(p-1)/2}{h+1}$ modulo $p$, a unit.

If $0<v(z_*)<p/(p+1)$ the negative-slope part of the formal Newton polygon has successive vertices
$$
            (1,1),\quad (p,v(z_*)),\quad(p^2,0).
$$
The coefficient constraints prove this directly. The first slope is strictly more negative, so precisely $p-1$ nonzero torsion parameters have the greater valuation. All the geometric $p$-torsion is formal by supersingularity. These $p-1$ points together with zero are a subgroup by integrality of the formal addition law. They form a line stable under inertia of the field of the isomorphism.

This is impossible. By [R21, (1.1)](R21-twelfth-power-signature-and-cm-twists.md) and the inertial Cartan containment there, the order of projective inertia on $E[p]$ is divisible by $(p+1)/\gcd(p+1,12)>3$ (projectivize the twelfth power of the level-two fundamental character). Passing to $\mathbf Q_p(z_*)$ has index at most three on inertia. The further quadratic twist has no effect on the projective representation over this cubic-or-smaller field, and the line just constructed is intrinsic to $A_{z_*}$ already over that field. But no nonidentity element of the nonsplit projective torus stabilizes a rational line. As $v(z_*)$ belongs to $\frac13\mathbf Z$, we have shown
$$
                               v(z_*)\ge1.                         \tag{3}
$$

## 2. One integral parameter disk carrying the actual necklace

Choose $\pi^{p^2-1}=p$, set $s=\pi^{p^2-2}$ and put $z=sZ$. Then $p/(p+1)<v(s)<1$, so $Z_*=z_*/s$ has strictly positive valuation. Take a sufficiently large finite extension of $\mathbf Q_p$ with integer ring $\mathcal O$, and put $R=\mathcal O[[Z]]$. We may enlarge the constants finitely throughout. Consider
$$
                    \frac{[p]_{sZ}(\pi Y)}{p\pi}.
$$
It is a restricted power series in $Y$ over $R$, reducing modulo the uniformizer of $\mathcal O$ to
$$
                              Y+\bar c_{p^2}(0)Y^{p^2}.            \tag{4}
$$
Indeed for $1<j<p^2$ not divisible by $p$ the coefficient gains $v(\pi^{j-1})$ after division by $p$. For multiples of $p$ in the same interval the valuation is at least $v(s)+(p-1)/(p^2-1)-1>0$. At $p^2$ it is a unit, and higher valuations increase at least as $(j-p^2)/(p^2-1)$.

All the roots in (4) are simple. After adjoining their residue field, Hensel lifting gives $p^2$ distinct roots in $R$, indexed by a one-dimensional $\mathbf F_{p^2}$-space of labels $V$ (the nonzero roots form one scalar coset). The parameters $\pi Y$ define sections of the formal group and hence points of the elliptic scheme over $R$. The labels add by ordinary addition since division of the formal addition law by $\pi$ leaves its linear part on reduction. They mark the full generic $p$-torsion, also at $Z=0$ and $Z=Z_*$. Labeling is determined by reduction of $X/\pi$, without any choice of isomorphism of special-fiber Tate modules.

Use the nonsplit Cartan of multiplication on $V$ to choose the normalizer marking throughout. At $Z=0$ the cubic automorphism acts on the formal parameter to first order by a primitive cube root and therefore acts by that scalar on $V$; this is precisely the distinguished necklace. At $Z_*$, for every inertia element $\sigma$ of $\mathbf Q_p(z_*)$, its action on $V$ is multiplication by the residue of $\sigma(\pi)/\pi$, because $\sigma$ fixes residues and the parameter $X$ is defined over $\mathbf Q_p(z_*)$. The character $\sigma(\pi)/\pi$ on full inertia has order $p^2-1$ by tame ramification (all roots of unity of that order are unramified). Its projective order after restriction is at least $(p+1)/3>2$. The actual normalizer must contain this projective cyclic group, unaffected by the quadratic twist. An element of order greater than two must lie in its torus, which is uniquely determined by the element's centralizer. Thus the mark at $Z_*$ is the actual one, not just some lift of the special point.

Over $R[1/p]$ this gives a map to the normalizer curve. Choose a cube root
$$
                 T=sZ\left(\frac{6912}{4s^3 Z^3+27}\right)^{1/3}
$$
by Hensel lifting the unit factor; the three choices realize every desired root at $Z_*$. This defines the lift to the normalization $Y_p$ over $R[1/p]$, by normality and dominance (the function $j(sZ)$ is nonconstant). Its values at $0,Z_*$ are $B_0,P'$.

## 3. Reduction after mapping to the abelian variety

Take the extension above large enough also for good reduction of $D$ and definition of $f$, with abelian scheme $\mathcal D$. The composed map on $\operatorname{Spec}R[1/p]$ to $\mathcal D$ extends to $\operatorname{Spec}R$. Indeed $R$ is a regular local ring of dimension two. Eliminate the indeterminacy by point blowups using [The Stacks Project, Lemma 54.4.3, Tag 0C5H](https://stacks.math.columbia.edu/tag/0C5H). The exceptional fiber is a connected tree of rational curves over the geometric closed point and each maps constantly to the abelian special fiber. Thus the whole fiber has one image. Choose an affine neighborhood of that image. Its preimage contains the full exceptional fiber, hence the entire blown-up local scheme by properness over the local base. Regular functions descend to $R$ by normality and proper birationality. This proves extension, including the case of no blowups.

Both $Z=0$ and $Z=Z_*$ specialize to the same closed point of $\operatorname{Spec}R$, giving (2). Reduction is injective on prime-to-$p$ torsion. For the specific $B_p$ of the fixed-fiber theorem potential good reduction follows from its geometric isogeny to a power of the good curve $A_0$. The only possible exception there has $3\nmid v_pJ$, and integral $J$, so $v_pJ>0$. Its value has order dividing two. Applying (2) proves (1) and removes that exception.

This use of the coefficient prime does not require extending the original full modular curve as a smooth curve at its own level.
