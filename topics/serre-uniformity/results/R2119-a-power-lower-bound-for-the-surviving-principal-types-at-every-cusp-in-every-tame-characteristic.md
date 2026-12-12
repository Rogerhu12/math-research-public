# A power lower bound for the surviving principal types at every cusp in every tame characteristic

**Theorem (proved).** Let $p>37$ be prime, $d\in\mathbf F_p^\times$ nonsquare, $b\ne0$ in $\mathbf F_p$, and $k$ algebraically closed of characteristic zero or prime to $2p(p-1)$. Fix **one** primitive $p$th root $\zeta$ in $k$. For either $s=\pm1$ let $m_s$ count the $k$-valued multiplicative characters with
$$
             \chi(-1)=s,\qquad
       \sum_{x\in\mathbf F_p}\chi(x^2-d)\zeta^{bx}\ne0 .
$$
Then
$$
                     \frac{p-1}{2}\le m_s^{10}+m_s^8,\qquad
                         m_s\ge ((p-1)/4)^{1/10}.                   \tag{1}
$$
In particular the estimate is uniform at every individual prime of reduction and requires no change of the additive frequency. The finite-characteristic conclusion concerns exact nonvanishing, without lifting a complex lower bound through a prime.

## 1. Moving from quadratic fibres to reciprocal phases

For a function on $\mathbf F_p^\times$ use its support in the multiplicative character basis, denoted by $\operatorname{sp}$. Products of functions have support contained in the product of the two supports, and dilating the argument preserves support. For a set $S$ of characters let $S^j$ be its $j$-fold product set.

On the additive line put
$$
       H(t)=\sum_{x^2=d+t}\zeta^{bx},\qquad h(t)=H(t)+sH(-t).
$$
We have $H(0)=0$, and the sum of $H$ over the line is zero. Thus $h$ is a sum of $m_s$ **nontrivial** multiplicative characters extended by zero at zero, by multiplicative Fourier inversion (allow inversion of the indexing characters). Its additive Fourier transform on nonzero arguments has support of size $m_s$ in the multiplicative basis, by the nonvanishing of all the corresponding Gauss sums. The latter follows over $k$ from the product identity with the inverse Gauss sum giving $\chi(-1)p$.

Let $\eta$ be the Legendre character. Completing a square with Fourier kernel $\zeta^{yt}$ gives, for $y\ne0$,
$$
   \sum_t h(t)\zeta^{yt}
    =G\eta(y)\big(F(y)+e F(y)^{-1}\big),\qquad
       F(y)=\zeta^{Ay+B/y},
$$
where $A=-d,\ B=-b^2/4,\ e=s\eta(-1)$ and $G=\sum_x\zeta^{x^2}\ne0$. Thus $g=F+eF^{-1}$ has multiplicative support $S$ of size $m_s$.

## 2. An exact identity using three powers

For $j\ge0$ write $g_j=F^j+e^j F^{-j}$. The recursion
$$
              g_0=2,\quad g_1=g,\quad g_{j+1}=g g_j-e g_{j-1}
$$
expresses $g_j$ through powers of $g$ of degrees $j,j-2,\ldots$. To control constants in this recursion note that $S$ is stable under inversion: $g(B/(Ay))=g(y)$. Since $g$ is not identically zero (for $e=-1$ there are at most two zeros), the identity character belongs to $S^2$. Hence $\operatorname{sp}(g_j)\subset S^j$ for all $j$.

Multiply $g_1(y)$ by $g_7(y/7)$. The two positive phases have exponent vectors $(A,B)$ and $(A,49B)$ in the coordinates $y,1/y$. The sum is $(2A,50B)$, exactly the exponent vector for $F(y/5)^{10}$. Their difference has zero first coordinate. Expanding gives the identity
$$
       g_1(y)g_7(y/7)-g_{10}(y/5)
               = e\big(\zeta^{48B/y}+\zeta^{-48B/y}\big).            \tag{2}
$$
Here $2(1^2+7^2)=10^2$, and the identity works for both signs because seven is odd. The right side has **every** even character in its multiplicative support, by the Gauss sum formula, including the trivial one with sum $-2e$. The left side is supported in $S^8\cup S^{10}$, proving (1). In fact $S^8\subset S^{10}$, so the stronger bound $m_s^{10}\ge(p-1)/2$ follows as well.

## 3. Application to the actual denominator

Use the two actual binary covers, the characters $\omega=\delta$ or $\delta\varepsilon$, and the integral first-coefficient argument of [R1923 §§2,5](R1923-original-even-and-p-ramified-conductors-and-two-fixed-sign-exclusions.md). For a nonintegral original point, at a denominator prime the residue characteristic is at least $2p-1$ and does not divide the finite group order. In a **fixed** residue embedding take the actual nonzero additive frequency $b$ of that cusp. In the principal series of character $\mu$, $\mu^2\ne1$, the Cartan-fixed vector in the projective-line model has coefficients $\mu^{-1}(x^2-d)$ on the affine line and coefficient one at infinity, with normalizer parity $\mu(-1)$, as in [R1947 §1](R1947-short-integral-hecke-operators-and-near-linear-original-height.md). Translation of the cusp coordinate only multiplies the Fourier sum by a nonzero scalar. Its projection on the nontrivial unipotent character is nonzero precisely at a nonzero sum in the theorem.

For any such type, existence of a newform of this type with nonzero central value after the actual twist implies vanishing of that projection modulo the denominator prime by the individual-block argument of R1923 §5. That implication uses only the given type. The simultaneous step over all types at the end of R1923 is not needed. Reduction identifies the full character groups at the fixed embedding. Removing the trivial and quadratic characters loses at most two. Consequently on either applicable row, for at least
$$
                         ((p-1)/2)^{1/10}-2
$$
distinct indexing characters of the specified parity **every** corresponding central value must vanish if the original point is nonintegral. Inverse characters may index the same representation and are counted as characters throughout. This is a necessary condition on a varying family of twists, independent of the size of its conductor.
