# R1657 — The exact real quadratic unit and the physical two-axis operator

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-exact-real-quadratic-unit-of-the-full-thirteen-grid-and-the-physical-two-axis-operator.md)。以下保留全部证明正文。

# The exact real quadratic unit of the full thirteen-grid and the physical two-axis operator with the same weights

Let $C=s_{225}$ on $E_1:y^2=x^3+1$, in the reduced degree-90 sigma frame for $dz=dx/(2y)$. Use $U=(x\sigma_E^2)^{45}$ and $f=C/U$. Let $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$, $\omega=(-1+\delta)/2$, $\alpha=1+2\delta$, $u=\alpha/\bar\alpha$ and $\xi=-(4+\omega)^{-1}$. Fix a point $P$ generating $E_1[\alpha]$ and take $Q=\overline P$, its complex conjugate, which generates $E_1[\bar\alpha]$. Write $\epsilon$ for the quadratic character on $\mathbf F_{13}$, extended by $\epsilon(0)=0$. We prove the exact identity
$$
       E=\prod_{x,y\in\mathbf F_{13}^\times}
              f(xP+yQ)^{\epsilon(xy)}
          =\left(\frac{3+\sqrt{13}}2\right)^{-24},                \tag{1}
$$
where $\sqrt{13}>0$. Then we apply precisely the same 144 weights to the symmetric Heisenberg shifts of the physical section. This yields an explicit three-dimensional matrix, including the scalar of its quadratic block. On the original section the resulting row is a known linear combination of its two isogeny pullbacks.

The second split axis matters for the arithmetic labels. On a single $\alpha$-axis the primitive square character reads $(\beta\bmod\alpha\mid13)$ under multiplication by a good split generator $\beta$. The original angular rotation by $\beta/\bar\beta$ acts on its two orbits by the product of the two split square characters, namely $(N\beta\mid13)$. The two one-sided quadratic ray fields over $K$ are different: their characters kill $\mu_6$ and ramify at just $\alpha$ or just $\bar\alpha$, respectively. By class number one their compositum is biquadratic over $K$. The product character cuts out $K(\sqrt{13})$, since its value at an ideal is the quadratic character modulo thirteen of its norm. Consequently the product-character projection kills the logarithms of the [two one-sided quartic units](../notes/2026-12-10-a-fixed-quartic-unit-on-the-two-original-thirteen-orbits-and-its-exact-norm-nineteen-comparison.md), one from each conjugate field. Formula (1) uses the full primitive grid instead. No point of that grid lies in the old zero or pole support of $f$.

## Evaluating the product

Write $\Lambda=\Omega\mathcal O_K$, $\mathcal A=\operatorname{area}(\mathbf C/\Lambda)=|\Omega|^2\sqrt{3}/2$, and
$$
             H(z)=\log|\sigma_E(z)|-\pi |z|^2/(2\mathcal A).
$$
The CM quasi-period law makes $H$ periodic. At the origin it has singularity $\log|z|$. The six arguments for $C$ are $3\delta,2\delta,2\delta,5,2+3\omega,2+3\bar\omega$. Also $\sigma_E(\delta z)/\sigma_E(z)^3=\delta x(z)$, by the divisor and leading term. Thus, up to a constant,
$$
 \log|f(z)|=\sum_i H(b_i z)-45H(\delta z)+45H(z).
$$
The quadratic terms from the Gaussian cancel because $\sum_i N b_i=90$ and $N\delta=3$. Multiplication by each old $b_i$ permutes the primitive grid and multiplies its weight by $\epsilon(Nb_i)$. The same computation applies to $\delta$. The norms are $27,12,12,25,7,7$; their signs are $+,+,+,+,-,-$, and $\epsilon(3)=1$. Hence $\log|E|$ is exactly twice the weighted sum of $H$ on the grid.

