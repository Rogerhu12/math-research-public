# R2346. Invert the next double wave cell equation including both fast periods

**Exact next-order cell range.** Use [R2238](R2238-two-interacting-asymptotic-waves-with-a-pointwise-gram-identity.md) with both amplitudes nonzero and its strict denominator margin. Write $T=(U,V)$ as a function of $\xi,\eta$, and
$$
 a=p'/(2b),\quad d=q'/(2b),\quad J=1+a+d .
$$
A smooth periodic tensor $R(U,V)$ is the metric variation
$$
 DZ+(DZ)^T+dW\otimes dw+dw\otimes dW-2wB
$$
of a periodic tangential and normal corrector $(Z,w)$ if and only if the scalar
$$
 r=R(T_\xi,T_\xi)/2,\quad s=R(T_\eta,T_\eta)/2,\qquad
 H=(\partial_\eta r+\partial_\xi s)/J
$$
has zero integral on every horizontal and vertical circle. The evaluation of $R$ here is at $T(\xi,\eta)$. **There is no further constant-matrix condition.** All derivatives in the metric variation are in the original fast variables $U,V$.

### Direct inversion with the two periods

Put $A=Z+w\nabla W$, $M=B+D^2W$. The variation is $DA+(DA)^T-2wM$. From $W_U=-p,\ W_V=-q$ it follows that
$$
 (DT)^T M(DT)=bJ\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$
Keep the original two Cartesian entries of $A$ and evaluate them at $T$. For $S=A_1+A_2$ the diagonal equations reduce exactly to
$$
 (A_1)_\xi=r-a S_\xi,\qquad (A_1)_\eta=(1+d)S_\eta-s .
$$
Their compatibility is $S_{\xi\eta}=H$, proving necessity. Conversely solve it by taking a primitive in each variable with zero mean, giving $S_0$. Call the two right sides at $S_0$ the entries of a closed one-form. Its mean horizontal and vertical entries along the respective circles are constants $c_1,c_2$. Set
$$
 S=S_0+f(\xi)+g(\eta),\qquad
 f'=c_1 a/\langle a^2\rangle,\qquad
 g'=-c_2 d/\langle d^2\rangle .
$$
Both are derivatives of periodic functions since $a,d$ have zero mean, and their squared means are positive. The modified one-form is still closed and now has both periods zero. Integrate it for $A_1$ and take $A_2=S-A_1$. With $R_{12}^*=R(T_\xi,T_\eta)$, use
$$
 w=\frac{T_\xi\cdot A_\eta+T_\eta\cdot A_\xi-R_{12}^*}{2bJ},\qquad
 Z=A-w\nabla W .
$$
This solves the remaining equation without any integration constants to fit.

### The part which needs transport

For arbitrary data put $H_0=\langle H\rangle_\xi+\langle H\rangle_\eta-\langle H\rangle_{\xi,\eta}$. The integral of $JH_0$ is zero since $J$ is the sum of two one-variable functions and $\int JH=0$. Solve $\Delta u=JH_0$ on the torus with zero mean by Fourier series. Leave a tensor with pulled-back entries $(2u_\eta,0,2u_\xi)$ in the order $11,12,22$. Subtracting this tensor from $R$ gives scalar $H-H_0$, hence the remainder is exactly correctable. This is one explicit residual representative, without an optimality claim.

In a smooth slow family with both amplitudes bounded away from zero, fix zero means in the primitives. Inverses, derivatives and the solutions above then vary smoothly. If the physical expansion has unwanted coefficient $-R$ at order $h^3$, add $h^3 w n+h^4 Z_i P^i$ to the R2238 position. The tangent cross term, normal curvature term and product with the original fast normal derivative at that order give precisely the variation above. Remaining terms are uniformly $O(h^4)$ in Gram and the curvature change is $O(h)$ on compact subpatches. At a taper, division by the mean squares requires a separate estimate. In particular this local inversion by itself does not pay for the physical transition or the surviving two one-variable functions.
