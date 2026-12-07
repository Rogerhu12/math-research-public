# The two norm-two division quotients on an odd-conductor rank-two CM twist

Let $K=\mathbb Q(\sqrt{-7})$, $\lambda=(1+\sqrt{-7})/2$, and $\bar\lambda=2/\lambda$. On a short model of an elliptic curve with full CM by $\mathcal O_K$ take $\eta=dx/(2y)$, $D=d/\eta$, and $H=E^{\rm col}_{1,1}$ in [Bannai–Furusho–Kobayashi, Theorem 1.2 and Corollary 5.5](https://arxiv.org/abs/0807.4007). The same equations hold after shifting the Weierstrass $x$ coordinate. Fix $\alpha=\lambda$ or $\bar\lambda$ and denote the nonzero point of $E[\alpha]$ by $D_\alpha$, with coordinate $e_\alpha=x(D_\alpha)$. At each good prime $p>3$, $p\nmid d$, use the same logarithm branch throughout. For a nonzero torsion point $T$ annihilated by $d$ with odd order put
$$
 \gamma_T=D\psi_d(T)/d,\qquad
 \xi_{T,\alpha}=\gamma_T^2/(x_T-e_\alpha)^{d^2}.
$$
The division zero at $T$ is simple and $T\ne D_\alpha$. Then the entire marked logarithm satisfies
$$
 \frac{\log_p\xi_{T,\alpha}}{d^2}
 =2H(\alpha T)-2H(T)+2\log_p\alpha .                              \tag{1}
$$
Indeed the [division-theta identity](2026-12-07-the-complete-division-function-quotient-on-the-original-thirty-seven-marks.md) before choosing the denominator gives $2d^{-2}\log_p\gamma_T=2H(T)+\frac16\log_p\Delta$. The function $2(H(P+D_\alpha)-H(P))$ has derivative $-D\log_p(x(P)-e_\alpha)$ by the zeta addition law at the two-torsion point. Evaluation at the tangential origin, with $H(P)=-\log_pz-\frac1{12}\log_p\Delta+o(1)$, fixes the constant. It gives
$$
 2H(P)-\log_p(x(P)-e_\alpha)+\tfrac16\log_p\Delta
 =2H(P+D_\alpha)-2H(D_\alpha).
$$
The actual norm-two distribution is $H(\alpha P)=H(P)+H(P+D_\alpha)$; comparison at the origin yields $H(D_\alpha)=-\log_p\alpha$. This proves (1). For any $T$ as above the ratio of the associated division function at $Z+T$ and at $Z$ has logarithm
$$
 2d^2\bigl(H(\alpha(Z+T))-H(Z+T)-H(\alpha Z)+H(Z)\bigr)
$$
by the same calculation and $[d](Z+T)=[d]Z$.

If $\mathcal S$ is any nonempty finite set of such odd torsion points permuted by both endomorphisms, (1) gives a complete fixed algebraic identity up to roots of unity:
$$
 \frac{1}{2 d^2|\mathcal S|}\sum_{T\in\mathcal S}
     \log_p(\xi_{T,\lambda}\xi_{T,\bar\lambda})=\log_p2.            \tag{2}
$$
The product divided by $2^{2d^2|\mathcal S|}$ is an algebraic number; its zero logarithm at any good $p$ where it is a unit implies it is a root of unity. For arbitrary fixed algebraic weights $m_T$ the full expression is
$$
 \begin{split}
 (2d^2)^{-1}\sum_Tm_T\log_p(\xi_{T,\lambda}\xi_{T,\bar\lambda})
  &=\Big(\sum_Tm_T\Big)\log_p2\\
  &\quad+\sum_T\left(m_{\lambda^{-1}T}+m_{\bar\lambda^{-1}T}-2m_T\right)H(T).
 \end{split}                                                        \tag{3}
$$
Thus (2) evaluates both division quotients together before any reduction. The remaining last term in (3) is explicit for markings without the two invariances.

## One fixed rational curve and its primitive character

Put $b=57$ and consider
$$
 E_b:\quad y^2=x^3+21b x^2+112b^2x .
$$
At $b=1$ this is the [conductor 49 curve](https://www.lmfdb.org/EllipticCurve/Q/49/a/2) $y_m^2+x_my_m=x_m^3-x_m^2-2x_m-1$, by $x=4x_m-8,\ y=8y_m+4x_m$. Its $j$-invariant is $-3375$ and its full CM ring has discriminant $-7$. The twist is unramified at two since $57\equiv1\bmod8$. The two new odd primes $3,19$ are prime to $7$ and each gives conductor exponent two by the tame quadratic twist of the good representation. The old exponent at $7$ is unchanged. Its Hecke conductor over $K$ is $57\sqrt{-7}$ (up to a unit), since the base conductor is $\sqrt{-7}$ and the norm-pulled quadratic residue characters have conductor $(3)$ and $(19)$.

This twist has rational rank at least two. The rational two-isogenous curve is
$$
 E'_b:\quad y^2=x^3-42b x^2-7b^2x .
$$
It has rational points $(-3,216)$ and $(3325,101080)$ by substitution. The two-isogeny descent map on $E'_b$ takes a point with nonzero $x$ to $x\bmod\mathbb Q^{\times2}$ and $(0,0)$ to $-7\bmod\mathbb Q^{\times2}$. This is a group homomorphism killing $2E'_b(\mathbb Q)$, as also follows by taking the function $x$ with divisor $2(0,0)-2O$. The three classes $-7,-3,133=7\cdot19$ of the torsion point and the displayed two points are independent, for example by the valuations at $19,3,7$ in succession. The other two-torsion abscissas on $E'_b$ generate $\mathbb Q(\sqrt7)$ (the discriminant of their quadratic is $1792b^2=256\cdot 7 b^2$), so $\dim_{\mathbb F_2}E'_b(\mathbb Q)[2]=1$. The rank of $E'_b$, and hence that of $E_b$, is at least two.

Take $\mathcal S$ to be all primitive marks for $57\sqrt{-7}$; one can use $d=798$. Both $\lambda$ and $\bar\lambda$ act bijectively. The base finite character is the quadratic residue symbol modulo $\sqrt{-7}$: its values lie in $\{\pm1\}$, its conductor is $\sqrt{-7}$ and its value at $-1$ is $-1$. Both $\lambda$ and $\bar\lambda$ are $4\bmod\sqrt{-7}$, a square modulo $7$. The twist character at either of them is the quadratic character of $57$ at $2$, which is $+1$. Thus the true primitive residue weight is invariant under both maps. Its sum over the primitive marks is zero because the finite character is nontrivial. With this weight, (3) vanishes in its entirety. The unweighted identity (2) occurs on exactly this fixed odd-conductor set. A derived marking containing additional factors, such as canonical zeta or abscissa weights, must retain the second line of (3). An equality between the unweighted logarithm (2) and a sufficient usual Selmer test for this twist has not been established.