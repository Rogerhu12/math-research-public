# R2421. One finite phase and wavelength test covers a continuum of physical double waves

Fix the slow carrier $F$, its smooth phase functions $\ell=(\ell_1,\ell_2)$, the R2238 slow scalar $b\ne0$, the physical normal offset $f$, and the two **physical** amplitude roots $r_1,r_2$. These fields, including their slow derivatives, are fixed as the wavelength scale $h$ varies. The periodic cell uses $A=r_1/h,\ B=r_2/h$. On a compact positive-Jacobian wavelength interval, the exact Gram entries are trigonometric polynomials of degree at most six in each inverse phase and ordinary polynomials of degree at most four in $h$. The actual, oriented normal numerator $J_Y\mathrm{II}_Y$, after multiplication by $h d$ as defined below, has degrees at most eleven, eleven and eight in the two inverse phases and $h$, respectively. On a patch where $r_1,r_2,b$ are constant the first two curvature degrees improve to ten. The slow metric, carrier normal and tangent dual frame may still vary there.

**Proof.** Put $P_j=\sqrt2 r_j\sin\xi_j,\ p_j=\sqrt2 r_j\cos\xi_j,\ m=p_1+p_2,\ w=(p'_1,p'_2)^T$. The inverse phase $\xi$ and the physical fast coordinate $\zeta=\ell+h\phi$, for a constant pair of phase offsets $\phi$, satisfy
$$
 \zeta=h\xi+{m\over 2b}{\bf 1},\quad d=2bh+p'_1+p'_2,\quad
 D_\zeta\xi={d I-{\bf1} w^T\over h d}.
$$
The physical position written at fixed $\xi$ is denoted $\widetilde Y$. The R2238 formula gives $h^2 W=-h(P_1+P_2)-(m^2+r_1^2+r_2^2)/(4b)$. Each component of $h^3 Z$ is a linear combination, with slow coefficients, of $h$ times quadratic trigonometric terms, cubic trigonometric terms, and $h^2$ times linear trigonometric terms. Hence $\widetilde Y$ has degrees at most two in $h$ and three in each phase. In the physical fast variables at frozen slow geometry, $D_\zeta(h^2W)=(-p_1,-p_2)$ and $D_\zeta(h^3 Z)=h^2D_y Z$; the four R2238 formulas for $D_y Z$ contain terms quadratic in the slopes and linear in $bP_j/h$. Thus $D_\zeta Y$ has degree at most one in $h$ and two in each phase.

For a slow material derivative $i$ let $m_i^*=\partial_i[m/(2b)]|_\xi$. Exactly,
$$
 Y_i=\partial_i\widetilde Y|_\xi+(D_\zeta Y)(\ell_i-m_i^*{\bf1}) .
$$
This yields degrees $2,3,3$ for $Y_i$, hence $4,6,6$ for the Gram entries. Treating $Y_i$ as this polynomial in $(h,\xi)$ and differentiating once more gives
$$
 h d Y_{ij}=h d\,\partial_jY_i|_\xi+
       (D_\xi Y_i)(d I-{\bf1}w^T)(\ell_j-m_j^*{\bf1}).
$$
The degrees are at most $4,5,5$, with the phase degrees four when $m_j^*=0$. Taking the scalar product with $(Y_1\times Y_2)/|F_1\times F_2|$, with the consistent sign in an oriented chart, proves the claim. Subtracting $h d ( \mathrm{II}_F+D_y^2W)$ in phase coordinates retains the same degree bounds.

**Finite norming test.** Use $N$ equally spaced angles in each inverse phase and $n+1$ Chebyshev–Lobatto wavelengths in an interval $[h_-,h_+]$. For any symmetric matrix polynomial of degrees $(m,m,k)$ in the phases and wavelength, respectively, its reference spectral maximum on the entire product is at most the sampled maximum multiplied by
$$
 \sec^2(m\pi/N)\,\sec(k\pi/(2n)),\qquad N>2m,\ n>k.
$$
Apply the scalar trigonometric norming inequality successively to each material unit vector. For the wavelength variable, set $h=(h_-+h_+)/2+(h_+-h_-)\cos\theta/2$ and use the even extension to the periodic $\theta$-circle. The reference metric is independent of $h$ and of the phases. The uniform lower bound for the absolute clearing factor is
$$
 h_-\,\big(2|b|h_- -\sqrt2(|r_1|+|r_2|)\big)>0 .
$$
For curvature, norm the cleared normal-numerator error with the carrier metric. Combine its upper bound with the leading second forms and with the Gram distortion as in R2401 and R2417. The family of possible leading second forms is nested as $h$ increases because the two slope rectangles shrink independently. Uniform budgets on additional slow boxes require certified slow coefficients and derivatives there. A feasible closed wavelength interval can be intersected directly with $h=1/m$, $m$ a positive integer, when the two phase functions are normalized circle labels of period $2\pi$.
