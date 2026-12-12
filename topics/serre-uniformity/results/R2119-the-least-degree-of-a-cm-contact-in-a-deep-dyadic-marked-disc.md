# The least degree of a CM contact in a deep dyadic marked disc

Use $p>73$ and $X=X_{\rm ns}^+(p)$. On the deep branch $v_2(j)\ge15$ divisible by three, [the supersingular contact theorem, §3](R2119-supersingular-dyadic-contacts-with-five-canonical-rational-sections.md) supplies a dyadic good model
$$
                 y^2+a xy+y=x^3,\qquad a\in4\mathbf Z_2 .
$$
Write $E_0$ for the model with $a=0$ and $E_*$ for its special curve. Let $\Pi$ be its $\mathbf F_2$ Frobenius, $\Pi^2=-2$. Put $R=\operatorname{End}_{\overline{\mathbf F}_2}(E_*)$. Take the order-three automorphism $\zeta$ multiplying $x$ by a primitive cube root of unity, and put $\delta=1+2\zeta$, so $\delta^2=-3$.

Take any nonsplit Cartan marking $m$ of $E_*[p]$ normalized by $\Pi$ with trivial effective geometric stabilizer. This means that, of the geometric automorphisms, only the signs preserve the marking. In a given geometric frame we regard the marking as the algebra, or equivalently the unordered pair of its eigenlines. Define $d(m)$ as the least residue field degree over $\mathbf Q$ of a characteristic-zero CM point on $X$ admitting a dyadic embedding under which it agrees **modulo four** with $(E_0,m)$. The comparison uses the unique lift of the prime-to-two marking and may be made over a common extension ring $\mathcal O$ modulo $4\mathcal O$, with $v_2(2)=1$. In this chart it is the comparison appropriate to the displayed family, by the deformation and quotient calculation in §2 of the supersingular contact theorem.

## 1. The binary lattice and the statement

Set
$$
       \Lambda=\{z\in R:z\Pi=-\Pi z\},\qquad |z|=\sqrt{\operatorname{nrd}z}.
$$
This is a saturated rank-two lattice of pure quaternions. It is the intersection with the pure plane perpendicular to $\Pi$. The trace-zero line $\ell_m$ of the marked algebra is in $\Lambda/p\Lambda$, using $R/pR=\operatorname{End}(E_*[p])$. Indeed $\Pi$ cannot belong projectively to the torus. If so, it would be the torus involution and its centralizer would preserve the mark. As a transposition in the simultaneous $S_4$ of the supersingular contact theorem it centralizes a nonidentity element of $A_4$. Thus it acts as the field involution on the algebra, hence by negation on the pure line. The reduction of $\Lambda$ is the full anti-commuting plane by saturation and dimension.

At two,
$$
     R_2=\mathbf Z_2[\zeta]+\mathbf Z_2[\zeta]\Pi,\qquad
     \Lambda_2=\mathbf Z_2\delta+\mathbf Z_2\delta\Pi .
$$
In fact $\Pi$ conjugates $\zeta$ to its inverse and is a uniformizer of the local quaternion division algebra. The first expression for the local ring is its maximal order by the unramified quadratic description, and the lattice formula follows by anti-commutation. For $z=x\delta+y\delta\Pi$ the norm is $3(x^2+2y^2)$.

Write $L_m$ for the inverse image of $\ell_m$ in $\Lambda$, and $\lambda$ for its shortest nonzero length. Write $\lambda_g$ for the shortest length of an element of $L_m$ **nonzero modulo $p$** whose dyadic coordinates satisfy
$$
                           x\text{ odd},\qquad y\in4\mathbf Z_2 .    \tag{1}
$$

**Theorem (proved).** Uniformly in the mark,
$$
       \lambda_g^{1-\epsilon}\ll_\epsilon d(m)
                  \ll \lambda_g\log(2\lambda_g),\qquad
       \lambda_g=
       \begin{cases}
            \lambda &\text{if a shortest vector qualifies},\\
            \asymp p/\lambda &\text{otherwise}.
       \end{cases}                                                  \tag{2}
