# Curvature measures of both independently moving physical affine endpoints

Let $F$ be an oriented regular $C^2$ immersion with unit Gauss map $n$. The oriented curvature measure in its material chart is $d\mu=n^*\omega=K\,dA$, where $\omega$ is the oriented area form of the unit sphere. For a physical linear map $A$ with positive determinant, put $P=A^TA$. Each material point of the new immersion has the exact measure

$$
d\mu_P=(\det P)^{-1/2}(n^TP^{-1}n)^{-3/2}\,d\mu=w_P(n)\,d\mu .
$$

Indeed $n$ is carried to $L n/|L n|$ for $L=A^{-T}$. Taking the determinant with two tangent directions gives the spherical Jacobian $\det L/|Ln|^3$. For a symmetric perturbation $E$ of $P$, write $v=P^{-1}n$ and $d=n^Tv$. Differentiation gives

$$
D\log w_P[E]= -\tfrac12\operatorname{tr}(P^{-1}E)+\tfrac32 v^TEv/d.
$$

The expression vanishes for $E=P$, consistently with exact similarity invariance. The multiplier is positive, so the same formula applies to the integral of the positive part of the curvature measure, including at parabolic points. It also applies against any fixed real material test. The total positive curvature is independent of material registration. Two realizations of one exact metric have equal curvature measures in their common material chart. A regular Gauss support change preserving the material Gauss map leaves this entire measure fixed.

There is also a pointwise linear test on the two dual shapes. Set $C_t=(\det P_t)^{1/3}P_t^{-1}$ and $b_t=\operatorname{sgn}(\mu_t)|\mu_t|^{2/3}$ in a common material chart, writing $\mu_t$ for the original signed density there. Equality after the two affine corrections implies
$
b_t\,n_0^TC_0n_0=b_0\,n_t^TC_tn_t,\qquad C_t,C_0\succ0,\quad\det C_t=\det C_0=1 .
$
This identity includes zero density without division. Opposite signs at one point require a change of the material chart or a world deformation capable of moving its parabolic locus. The diagnostic records the strongest sampled opposite-sign pair and its location. A numerical sign comparison alone does not certify an exact obstruction or a quantitative metric tolerance.

Under the same map the area form gains a factor $\sqrt{\det P}\sqrt{d}$ and Gaussian curvature itself gains $1/(\det P\,d^2)$. Therefore the normalized second and third moments of $r_*^2K$, integrated against the candidate's own area, supply two further tests unaffected by material registration. The same reference length $r_*$ is used across all candidates. For degree $j$ the integral derivative consists of the mean of $(x^j-\overline{x^j})\,\delta\log dA+jx^j\,\delta\log(K_P/K)$ with $x=r_*^2K_P$. The multiplicative factor has a smooth derivative even where $K=0$.

For general smooth world variations and a smooth test $\psi$ on the closed material torus, Cartan's formula yields
$$
\delta\int \psi\,d\mu=-\int d\psi\wedge n^*(\iota_{\delta n}\omega).
$$
Here $\delta n=-\sum g^{ij}(n\cdot\partial_i\delta F)\partial_jF$, obtained by differentiating the three normal equations. Hence this load uses only first spatial derivatives of the varied world field and two of the original surface. The affine result above evaluates a finite change directly from the parent surface.

The implementation integrates the positive mass and sixteen real material Fourier tests on the actual B11 movie, chooses amongst directions already satisfying its proposed metric and geometric constraints by minimizing a nonnegative unconstrained curvature slack, and compares the finite result with six world derivatives transformed directly. Its curvature integral values are numerical diagnostics on the specified grid. The quantitative acceptance still uses the single induced metric of each candidate's own initial world, the actual held spectrum, marked periods, both signed material witnesses and the candidate's own geometry. This entry supplies no universal finite-tolerance curvature obstruction.
