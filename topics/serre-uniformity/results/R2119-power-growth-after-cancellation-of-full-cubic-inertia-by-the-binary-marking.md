# Power growth after cancellation of full cubic inertia by the binary marking

**Theorem (proved).** Use the hypotheses and notation of [the binary and rotation cubic denominator theorem](R2119-binary-and-rotation-cubic-cancellation-with-all-true-pole-multiplicities.md). For $4M<p$ one has
$$
                     \log^+|J|\ll p^{3/2}\sqrt M\log p.              \tag{1}
$$
For arbitrary $M$ one has
$$
             M^3 D\log^3(2D)\gg p/\log^3p,\qquad
                    M\gg p^{1/4}/\log^{3/2}p .                      \tag{2}
$$
If $J$ is integral, or $1+\log^+|J|\ge (1+h(J))/2$, one has
$$
             MD\log^4(2D)\gg p/\log^2p,\qquad
                       M\gg\sqrt p/\log^3p .                         \tag{3}
$$
All constants are absolute. The estimates include the case of full inertia at $p$ on the original Cartan, ramification at $p$ on the binary cubic, and two independent cubic characters over $K$. In that case fix the relative orientation cancelling $p$ throughout.

## 1. Complex comparison with two integral components

Set $R=\lfloor\sqrt{(p-1)/M}\rfloor-1\ge1$, so $R\gg\sqrt{p/M}$. Take the same degree-zero divisor $Z$ on $X_0(p)$ as in §2 of the denominator theorem and subtract its actual limiting cusps at the complex embedding. Work with its two integral components separately. A good system is one whose quotient has zero rationalized $\theta^{\pm1}$-spaces over the field of $\theta$, using the invariant part over $K$ if $\theta=1$. The first $R$ Fourier rows on this Galois-stable set have rank $R$ by §1 there. Each component maps to torsion for every good system, by the character action and Manin–Drinfeld.

We apply [archimedean elimination, §§1–2](R2119-archimedean-elimination-with-many-cubic-frequencies-and-the-integral-discriminant-product.md) to this set. Specifically, integral Hecke operators of norm at most $\exp(C(p/R)\log p)$ killing the other systems have union of supports $\mathcal G$ retaining rank at least $R/2$ in the initial rows. After multiplication by $Q_5(T_5)Q_7(T_7)$ their action on both components gives zero in the Jacobian: the field cut out by $\theta$ over $K$ is Galois of degree dividing six over $\mathbf Q$, and the subtracted cusps are rational. No joint field of the two separate characters is needed for torsion annihilation.

In a standard fundamental domain for $z$ let $x=\exp(2\pi i z/(2p))$. For $|x|\ge1/4$ the desired upper bound is immediate. Otherwise the simultaneous logarithms of the two integral components have norms $O(p|x|)$ in the dual Petersson metric. Indeed the three quotient parameters before the $p$-line operation are $x^p,-x^p,x^{4p}$, so all the normalized parameter paths are radial paths of length at most $|x|$ in the two fixed cusp discs. The two components use bounded integral coefficients on at most $3(p+1)$ summands. The same disc estimate and integral period lower bound $\gg1/p$ as in that proof apply. Thus for
$$
                       -\log |x|>C'(p/R)\log p                       \tag{4}
$$
with sufficiently large absolute $C'$, both acted-on logarithms vanish as vectors. Their weighted combination gives the vanishing primitive for every $g|W_p$ with $g\in\mathcal G$. Working componentwise here avoids treating a sum of periods multiplied by arbitrary complex scalars as a lattice vector.

## 2. The surviving frequencies

For the independent successive pivot indices $n_j\le R$ in that proof, use the same Gram adjugate combination $w_j$ killing all earlier Fourier rows. The current pivot is at least one and the coefficient norm is at most $\exp(C'' R\log p)$ since the support remains Galois-stable. With $v_n=(a_n(g))_{g\in\mathcal G}$, §3 of the binary denominator proof gives the initial term
$$
          \frac{w_j\cdot v_{n_j}}{n_j}
             (u_++(-1)^{n_j}u_-)S_{n_j}x^{n_j}.