$$
In the second line the assertion is a two-sided bound. For any fixed $\epsilon>0$ all but $o(p)$ of the $\asymp p$ marks in the statement have
$$
                       p^{1/2-\epsilon}\le d(m)\le p^{1/2+\epsilon}.
$$
Thus using bounded-degree CM points cannot cover the deep discs even though the underlying elliptic models in this family are identical modulo four. The lower bound applies to any CM member of a rational effective divisor, regardless of how the divisor was constructed. It does not predict which marks occur for global non-CM points.

The covolume of $L_m$ is $p$ times that of $\Lambda$. Thus $\lambda\ll\sqrt p$ and a reduced basis has lengths $\lambda$ and $\asymp p/\lambda$. For sufficiently large $p$ every shortest vector is nonzero modulo $p$ and primitive in $\Lambda$: a nontrivial divisor prime to $p$ could be removed. If no shortest vector qualifies then no integral multiple of a shortest vector qualifies by (1). Every qualifying vector is therefore independent of a shortest vector, hence has length $\gg p/\lambda$ by area. Conversely the map $L_m\to\Lambda/8\Lambda$ is onto. Choose bounded coefficients on the reduced basis to lift $\delta$ modulo eight, adding eight to one coefficient if necessary to make the result nonzero modulo $p$. This gives the upper bound $O(p/\lambda)$. Finitely many small primes can be included by changing the constants.