We give the Fourier calculation to fix its sign and absolute scale. The additive characters of $\mathbf C/\Lambda$ are indexed by $w\in\Lambda$, with phase $\exp(2\pi i\,\operatorname{Im}(\bar z w)/\mathcal A)$. Distributionally $\Delta H=2\pi\delta_O-2\pi/\mathcal A$. The nonconstant Fourier coefficient indexed by $w$ is therefore $-\mathcal A/(2\pi |w|^2)$. This is the weight-zero Green function in the classical [second Kronecker limit formula](https://arxiv.org/abs/0807.4007).

To see that the finite Fourier transform has positive Gauss sign, identify the torsion grid with $(\mathcal O_K/13)\Omega/13$. The two coordinates of $P$ are $(a,0)$ for a nonzero $a$; those of $Q$ are $(0,e_0a)$, where $e_0$ is the corresponding reduction of $\bar\Omega/\Omega$. Since the real curve preserves the lattice, this ratio is a unit of $\mathcal O_K$ and hence a square in $\mathbf F_{13}^\times$. Thus the original weight in (1), regarded as a function of $t\in\mathcal O_K/13$, is exactly $\epsilon(Nt)$. For the index $w=\Omega s$, the reduced area pairing is $(\bar t s-t\bar s)/\delta$ modulo thirteen. On writing $s=(s_1,s_2)$ in split coordinates the product of its two linear frequency coefficients is $-s_1s_2/\delta^2$. Since $-1$ is a square modulo thirteen, the product of the two one-dimensional quadratic Gauss transforms is exactly $13\epsilon(Ns)$, including the zero cases. The Fourier constant drops out. It follows that
$$
 \sum_{x,y\ne0}\epsilon(xy)H(xP+yQ)=
       -\frac{13\sqrt3}{4\pi}
            \sum_{0\ne s\in\mathcal O_K}\frac{\epsilon(Ns)}{Ns}
       =-\frac{13\sqrt3}{4\pi}\,6\,
                L(1,\chi_{13})L(1,\chi_{-39}).                     \tag{2}
$$
For a direct convergence justification first multiply the Fourier coefficients by $\exp(-t|w|^2)$ with $t>0$. Heat regularization tends to the value of $H$ at each nonzero grid point. The function $\epsilon(Ns)$ has sum zero on each complete period parallelogram modulo thirteen. The sum over $Ns\le X$ is $O(\sqrt X+1)$ by counting boundary parallelograms. Partial summation now removes the heat factor and identifies the radially ordered sum with its Dirichlet series at one. Class number one and the six unit generators of every ideal account for the factor six. The Dirichlet factorization follows by base change of $\chi_{13}$ to $K$, or by checking its Euler factors, including at $3,13$. This also justifies (2) without a summation convention at a pole.

The real field of discriminant thirteen has class number one by the Minkowski bound. Its fundamental unit is $\varepsilon_0=(3+\sqrt{13})/2$, of norm $-1$: a unit $>1$ with smaller size would have integer trace less than $4$, and the equations $a^2-13b^2=\pm4$ with positive $b$ give none of smaller size. For discriminant $-39$ the reduced forms are $(1,1,10),(2,1,5),(2,-1,5),(3,3,4)$, so its class number is four. The real and imaginary quadratic class number formulas give
$$
   L(1,\chi_{13})=\frac{2\log\varepsilon_0}{\sqrt{13}},
     \qquad L(1,\chi_{-39})=\frac{4\pi}{\sqrt{39}}.
$$
Together with the old multiplier two these give $\log|E|=-24\log\varepsilon_0$. Complex conjugation interchanges $x,y$ and preserves $f$ and the exponent. The terms in nonfixed pairs have positive real product. The fixed terms $x=y$ have the same value for $x$ and $-x$ since $f$ is even, and also have positive product. Hence $E>0$, proving (1). Its logarithm at every finite place is $-24\log_p\varepsilon_0\ne0$.

## The same weights on the original finite Heisenberg space

Pull $\mathcal L$ back under $[\bar\alpha]$ and write $v_0=[\bar\alpha]^*C$, a section of degree $90\cdot13$. Use the symmetric odd-order lifts $G_R$ on $E[13]$ in this pullback line. The $\bar\alpha$-axis fixes $v_0$ by descent, while $v_t=G_{tP}v_0$, $t\in\mathbf F_{13}$, are independent. Indeed the opposite axis acts on them by the different characters for the perfect commutator pairing, and each is nonzero. Choose $\zeta=\exp(2\pi i/13)$ and write $\zeta^k$, $k\ne0$, for the commutator with sign chosen so that $G_{yQ}v_t=\zeta^{kyt}v_t$. With precisely this pairing constant the odd-order half-Weil law gives
$$
            G_{xP+yQ}v_t=\zeta^{ky(t+x/2)}v_{t+x}.
$$
For example the half exponent follows directly by expressing the symmetric lift as $G_{xP/2}G_{yQ}G_{xP/2}$. Thus it is essential to retain the central phase even though each axis individually splits.

Let $S=\sum_{x,y\ne0}\epsilon(xy)G_{xP+yQ}$ and $\tau=\sum_y\epsilon(y)\zeta^y$. Doing the $y$ sum yields the entire matrix in the basis $(v_t)$:
$$
              S_{t',t}=\tau\epsilon(k/2)\epsilon(t'^2-t^2).
                                                                    \tag{3}
$$
On putting $v_{\rm all}=\sum_{t\ne0}v_t$ and $v_\epsilon=\sum_{t\ne0}\epsilon(t)v_t$, equation (3), divided by $\tau\epsilon(k/2)$, takes the following form:
$$
 \begin{aligned}
       v_0&\longmapsto v_{\rm all},\\
       v_{\rm all}&\longmapsto12v_0-2v_{\rm all},\\
       v_\epsilon&\longmapsto -6v_\epsilon .
 \end{aligned}                                                      \tag{4}
$$
For the second line use $\sum_t\epsilon(a^2-t^2)=-1$ for $a\ne0$, by counting the two-square conic or by the usual quadratic character sum; subtract the $t=0$ contribution. The matrix commutes with dilation by every element of $\mathbf F_{13}^\times$. Its quadratic eigenvalue can therefore be read at $a=1$. For $t=1,2,3,4,5,6$, the six terms $\epsilon(t)\epsilon(1-t^2)$ are $0,-1,-1,-1,1,-1$. The other six are identical by negation. This gives $-6$.

Finally the true trace on the first axis gives
$$
              v_{\rm all}=\xi^{-1}[\alpha]^*C-[\bar\alpha]^*C .
$$
Indeed this is the full thirteen-fiber identity for $C$, minus the term at zero, with its [original phase](../notes/2026-12-10-the-fixed-elliptic-difference-extension-and-the-exact-central-spectral-density-of-the-coefficient-225-section.md). Undoing the unit pullback on the marked inert formal disk, its integral coordinate is $[\xi^{-1}(1+T)^{b_p}-1]G_C(T)$, with $b_p=\log_p(u)/\log_p(g)$ in the original principal variable. The derivative at the origin is $(\xi^{-1}-1)G_C'(0)$. Thus (1) gives a nonzero regulator with the product ray character at every study prime, while (3)–(4) compute the precise action of those same weights on the magnetic section. The latter first derivative still depends on $G_C'(0)$.
