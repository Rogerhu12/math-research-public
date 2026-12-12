# One actual Tate period realizing the simultaneous local diagonal characters

**Theorem (proved).** In [the simultaneous one-prime interpolation theorem](R2119-one-shallow-prime-interpolates-all-projected-divisors-and-finite-local-data.md) put $P=\prod_{p\in\mathcal P}p$ and $K=\mathbf Q(\sqrt{-d})$, $d>0$ squarefree. The primes $q$ in that construction may be chosen so that for each of them an arithmetic progression of integers $A$ prime to $q$ has the following properties. Set
$$
                         J=1728-d(A/q^P)^2 .
$$
Then $J$ has the single pole $q$, of order $2P$, and its binary division sign is $K$. For **every** $p\in\mathcal P$ there is a nonsplit Cartan marking on the local curve at $q$ with the specified local sign. Its actual projective representation modulo $p$ is in the normalizer. The degree-$p$ diagonal character read modulo $p^2$ over $K$ at this same place is precisely the restriction of the interpolated global character, including its unramified value. The finite prescriptions in that theorem on the global characters still hold. Nevertheless every elliptic curve over $\mathbf Q$ of this invariant has **surjective** residual image at every prime greater than $37$.

The Cartan markings here are local. The assertion tests the projected Kummer conditions together with the true Tate parameter at the pole. It does not identify the global radical with an evaluation of the curve's Miller functions away from the pole.

## 1. Fixing the diagonal normalization

Require $q\equiv 1$ or $-1\bmod P^2$ according to the chosen splitting type by including $\mathbf Q(\mu_{P^2})$ in the abelian comparison. Write $k$ for the completion of $K$ at the chosen place over $q$; thus $k=\mathbf Q_q$ or the unramified quadratic extension. For every $p\mid P$, $\mu_{p^2}\subset k$. Choose compatible primitive roots. For a Tate parameter $t$ with a $p$th root $b\in\mathbf Q_q$, use the basis of the split Tate curve modulo $p^2$ coming from $\zeta_{p^2}$ and a $p$th root of $b$. Over $G_k$ its matrices are
$$
                 1+p\begin{pmatrix}0&\kappa_p(b)\\0&0\end{pmatrix}
                      \pmod{p^2},
$$
where $\kappa_p$ is the Kummer logarithm with respect to $\zeta_p$. On $G_{\mathbf Q_q}$ the residual matrices are diagonal with entries the cyclotomic character and one. This follows from $b\in\mathbf Q_q$ and the Tate exact sequence. A quadratic twisting scalar in either formula disappears projectively.

For a nonsquare unit $D_p$ take the nonsplit axis
$$
              A_p=\begin{pmatrix}0&D_p\\1&0\end{pmatrix}.
$$
The residual matrices are scalar or act by the reversing involution $\operatorname{diag}(-1,1)$, as desired. In the normalization taking the coefficient of $A_p$ in the logarithm of the diagonal ratio divided by $p$, the displayed upper triangular term contributes $D_p^{-1}\kappa_p(b)$ by the trace projection $\operatorname{tr}(A_p X)/(2D_p)$ for $1+pX$. This is the actual diagonal map in [the doubled comparison](R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md). Any alternative fixed normalization multiplies this by a known nonzero scalar. Write $\lambda_p$ for the resulting multiplier of $\kappa_p(b)$.

In the interpolation theorem choose the coefficient of the projected prime so that the valuation of the radical at that prime modulo $p$ equals
$$
                           \lambda_p\,2P/p \pmod p.                 \tag{1}
