# An exact cubic model and a simple rational threefold for the two-root torsion

Let $d$ be any fixed positive integer. Use the compatible $X_{ij}$, $L$ and $z_i$ of [the other triple construction](R2119-independent-cubic-radicals-of-one-raw-profile-over-all-abelian-fields.md) for an actual large exceptional prime. Let $F_i$ be the cubic field of the binary label $i$, and $\{i,j,k\}=\{1,2,3\}$. Put
$$
              a=z_j^d,\quad b=z_k^d,\quad c=(X_{ij}X_{ik})^{-4d},
             \qquad s_i=(a+b)/c^2 .
$$

**Theorem (proved).** We have $s_i\in F_i$ and the elliptic curve
$$
                     D_i:\quad y^2=x(x^2-s_i x+1)
$$
over $F_i$ is isomorphic over $L$ to the actual two-root curve with roots $0,a,b$. Its restriction of scalars $\mathcal A=\operatorname{Res}_{F_i/\mathbf Q}D_i$ is simple over $\mathbf Q$ with $\operatorname{End}_{\mathbf Q}\mathcal A=\mathbf Z$. Over $L$ its Tate modules are exactly the sum of the three two-root Tate modules for this $d$, with no residual quadratic twists. It is not of $\mathrm{GL}_2$-type over $\mathbf Q$.

In fact if $v=X_{jk}+X_{jk}^{-1}$ is the cubic coordinate of [the sixteenth-root theorem](R2119-equivariant-sixteenth-roots-of-the-raw-theta-quotients-give-large-cubic-values.md), then
$$
                   s_i=P_{24d}(v),\qquad
          P_m(x+x^{-1})=x^m+x^{-m}.
$$
The quadratic twist of $D_i$ by $-1$ has the $F_i$-rational point $(1,P_{12d}(v))$ of exact order four in the model $y^2=x(x^2+s_i x+1)$.

**Proof.** The product identity $z_i z_j z_k=1$ gives $ab=c^4$. The cocycle $X_{ij}X_{jk}=X_{ik}$ shows without extracting any new square roots that
$$
                 a/c^2=X_{jk}^{24d},\qquad b/c^2=X_{jk}^{-24d}.
$$
Indeed $z_j=(X_{ji}X_{jk})^{16}$ and $X_{ik}=X_{ij}X_{jk}$. The displayed polynomial formula follows, so $s_i$ belongs to the required field. The substitutions $u=c^2 x$, $y'=c^3y$ identify $D_i$ and $y'^2=u(u-a)(u-b)$ over $L$. The three models for the three omitted labels are conjugate, because the reciprocal sum is unchanged by either inversion or reversal. All three embeddings are defined in $L$, hence the product description of the restriction of scalars after base change.

Each factor is non-CM and no two are geometrically isogenous by [the isogeny triangle theorem](R2119-the-three-conjugate-two-root-curves-are-never-geometrically-isogenous.md). The geometric endomorphism ring is therefore exactly $\mathbf Z^3$ in the product description. Its Galois invariants are the diagonal copy of $\mathbf Z$ by transitivity, proving the endomorphism assertion. A proper positive-dimensional rational abelian subvariety would yield a nontrivial idempotent in the rational endomorphism algebra by the orthogonal projection with respect to a rational polarization, proving simplicity. The endomorphism algebra cannot contain a degree-three number field.

Finally $P_{12d}(v)^2=s_i+2\ne0$ by the power-height bound, giving the asserted point. Its tangent has slope $P_{12d}(v)$ and meets the cubic also at $(0,0)$. Its double is therefore the nonzero point of order two.

This realizes the complete joint representation in dimension three over $\mathbf Q$. It does not identify this threefold with either original graph quotient, whose geometric factors are all isogenous to the original rational elliptic curve.
