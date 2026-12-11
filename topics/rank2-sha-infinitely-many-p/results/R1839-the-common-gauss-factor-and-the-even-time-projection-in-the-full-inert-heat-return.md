# R1839 — The common Gauss factor and the even time projection in the full inert heat return

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-common-gauss-factor-and-the-even-time-projection-in-the-full-inert-heat-return.md)。以下保留全部证明正文。

# The common Gauss factor and the even time projection in the full inert heat return

Let $p$ be a sufficiently large inert prime of $K=\mathbf Q(\delta)$, $\delta^2=-3$, and $r=p+1$. Use the [original signed heat return](../notes/2026-12-10-a-single-rational-heat-germ-with-disjoint-native-and-nonnative-inert-frobenius-spectra.md) for $H(T)=\sum h_{2k}T^k/k!$ and $s^r=p$. There is a single bounded, restricted power series $\mathcal A(z,X)$ in $z$, with coefficients in the Banach space of bounded power series in $X$, such that
$$
 \mathcal A((-p)^a,X)=\mathcal C_{p^2}^a H(sX),\qquad a\ge0 .
$$
Here $\mathcal C_{p^2}$ takes the coefficient of index $p^2 k$ to index $k$. The even part in the single time variable $z$ consists of precisely the native coefficients at *every* Taylor order in time. The odd part consists of exactly the other coefficients. Moreover the signed factors of this return at every $a$ are the finite-field exponential sums for the fixed additive marking $\delta$ over $\mathbf F_{p^2}$, with its actual norm and trace lifts. In particular all the Frobenius factors of its Taylor terms are obtained by Tate twists of degree-one Euler polynomials.

For $3\mid k$ set $b=2k\bmod r$, $0\le b<r$. With $C_b,K_b,R_b$ as in the signed return, put
$$
 [X^k]\mathcal A(z,X)
   = C_b(k)K_b(k)\,z^{{\bf1}_{b>0}} R_b(k z^2).
$$
Use zero at the unoccupied indices. The right side uses the actual full angular interpolation, including all of the original theta marking. The scalar before the power of $z$ is integral, and each $R_b$ is restricted. There are finitely many $b$ for the fixed $p$, so the coefficients in $z$ tend to zero uniformly in $k$ in the nonarchimedean norm. The two-step identity now gives the asserted evaluations, also when $k$ is divisible by $p^2$, since the factorial recursion can start at any $k$. Uniqueness follows by coefficientwise accumulation at zero. Consequently
$$
  \frac{\mathcal A(z,X)+\mathcal A(-z,X)}2
$$
has exactly the terms from $r\mid 2k$. In particular the coefficient of $z^2$ in the entire unprojected time interpolation is the original native first derivative times the fixed, nonvanishing return factors at the native positive indices. No other character contributes to that degree. This construction identifies the time involution on the actual data; analytic interpolation from finitely many observations can have denominators.

For a finite-field description choose an identification of the norm-one roots in $\mathbf F_{p^2}$ with complex roots of unity. For $b\bmod r$ let $\chi_b(x)$ be the $b$-th power of the image of $x^{p-1}$. Then $\chi_b$ is trivial on $\mathbf F_p^\times$, and is trivial on $\mathbf F_{p^2}^\times$ exactly for $b=0$. Fix any nontrivial additive character $e_p$ of $\mathbf F_p$ and set $\psi(x)=e_p(\operatorname{Tr}_{\mathbf F_{p^2}/\mathbf F_p}(\delta x))$. The kernel of this trace functional is the fixed oriented rational line $\mathbf F_p$: the trace of $\delta$ is zero and the functional is nonzero. On its nonzero points the additive sum is $p-1$; on the nonzero points of any other rational line it is $-1$. Thus
$$
       S_1(b)=\sum_{x\in\mathbf F_{p^2}^\times}\chi_b(x)\psi(x)
          =p-\sum_{\mathbf F_{p^2}^\times/\mathbf F_p^\times}\chi_b
          =
          \begin{cases}-1,&b=0,\\ p,&b\ne0.\end{cases}
$$
For $a\ge1$ let $S_a(b)$ be the same sum on $\mathbf F_{p^{2a}}^\times$ with $\chi_b$ composed with its norm to $\mathbf F_{p^2}$ and $\psi$ composed with its trace. Then
$$
 \exp\left(\sum_{a\ge1} S_a(b)\frac{Y^a}{a}\right)
       =1+S_1(b)Y,\qquad -S_a(b)=(-S_1(b))^a .
$$
Indeed the formal Euler product over monic irreducible polynomials other than $X$ expands into all monic polynomials with nonzero constant term. For a monic polynomial of degree $l$, with coefficients $c_i$, its factor is $\chi_b((-1)^l c_0)\psi(-c_{l-1})$. For $l\ge2$ one can sum over the coefficient $c_{l-1}$ independently of the nonzero constant $c_0$, giving zero. In degree one the sum is $S_1(b)$. The logarithm of that Euler product recovers $S_a(b)$ by summing over the elements of every extension. This proves the two identities without introducing a phase from a different trace-zero line.

In particular the factors $\lambda_b^a$ in the actual Taylor return are $-S_a(b)$, with $\lambda_b=1$ or $-p$ exactly as in the heat formula. Multiplication by $p^{2ja}$ on the degree-$j$ term is the scalar from the $j$-th Tate twist over the base field of cardinality $p^2$. The Gauss polynomial determines all these universal factors. The coefficient of the original native derivative still comes from $R_0$.
