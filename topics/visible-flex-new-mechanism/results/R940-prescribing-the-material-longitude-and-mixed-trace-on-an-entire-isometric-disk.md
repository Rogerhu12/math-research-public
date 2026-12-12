# Prescribing the actual material longitude on an entire isometric pole disk

**Proved.** Keep the [positive cap problem](./R940-actual-isometric-polar-disks-with-a-prescribed-boundary-curve-of-the-Gauss-image.md) with $\rho=.6$, $U=.45$, $s=C\phi$, $C=1.0477$. As there the result holds for any fixed $0<U<\pi/2$. One may prescribe the whole small twist
$$
                     q(\phi)-\phi
$$
of the normal longitude at the **material** boundary instead of prescribing the boundary normal curve as a set. Every sufficiently small $C^{1,\alpha}$ twist odd under the two angular mirrors is attained by a unique nearby normalized $C^{2,\alpha}$ isometric cap. Its normal height on the rim is then output. The same holds for the one-parameter family of mixed data below, which includes the parallel-frame angle by itself. The cap as a compact surface with boundary has reach at least $.4$ for $\rho=.6$ and sufficiently small input. These are genuine cap solutions, with a scalar matching requirement to the waist still remaining.

## A family of boundary conditions

Use the potential $P(q,v)$ of the cited result, $v=-a'(r)$, and set $b=\cos U$, $v_b=b/C$, $h=P-Cvq$. Write $\beta=vS-P$, $S=P_v$ in inverse longitude and use the same letters after evaluation at $q=q(\phi)$ on the boundary. For any fixed $\ell>0$ the data to prescribe as a function of **material** angle are
$$
             D_\ell=h-\ell h_v=(C\ell-b)(q-\phi)-\beta.           \tag{1}
$$
The limiting normalized choice $D_\infty=q-\phi$ is also allowed. In particular $D_{v_b}=-\beta$. On actual caps the angle near zero satisfies
$$
  \sin\beta=\frac{z_\phi}{\rho\sin U\sqrt{1-p^2}},
$$
by taking the vertical component of $E_1$. So the right-hand side of (1) is defined and continuously differentiable as a map into the odd $C^{1,\alpha}$ space even on the trial heights of the cited proof. Use its boundary argument $q[z]$ there and the branch of arcsine near zero. No composition by an unknown inverse circle map is needed.

## The complete derivative on the polar disk

Use the same height equation $B(z)=0$ and additive mean normalization. First solve with prescribed boundary height modulo constants. Its derivative in height is the weighted divergence operator of the cited proof with Dirichlet data modulo constants. This is an isomorphism on the normalized space. In conformal disk coordinates, dividing by the leading coefficient gives the Dirichlet Laplacian plus a compact first-order perturbation. The homogeneous kernel consists of constants before normalization by the maximum principle. Equivalently use ordinary Dirichlet Schauder solvability (D. Gilbarg and N. Trudinger, *Elliptic Partial Differential Equations of Second Order*, 2nd ed., 1983, Theorem 6.14) and shift the solution by its mean. Thus nearby normalized isometric caps depend continuously differentiably on the even boundary height modulo constants.

Let $x=\cos u$, $T(x)=\sqrt{(1-x)/(1+x)}$, and $m=2,4,\ldots$. On boundary increment $\cos m\phi$ the height derivative is
$$
 w=\frac{(1+mx)T(x)^m}{(1+mb)T(b)^m}\cos m\phi .
$$
Indeed it is smooth at the pole, has zero mean and solves
$$
      \partial_x((1-x^2)x^{-2} w_x)+
                      \frac{w_{\phi\phi}}{x^2(1-x^2)}=0
$$
by the derivative $[(1+mx)T^m]'=-mx(m+x)T^m/(1-x^2)$. For general boundary functions the same formula holds for each Fourier coefficient by integrating the linear equation in angle and using uniqueness. At the rim, variations of $p$ at fixed material label and fixed longitude coincide since the base $p$ is constant there. With $d=1-b^2$ one gets
$$
 \begin{aligned}
 \delta p&=\frac{m(m+b)}{\rho(1+mb)}\cos m\phi,\\
 \delta h&=\frac{m+b}{\rho(1+mb)}\sin m\phi,\qquad
 \delta\beta=-\frac{m}{\rho d}\sin m\phi,\\
 \delta q&=\frac{m^2-1+mb+b^2}{\rho d(1+mb)}\sin m\phi .
 \end{aligned}                                                     \tag{2}