$$
There is no contribution of the multiplicative binary quotient to this term: it would use a row of smaller index, already killed. Its first possible index is $4n_j$. The distinguished $p$-lines begin at least at $p$. The remaining tail is at most $\exp(C_1R\log p)|x|^{n_j+1}$ by Deligne and the three explicit series. Since $|u_++(-1)^{n_j}u_-|\ge1$, each of the at least $R/2$ distinct embeddings used satisfies
$$
                      |S_{n_j}|\le \exp(C_2R\log p)|x|.
$$
Up to phase these are conjugates of the **same** nonzero integral $S$ in a field of degree $2(p-1)$. Bound the other embeddings by $p$ and use its nonzero norm. We obtain $-\log|x|\ll(R+p/R)\log p$, which also holds if (4) fails. Since $\log^+|J|\ll1-2p\log|x|$, this proves (1).

Combine (1) and the binary denominator bound to obtain both inequalities of [the two and three period comparison (3)](R2119-a-power-lower-bound-for-every-small-inertia-conductor-at-arbitrary-rational-height.md) with this new $M$. The lower inequalities (4) there use only the original Cartan field and the actual exceptional representation, independently of the auxiliary character or inertia index. Hence the same two-case argument gives (2) and the stronger $M^3h_K^3/\sqrt D\gg p/\log^3 p$. In the archimedean case it gives $M h_K^4/D\gg p/\log^2p$, implying (3). All assertions requiring lower bounds on $M$ are immediate when $4M\ge p$.

## 3. Which positive contacts must pay for the conductor

Suppose now both $\psi,\beta$ ramify at $p$. Define
$$
 U=\{q\ge5:q\ne p,\ v_q(J)>0,\ 3\nmid v_q(J)\}.
$$
At each $q$ choose inertia at a place over it, restricted to $G_K$. If $3\parallel p+1$, put
$$
            U_+=\{q\in U:\ \psi|_{I_q}=\beta|_{I_q}\}.
$$
If $9\mid p+1$ put $U_+=U$. Then
$$
               f=2^b3^a\prod_{q\in U_+}q,\qquad
                         0\le b\le1,\quad 0\le a\le2 .              \tag{5}
$$
Indeed at $q\ge5$ of potential good reduction away from $p$, the finite inertia has order divisible by three exactly for $3\nmid v_q(\Delta_{\min})$, by the tame formula $12/\gcd(12,v_q(\Delta_{\min}))$. Since $J=c_4^3/\Delta_{\min}$ this is exactly membership in $U$. The order-three automorphism on the resulting good fibre acts faithfully on the binary lines (on a $j=0$ model it cycles the three roots), and also on the $p$-lines, where its nontrivial projective order three follows from its polynomial $X^2+X+1$ and determinant one. The inertia here is cyclic and contains the element of order three inside the Cartan. Its centralizer in the normalizer is the Cartan, so $K$ is unramified. The rotation cubic character detects this element exactly for $3\parallel p+1$. When it does, the two restricted characters are either equal or inverse, and only equality ramifies in the product. This choice is unaffected by conjugation since both characters invert together. When $9\mid p+1$ the entire tame order-three subgroup is killed by the cubic rotation character and the binary one survives alone. At other potentially good primes away from $6p$ neither character has cubic ramification. At a pole $p$-line inertia is trivial and binary-line inertia is trivial by the common sign, as proved in the denominator theorem. At $p$ we used the cancelling orientation. The bounds at two and three follow from [R66 §3](R66-cubic-conductor-nonvanishing-and-tate-primes.md) on the product character.

For example, with fixed $K$ the product over just $U_+$ must be $\gg_K p^{1/6}/\sqrt{\log p}$ for arbitrary rational $J$ and $\gg_K\sqrt p/\log p$ for integral $J$. This conclusion permits every size of the opposite-orientation contacts and all true pole multiplicities.
