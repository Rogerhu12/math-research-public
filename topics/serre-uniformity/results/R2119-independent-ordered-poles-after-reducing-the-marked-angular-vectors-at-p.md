# Independent ordered poles after reducing the marked angular vectors at p

**Theorem (proved).** Consider either [the Steinberg marking at two](R2119-many-nonzero-periods-in-every-regular-principal-series-at-the-ramified-prime.md), without imposing an additional sign, or [the dyadic residue character marking](R2119-the-two-residue-characters-and-ramified-cm-embeddings-on-the-hurwitz-order.md). In both cases allow any ring class character of the specified local kind whose angular character $\chi$ at $p$ has order greater than two. In the Steinberg case the local character at the inert two is unramified. Assume its values have order prime to $p$. Let $M=Dc^2$ and $h_c$ be as in those proofs. For the finite principal series of $\alpha^2\ne1$ put
$$
      A=\frac{p-1}{\operatorname{ord}\alpha},\qquad
      B=\frac{p+1}{\operatorname{ord}\chi},\qquad
      Y=\left\lfloor\min\left\{
          \sqrt{\frac p{100(A+B) h_c}},\,\frac p{2\sqrt M}\right\}\right\rfloor.
$$
There are at least $\max(0,\lfloor(Y-1)/2\rfloor)$ normalized complex systems of the indicated type with nonzero toric period and hence nonzero central value. When both indices are bounded this replaces the cube-root dependence of [the trace estimate](R2119-trace-rank-and-the-two-fifths-threshold-with-both-dyadic-types.md) by a square-root dependence on $p/h_c$, up to the second cutoff. This is a characteristic-zero spectral statement.

## 1. Prime of the character field and an integral model

Use the angular vectors $W_n$ from the cited marking proofs for odd $3\le n\le Y$. Their membership in the original Hecke span, and the Fourier projection from the marked class module, hold for general angular order greater than two by the same idèle-fibre computation. Choose one orientation at two in the Steinberg case. Use the homogeneous model, with one representative for each rational projective direction. Drop the factor $1/12$ of the averaging projector and use the character-valued angular vector itself, with no square-root normalization. The summands of $12 W_n$ are indexed by a base class of conductor $cn$ and a Hurwitz unit modulo sign. All coefficients and the determinant multipliers are roots of unity.

There is a prime above $p$ at which $\alpha(t)$ reduces to $t^{-A}$ on $\mathbf F_p^\times$ and the angular factor used in the vector reduces to $(\bar z/z)^B$ on $\mathbf F_{p^2}^\times$, where $\bar z=z^p$. Indeed for each separate character these reductions differ from an arbitrary reduction by raising to a unit exponent modulo its order. The orders divide $p-1$ and $p+1$, respectively, so their gcd is at most two. The exponents are compatible modulo that gcd and extend to a unit exponent on the combined group of roots of unity. Extend the resulting cyclotomic embedding to the coefficient field. The remaining character factors reduce to units. This argument chooses a prime for a fixed joint pair. It does not prescribe a prime simultaneously for unrelated pairs.

Identify the two-dimensional rational vector space over $\mathbf F_p$ with $\mathbf F_{p^2}$. In rational coordinates the translate of $z$ in one summand is a linear form $L(X,Y)$ with coefficients in $\mathbf F_{p^2}$ and with no rational projective zero. Its conjugate is $\bar L$. Reducing the term on rational projective directions yields, up to a nonzero scalar,
$$
                (L\bar L)^{-A}(\bar L/L)^B
                          = L^{-A-B}\bar L^{-A+B}.                  \tag{1}
$$
Both exponents may be negative, but the order $A+B$ is strictly larger than the order at the opposite root. All terms have the same homogeneous degree $-2A$.

## 2. Distinct oriented highest poles

For these indices $Mmn<p^2$. The diagonal argument in the two marking proofs therefore applies. More explicitly, if two linear forms $L$ have the same projective zero, they are proportional over $\mathbf F_{p^2}$, so the relative rational linear transformation is a multiplication in the nonsplit torus. It preserves the orientation. For the two corresponding optimal embeddings the difference $nx-my$ of their scaled order generators as in the marking proofs satisfies
$$
                     p^2\mid\operatorname{nrd}(nx-my)/(mn)
                               \in [0,Mmn].
$$
Hence the embeddings agree, the levels and the ideal classes coincide, and the stabilizer is trivial because $cn>1$. Thus the **highest pole** attached to each summand occurs only once. If another term has the conjugate orientation at this pair of geometric roots, its order at the chosen root is strictly smaller, by (1). The argument allows that reversal. It does not require distinct unordered tori.

## 3. From a finite set of rational evaluations to an identity

The number $s$ of summands over the whole list is at most
$$
                      12\sum_{n\le Y} h_{cn}
                                    \le 12\zeta(2)h_cY^2 .
$$
Suppose a linear relation among the reduced $W_n$ holds in the function model, with scalars in $\overline{\mathbf F}_p$. Multiply the resulting rational function by the product, over the full list, of $(L\bar L)^{A+B}$. There is no rational projective zero of this denominator. We obtain a homogeneous polynomial of degree at most $2(A+B)s-2A<p+1$ vanishing at every rational direction. It must vanish identically. In the rational function identity take the principal part of highest order at the chosen root of any summand. By §2 only its coefficient contributes. It is a nonzero unit times the scalar of its level, so every level scalar is zero.

This proves independence after reduction in the explicit function model. An integral coordinate minor nonzero after reduction was already nonzero over characteristic zero. The Hecke-span and multiplicity-one conclusions of the marking proofs now give the stated count. No semisimplicity of the modular representation in characteristic $p$ was invoked.
