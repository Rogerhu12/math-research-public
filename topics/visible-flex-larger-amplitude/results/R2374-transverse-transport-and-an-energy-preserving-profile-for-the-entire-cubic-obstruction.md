# R2374. Remove the second cubic obstruction term by transport of the periodic profile

**Theorem.** On a smooth asymptotic rectangle let $B_{11}=B_{22}=0$, $B_{12}=b\ne0$ and let $\Gamma$ be the Christoffel symbols of the carrier. The two full cubic obstructions for sinusoidal waves have only two harmonics each. One is transverse amplitude transport. The other can be removed by a change in the *shape of each individual periodic profile*, preserving both prescribed quadratic energies. This statement is local and includes a no-fold condition. It concerns the complete order-three coefficient and allows a slow normal height.

### Two arbitrary profiles

Use slow coordinates $(u,v)$ and fast angles $(U,V)$. Replace the sines of R2238 by smooth mean-zero periodic profiles $F(\xi),H(\eta)$, even about $\pi/2$, possibly depending on both slow coordinates. Write $p=F'$, $q=H'$, $A^2=\langle p^2\rangle$, $D^2=\langle q^2\rangle$. Take the same
$$
 T=(\xi,\eta)+\frac{p+q}{2b}(1,1),\qquad J=1+\frac{p'+q'}{2b}>0.
$$
Use the same $W,Z$ and zero-mean primitives as in R2238. The differentiation there does not require sinusoidal profiles. In particular
$$
 W_U=-p,\quad W_V=-q,\quad
 Z_{1,U}=(A^2-p^2)/2,\quad Z_{2,V}=(D^2-q^2)/2,
$$
$$
 Z_{1,V}=-(D^2+q^2)/2-2bH-pq,\qquad
 Z_{2,U}=-(A^2+p^2)/2-2bF-pq.
$$
This proves the same pointwise quadratic cancellation. The line change is a diffeomorphism by monotonicity along the diagonal.

For either slow coordinate $i$ put
$$
 M^i_k=\partial_i Z_k+\partial_i(W+f)\,\partial_{y_k} W,\qquad y=(U,V),
$$
with $f$ the slow normal height and slow derivatives taken at fixed $y$. In the physical Gram expansion the cubic coefficient is
$$
 (R_3)_{ik}=M^i_k+M^k_i-2\Gamma^l_{ik}Z_l .
$$
Indeed the slow derivative of the dual tangents gives the connection term, while the product of the order-one normal derivative and the order-two normal derivative gives the displayed product in $M$. The slow normal derivative of the moving frame is tangential and drops out of this product.

### All line potentials at full wave amplitude

Define
$$
 C_i=\partial_U M^i_2-\partial_V M^i_1.
$$
Writing a dot for slow differentiation at **fixed inverse phases** gives
$$
 C_i=\tfrac12\partial_i(D^2-A^2)+2\partial_i b(H-F)
       +2b(\dot H_i-\dot F_i)+(q^2-p^2)\partial_i b/b.
$$
To check the phase convention, first take the slow derivative of $Z_{2,U}-Z_{1,V}$ at fixed $y$ and add $q\partial_i p-p\partial_i q$. For $s=(p+q)/(2b)$ the derivative of $H-F$ then includes $(p-q)\partial_i s$. Combining with $(q-p)\partial_i(p+q)$ leaves exactly the last displayed term.

For $\Phi=\alpha(\xi)$ and $\Sigma=\operatorname{cof}D_y^2\Phi$ take normalized torus means. Integration by parts pairs $M^1$ with the first stress row to give $\langle\Phi_V C_1\rangle_y$ and $M^2$ with the second row to give $-\langle\Phi_U C_2\rangle_y$. Now
$$
 J\Phi_V=-\alpha' q'/(2b),\qquad J\Phi_U=\alpha'(1+q'/(2b)).
$$
Products with an $\eta$-only part in $C_i$ vanish after averaging $\alpha'$. Products between $q'$ and a $\xi$-only part vanish as well. For the connection terms a single integration by parts and the four entries of $DZ$ above give
$$
 \langle\Sigma_{11} Z_k\rangle_y=\langle\Sigma_{12} Z_k\rangle_y=0,\quad
 \langle\Sigma_{22} Z\rangle_y=
 \left\langle\alpha'(\xi)\big(p^2/2,\,2bF+p^2/2\big)\right\rangle_\xi .
$$
Here the only cross averages needed are $\langle q'\rangle=\langle q'q\rangle=0$. Thus
$$
 \langle\Sigma:R_3\rangle_y=\langle\alpha' L_1\rangle_\xi,\qquad
 L_1=4[\partial_v(bF)-\Gamma^2_{22} bF]+c_1p^2,\qquad
 c_1=2b_v/b-\Gamma^1_{22}-\Gamma^2_{22}.
$$
The derivative in $L_1$ holds $\xi$ fixed. The second formula $L_2$ interchanges $1,2$, $u,v$, $F,H$ and $p,q$. These two functions being constant in their respective phases is necessary and sufficient for periodic removal of the cubic coefficient. Indeed the pairings are exactly the distributional tests of the two marginals of $J(\mathcal C R_3)\circ T$ in R2405. The reflection argument of R2350 removes all constant-mode requirements even at zero amplitude. For $F=\sqrt2 A\sin\xi$, subtracting the mean gives
$$
 L_1-\langle L_1\rangle=4\sqrt2[\partial_v(bA)-\Gamma^2_{22}bA]\sin\xi+c_1 A^2\cos(2\xi).
$$
In particular controlling only the first harmonic need not control the cubic coefficient.

### A profile that removes the second obstruction term

Take $p_0(r)=\sqrt2\cos r$, and for each slow position solve the inverse of
$$
 \xi=r+\sigma p_0(r),\qquad P(\xi,\sigma)=p_0(r).
$$
Impose $|\sigma|\sqrt2<1$. Then $P$ is smooth and odd under $\xi\mapsto\pi-\xi$. Its mean and mean square are zero and one by the change of variable, since all integrals of $p_0^j p_0'$ vanish. Its unique zero-mean primitive $F_*(\xi,\sigma)$ is even. The elementary implicit derivative $P_\sigma=-P P_\xi$ gives
$$
 (F_*)_\sigma=-(P^2-1)/2 .
$$
Choose $F=A F_*$ and integrate the single slow equation
$$
 \sigma_v=c_1 A/(2b).
$$
Substitution gives exactly
$$
 L_1-\langle L_1\rangle=4[\partial_v(bA)-\Gamma^2_{22} bA]F_* .
$$
Apply the exchanged construction independently to $H$. No division by $A,D$ is needed. For fixed smooth tapers scaled sufficiently small, integrate from zero at one end of each transverse interval. The two profile no-fold bounds and $J>0$ then hold uniformly on a compact rectangle with $|b|$ separated from zero. For larger amplitudes all three inequalities require explicit checks. Where the amplitudes vanish the profiles themselves vanish, regardless of their accumulated phase shifts. Joint reflection still holds, and the R2350 mixed-mode correction is smooth through the cutoffs.

In particular nonzero transported data satisfying the two homogeneous scalar transport equations on a rectangle have a physical realization with uniform $O(h^4)$ Gram remainder there, provided these margins hold. Such data cannot vanish at one end of a characteristic and reappear on that same line. The construction therefore leaves a genuine transverse cost on compact tapers and requires single-valued phases or a separate matching check on a closed annulus.
