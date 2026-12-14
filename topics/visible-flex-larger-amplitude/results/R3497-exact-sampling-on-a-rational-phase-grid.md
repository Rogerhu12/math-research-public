# R3497. Exact sampling on a rational phase grid

The odd-multiple factor of R3493 also holds for a curved clock. Let $D>0$, let $\psi$ have positive continuous derivative with $\psi(t+2\pi)=\psi(t)+2\pi n$, and suppose
$$
 D,\quad D\cos\psi,\quad D\sin\psi
$$
are real trigonometric polynomials of degree at most $n$. For every real trigonometric polynomial $p$ of degree at most $n$, sample $f=p/D$ at angles whose phases progress in steps of $2\alpha=2\pi/(2k+1)$ through one circuit of the argument, $k\ge1$. There are $(2k+1)n$ such labels. The ratio of its uniform norm to the sampled maximum modulus, for $p\ne0$, has sharp bound
$$
 C_k=\frac{3-\cos\alpha}{1+\cos\alpha}.
$$
For phase origin $\phi$ at a grid point the example in R3493 with $\psi-\phi$ in place of $nt$ proves sharpness. This applies also to operator-norm upper estimates by R3493's fixed-direction argument.

**Proof.** Normalize as in R3493 at a positive maximum $t_0$ and subtract the phase offset $\psi(t_0)$. Write $\theta(t)=\psi(t)-\psi(t_0)$. Choose the direction of the argument so the nearest grid point $t$ lies at $x=\theta(t)\in[0,\alpha]$, reversing the sign of the phase together with the argument if needed. The crossing proof in R3493 gives $|df/d\theta|\le1$, since the cosine comparison has the allowed numerator after multiplication by $D$ and traverses $n$ full periods. For $0\le j<2n$ let $a_j$ satisfy $\theta(a_j)=j\pi$ on $[t_0,t_0+2\pi)$. The functions
$$
 L_j(t)=\frac{(-1)^j\sin\theta(t)}{2\psi'(a_j)}\cot\frac{t-a_j}{2}
$$
are cardinal at these points. Multiplying by $D$ gives degree at most $n$. Indeed multiplication by $z^n$ for $z=e^{it}$ gives a degree-at-most-$2n$ polynomial for $D\sin\theta$ with factor $z-e^{ia_j}$, canceled by the denominator of the cotangent. The space of remainders vanishing at all $2n$ nodes therefore consists of multiples of $\sin\theta$.

Interpolate $f-\cos\theta$ and subtract $L'_j(t_0)\sin\theta/\psi'(t_0)$ from each cardinal to impose zero derivative at $t_0$. For $0<x\le\alpha$ this gives
$$
 f(t)=\cos x+\sum_{j=1}^{2n-1}
 \frac{\sin x\sin((t-t_0)/2)\,[1-(-1)^j f(a_j)]}
 {2\psi'(a_j)\sin((a_j-t_0)/2)\sin((a_j-t)/2)} .
$$
Each weight is positive and the odd weights sum to $(1-\cos x)/2$ by the constant function. The odd nodes are all at phase distance $\alpha-x$ from the grid. Thus with $M$ the sampled norm, R3493's inequality $M\ge\cos x+(1-\cos x)(1-M-\alpha+x)/2$ and its conclusion apply. If $x=0$, then $M=1$ already.

**Clock and rounding.** In particular use a polynomial $Q$ of degree $d\le n/2$ with no zeros in the closed unit disk. For $D=|Q(e^{it})|^4$ and $\psi=nt-4\arg Q(e^{it})$ one has $D e^{i\psi}=e^{int}\overline{Q(e^{it})}^4$, so all three degree bounds hold. The argument of $Q$ has zero winding. Each root $a$ contributes $\Re(z/(z-a))<1/2$ to its derivative on the unit circle, proving strict positivity of $\psi'$. If the actual samples lie within phase error $\varepsilon$ of the corresponding exact mesh labels, $C_k\varepsilon<1$, the upper factor becomes $C_k/(1-C_k\varepsilon)$ by the derivative bound before normalization. The same estimate applies to a half-grid reflected using evenness of $f$ and a phase odd about the grid origin.