The anti-commuting plane is nondegenerate modulo $p$ and the lines whose pure matrices have nonsplit eigenvalues number $(p+O(1))/2$ by the binary quadratic character sum. A nonidentity element of $A_4$ preserves only $O(1)$ lines in this plane: preservation of more than two forces scalar action on the whole plane. For the scalar $+1$ this contradicts the one-dimensional pure centralizer of a nonscalar matrix. For $-1$ the element would be proportional to $\Pi$ by perpendicularity, impossible by the faithful simultaneous $S_4$ action. These are the only possible scalars since the norm is preserved. Distinct lines having $\lambda\le T$ for $T\ll\sqrt p$ require distinct vectors of the fixed lattice of length at most $T$, giving $O((1+T)^2)$ such lines for large $p$. Taking $T=p^{1/2-\epsilon'}$ for any fixed small $\epsilon'>0$ proves the typical-degree assertion from the bounds in (2), by choosing the two losses sufficiently small. Quotienting the marks by special automorphisms costs a bounded factor.

## 2. Necessary local conditions at two

Any CM contact has a good model over a finite local extension with parameter $a\in4\mathcal O$. Indeed the coarse completed local chart in the given marking is the framed deformation ring because the signs act trivially. After choosing a special identification giving the indicated mark and making the extension for good reduction, the specialization uses precisely this chart.

In the formal group of that model all nonzero two-torsion parameters have valuation $1/3$. All two-torsion reduces to the origin, and in the doubling series the linear coefficient is two, the quadratic and cubic coefficients are divisible by two since $a$ is, and the fourth coefficient is a unit by supersingularity. This gives the assertion by the Newton polygon.
 If an endomorphism has nonunit differential, the images of those parameters have valuation strictly greater than $1/3$. It kills all two-torsion and factors by doubling. Thus the CM order modulo two embeds by its differential into the residue field. It must be $\mathbf F_4$. Its discriminant $-D$ is odd with two inert.

Use $u=(1+\sqrt{-D})/2$ and denote its specialization by the same letter. Write the formal series as $u_1 T+u_2 T^2+\cdots$ in the parameter $T=-x/y$. The term $-a T_1 T_2$ in the formal addition law gives $2u_2=a(u_1-u_1^2)$ by comparing the mixed terms. In particular the quadratic term vanishes on reduction. In $R_2$ the $\mathbf Z_2[\zeta]$ part has zero quadratic term by commutation with the linear order-three automorphism. The $\Pi$ part contributes its coefficient modulo two, in the differential embedding, since $\Pi(T)=T^2$. The calculation also applies to the completed order since changing a map by twice another does not affect terms through degree two in characteristic two. Thus
$$
                    u\bmod 2R\in\mathbf F_4\setminus\mathbf F_2
$$
inside the unramified part, with zero $\Pi$ coefficient.

## 3. From the CM orbit to the lower bound

We use the classical ring class bounds
$$
             D^{(1-\epsilon)/2}\ll_\epsilon h(-D)
                                 \ll\sqrt D\log(2D)
$$
from the quadratic class number formula, Siegel's lower bound and the ring class formula. For the upper bound one may directly use the imprimitive Dirichlet character of discriminant $-D$ and partial summation over periods, giving $L(1,\chi_{-D})\ll\log(2D)$. The lower bound loses at most a subpower from the conductor Euler factors. The degree of the invariant is $h(-D)$.

For $D\ge p^2/8$ the lower estimate of (2) follows at once since $\lambda_g\ll p$. Otherwise $p$ does not divide the conductor of the order $\mathcal O_{-D}$. By the main theorem of complex multiplication, over the ring class field the orbit of the marking contains its orbit under $(\mathcal O_{-D}/p)^\times$ up to CM automorphisms. Indeed one may use arbitrary local units at $p$ and identity at all other places. This is the usual idelic CM reciprocity law for a lattice with multiplier ring $\mathcal O_{-D}$; the local units stabilize the lattice and act by multiplication or its inverse on its $p$-division module. The automorphism ambiguity costs at most six.

Projectively this group is cyclic of order $p+1$ or $p-1$, or of order $p$ when $p$ is ramified. Its intersection with the marked normalizer has order at most two unless the mark is the canonical nonsplit CM torus. Indeed all elements outside the marked torus in its normalizer are involutions, and a common element of order greater than two in the torus determines the pair of eigenlines. The ramified case has no nontrivial intersection by the order. The noncanonical cases hence have degree $\gg p$.

In the canonical case $z=2u-1$ is pure of norm $D$ and reduces modulo $p$ to a nonzero element of $\ell_m$. Hence $p\mid\operatorname{trd}(\Pi z)$. The latter trace is bounded in absolute value by $2\sqrt{2D}<p$, so $z$ anti-commutes with $\Pi$. The congruence for $u$ in §2 gives (1) for $z$. Thus $\sqrt D\ge\lambda_g$, proving the lower bound.

## 4. Lifting a qualifying vector

Take a shortest qualifying $z$ and set $u=(1+z)/2$. It belongs to $R$ by (1), since $\delta=1+2\zeta$. Its norm $(1+|z|^2)/4$ is odd since $|z|^2=3(x^2+2y^2)\equiv3\bmod8$. Its reduction modulo $2R$ is either $\zeta$ or $\zeta^2$. It lifts to an endomorphism of $E_0$ modulo four. Indeed lift the relevant power of $\zeta$ explicitly. Twice any special endomorphism also lifts: local lifts to the smooth target differ on overlaps by infinitesimal translations in the square-zero ideal $(2)$, killed by doubling by the differential of multiplication by two. Composing the local lifts with doubling therefore glues, and the same argument on the product proves the homomorphism identity.

The odd-degree kernel of $u$ lifts uniquely on the framed deformation, and quotient by it followed by the special identification from $u$ defines a self-map of the deformation disc. Its tangent has no nonzero fixed vector. Otherwise the deformation $a=\epsilon$ over $\overline{\mathbf F}_2[\epsilon]/(\epsilon^2)$ would lift $u$, impossible by $0=\epsilon(u_1-u_1^2)$ since the reduced differential is in $\mathbf F_4\setminus\mathbf F_2$. Hensel's lemma now gives a unique fixed lift over the Witt vectors. Its reduction modulo four is $E_0$ by the preceding endomorphism lift.

The lifted endomorphism is nonscalar by specialization, giving a CM elliptic curve whose order contains $\mathbf Z[u]$ of discriminant $-|z|^2$. Its canonical nonsplit Cartan mark specializes to $m$, since $z$ modulo $p$ generates the marked nonsplit algebra. By CM reciprocity the point is algebraic and defined over the ring class field of $\mathbf Z[u]$ at worst: the stabilizing local units preserve the marked algebra, also if the actual order is larger. Consequently
$$
               d(m)\le 2h(-|z|^2)\ll \lambda_g\log(2\lambda_g),
$$
as required.