$$
The first formula uses $\tan U\,\partial_{\nu_g} w$, the second integrates the first. The last uses $\beta=-b(q-\phi)-h$. In particular even the second harmonic has nonzero response.

For finite $\ell>0$ the multiplier from $\cos m\phi$ to $\sin m\phi$ is
$$
          A_m=\frac{d(m+b)+C\ell(m^2-1+mb+b^2)}
                            {\rho d(1+mb)} .
$$
For $D_\infty$ take the last coefficient of (2). In both cases $A_m>0$ and $m/A_m=c+O(m^{-1})$ with a positive constant $c$. Hence the derivative from even $C^{2,\alpha}$ modulo constants to odd $C^{1,\alpha}$ is an isomorphism. Indeed to invert on a given odd function recover the angular derivative of the boundary height by the sine multiplier $-m/A_m$. The constant part acts by multiplication. The remainder is convolution by an $L^2$ circle kernel since its even extension to negative frequencies is square summable (set unused coefficients to zero). This is bounded on $C^{1,\alpha}$ by the $L^1$ norm of the kernel. Integrating fixes the even boundary value modulo constants and the Fourier identities prove the inverse in both directions. For $\ell=0$ the multiplier has order zero so this particular space pairing is not used. The prescribed normal curve theorem in the cited result uses different data.

The implicit function theorem now proves existence and uniqueness near the round cap. On the given fixed metric the shorter great-circle arc between any two distinct points in the closed cap stays in the cap and has length less than $\pi\rho$, by spherical convexity for $U<\pi/2$. For the stated $U=.45,\rho=.6$ the length is at most $.54<.4\pi$. For a sufficiently small change of height the two absolute principal curvatures are less than $1/.4$ by $C^2$ continuity of the embedding. Along the minimizing arc of length $L$ the projection of the spatial chord on the midpoint tangent is therefore at least $.8\sin(L/.8)$. If a common center at distance $s<.4$ had both endpoints nearest, the one-sided optimality inequalities would bound this component above by $2s\sin(L/.8)$. More explicitly the two endpoint tangents each make angle at most $L/.8$ with the midpoint tangent. The initial vector from the endpoint to the center has nonpositive dot product with the initial tangent and the final one has nonnegative dot product with the final tangent. Dropping these terms gives the stated upper bound, a contradiction. For any other fixed $U<\pi/2$ at $\rho=.6$ the same argument covers $L<.4\pi$ and the remaining compact set of pairs has chord length at least $1.2\sin(\pi/3)>.8$ on the round cap, a strict inequality persisting under small changes.

## Comparison for a mixed trace and what remains to join

Suppose two caps are in the possibly large elliptic class of the [inverse-longitude comparison](./R940-actual-isometric-polar-disks-with-a-prescribed-boundary-curve-of-the-Gauss-image.md#exact-cap-response-and-a-comparison-bound-even-for-large-data). To compare traces now write them as functions of the **spatial** longitude. For $0<\ell<v_b$ one has
$$
   \left\|\frac{P_1-P_2}{v}\right\|_\infty
       \le\frac{\|D_{\ell,1}-D_{\ell,2}\|_\infty}{v_b-\ell}.
$$
Indeed the left supremum is attained at the boundary since the difference tends to zero at the pole. Interchanging solutions if necessary, at a positive maximum of $w=(P_1-P_2)/v$ one has $w_v\le0$ in the inward direction. The trace difference is $(v_b-\ell)w-\ell v_b w_v$ there. This comparison has different input coordinates from the local existence theorem.

For actual joining one can impose the incoming $q(\phi)$ in material coordinates by the local result. The output $p(\phi)$ is then a definite scalar function to compare with the incoming height of the normal. If these agree, the first jets of the normal and of the position differential match by the cited collar equations under their nondegeneracy hypotheses. For linearized computation, writing a boundary perturbation of $p$ in cosine modes, the required $q-\phi$ has corresponding sine coefficients multiplied by
$$
                 \frac{m^2-1+mb+b^2}{d\,m(m+b)} .
$$
These factors are positive and bounded above and below for the whole sequence, so changing the incoming variable is effective even for arbitrarily high frequencies at this base cap. A common transition producing the required paired traces at all times is still needed.