$$
This is possible **before** choosing $q$: the coefficient of the bare projector at the selected prime is the decomposition group order (one or two) divided by $2(p-1)$. Place and choice of Kummer root are used consistently. Consequently the local character divided by $\lambda_p$ is represented by an element $b_p$ of valuation $2P/p$ in $k^\times$. If $k=\mathbf Q_q$ we keep the prescribed unit class as well. In the inert case the Kummer class is fixed by the nontrivial automorphism of $k/\mathbf Q_q$, because the determinant and anticyclotomic signs are both negative. It comes from $\mathbf Q_q^\times$ by coprime descent. In fact the units of $\mathbf Q_q$ are $p$-divisible then as $p\nmid q-1$. Thus in both cases $b_p$ can be taken in $\mathbf Q_q^\times$ with the indicated valuation. The squareclass sign of $J-1728$ is $-d$, and over an odd local field the Tate description applies to any curve of nonintegral invariant, up to a quadratic twist.

## 2. A single Tate parameter for all the characters

It suffices that the Tate parameter of $J$ satisfy
$$
                   t\equiv b_p^p\quad
                    \text{in }\mathbf Q_q^\times/\mathbf Q_q^{\times p^2}
                                      \quad(p\mid P).             \tag{2}
$$
Indeed one can then take its $p$th root in $\mathbf Q_q$ to be $b_p$ times a $p$th power. All the valuations in (2) are $2P$. The inverse $j$-series gives $t=J^{-1}(1+O(J^{-1}))$, so the residue of $t/q^{2P}$ equals $(-d A^2)^{-1}\bmod q$. Principal units are divisible by every $p^2$ in question. In the cyclic group $\mathbf F_q^\times$ one can prescribe the classes of $(-d A^2)^{-1}$ simultaneously modulo all these powers: the indices are pairwise coprime odd numbers and squaring is invertible on each quotient. This selects a nonzero residue for $A\bmod q$. It proves (2) at the actual pole for the whole progression.

## 3. A single good reduction excluding every remaining candidate

Choose another prime $r$ outside the prescribed places and $6dqP$, split in $K$ and $r\equiv-2\bmod P$. There are arbitrarily large such primes by disjointness (the discriminant of $K$ is prime to $P$). Take $r$ large enough that at least eleven distinct positive integers $a<2\sqrt r$ are $1\bmod 2P$. For each such $a$, an elliptic curve over $\mathbf F_r$ of trace $a$ exists by W. C. Waterhouse, [*Abelian varieties over finite fields* (1969), Theorem 4.1(1)](https://archive.numdam.org/item/10.24033/asens.1183.pdf#page=17), since $r\nmid a$. At most ten isomorphism classes have invariant $0$ or $1728$ (respectively at most six and four twists). Choose a remaining curve with invariant $j_r$ and trace $a$.

Odd trace implies odd group order, so the binary Frobenius is a three-cycle. Thus $j_r-1728$ is a square by the discriminant formula $j-1728=c_6^2/\Delta$ and the sign of the action on two-torsion. Since $-d$ is a square modulo $r$, we can impose $J\equiv j_r\bmod r$ by a second nonzero congruence on $A$. Combine this with §2. Every curve of invariant $J$ now has a quadratic twist with good reduction at $r$ and trace $\pm a$, since $j_r\ne0,1728$ and an integral unit-discriminant equation exists for such an invariant (for instance take the short coefficients $-3J/(J-1728),-2J/(J-1728)$). For every $p\mid P$ the Frobenius trace is nonzero modulo $p$ and its discriminant is
$$
                              a^2-4r\equiv9\bmod p.
$$
A split regular element of nonzero trace cannot belong to a nonsplit normalizer: the outside matrices have trace zero, and a split Cartan-side matrix must be scalar. Twisting does not change this exclusion.

Finally $J$ is nonintegral, hence non-CM. By the residual reduction and Tate criterion used in [R2118, the one-pole family](R2118-ordinary-class-rows-at-every-shallow-pole-and-a-one-pole-family.md), any nonsurjective prime greater than $37$ would have to be in the nonsplit case and divide the pole order $2P$ (the residual prime $q$ itself is excluded by potentially multiplicative reduction). The good reduction just chosen eliminates every one of these primes. This finishes the proof.
