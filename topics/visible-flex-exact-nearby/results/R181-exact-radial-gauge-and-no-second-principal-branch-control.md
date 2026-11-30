# Exact radial coordinate freedom in the two potential representation

For any increasing smooth diffeomorphism $f$ of the auxiliary $x$ line equal to the identity at the waist and polar ends (or supported in one open cap), set
$$
\widetilde h(x)=\frac{h(f(x))}{\sqrt{f'(x)}},\qquad
\widetilde y_g(x)=\frac{y_g(f(x))}{\sqrt{f'(x)}}.
$$
If $h''=kh$ and $y_g''=(q+k)y_g$, two differentiations give
$$
\widetilde q=(f')^2 q\circ f,\qquad
\widetilde k=(f')^2 k\circ f-\tfrac12\{f,x\},\qquad
\{f,x\}=\frac{f'''}{f'}-\tfrac32(f''/f')^2.
$$
Indeed the first-derivative term in $(u\circ f/\sqrt{f'})''$ cancels identically. Moreover $d\widetilde\tau=dx/\widetilde h^2=d(\tau\circ f)$ and $\widetilde w_g=\widetilde y_g/\widetilde h=w_g\circ f$. Thus the reconstructed geometric meridian as a function of $\tau$, and the entire surface of revolution up to reparametrization, coincide exactly. In particular its physical variables $a$, $P=h^4q$, $\gamma$, and the two unnormalized Codazzi fields $B,Q$ are composed with $f$ at corresponding points. The high-frequency representation should use this physical coordinate invariance.

Differentiating $f(x)=x+t\psi(x)$ gives the exact gauge tangent
$$ (\dot q,\dot k)=(2q\psi'+q'\psi,\ 2k\psi'+k'\psi-\psi'''/2).$$
At a smooth trial let $w=a^2/(a^2+B)$, $u=Q/(a^2+B)$ and $P=h^4q$. The true first-order principal matrix in the equation for $(B,Q)_x$ is
$$ A=h^{-2}\begin{pmatrix}0&1\\-P w^2-u^2&2u\end{pmatrix}.$$
For an oscillatory radial control $\dot k=\partial_x^2v$, $\dot q=0$, the principal size is $\dot h/h=v$, $\dot y_g/y_g=v$. This follows equally by the elementary one-dimensional parametrix for twice differentiating or the variation ODE in the interior away from endpoints. Also $s=(w_g)_\tau=hy_g'-h'y_g$ obeys $s'=h q y_g$. Thus $\dot s$ and $\dot a^2$ are lower by one radial derivative. At fixed physical state $(B,Q)$ the principal matrix response divided by $v$ is
$$-2A+4q\,A_q,\qquad A_q=\begin{pmatrix}0&0\\-h^2w^2&0\end{pmatrix},$$
where $A_q$ is the leading direct response to the control $\dot q=1$; state changes caused by its oscillatory low-angular source are lower order. Between unequal characteristic eigenspaces the $A$ term vanishes exactly. The relative principal multiplier $4q$ does not depend on which ray visits the same radial position. This is also the leading form of the exact null tangent when $\psi'=-2v$. Thus using $\dot q$ and two-radial-derivatives-precompensated $\dot k$ as two independent branch-separating leading controls cannot resolve multipath interference. Separate analytic uses at different orders of a single sequence of resonance rows, as in the cubic moment proof, do not assert that independence.
