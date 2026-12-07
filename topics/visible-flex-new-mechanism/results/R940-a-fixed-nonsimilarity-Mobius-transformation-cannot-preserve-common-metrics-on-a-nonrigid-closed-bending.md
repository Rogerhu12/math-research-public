# A fixed nonsimilarity Möbius transformation cannot amplify a closed common-metric bending

Let $M$ be a compact connected orientable surface without boundary and let $F_t:M\to\mathbb R^3$ be a family of $C^2$ immersions continuous in $C^1$, with a single induced metric $g$. If there is a fixed spatial point $c$ such that $|F_t(p)-c|$ is independent of $t$ for every material point $p$, then one rotation $A_t\in SO(3)$ about $c$ carries the whole initial immersion to the time-$t$ immersion. In particular, a fixed nonsimilarity Möbius transformation, defined on all the images, cannot take a nonrigid closed family with one exact common metric into a second family with one exact common metric. This applies without any sign condition on the support function and to every genus.

Fix one time. In oriented local orthonormal frames let $A(p)\in SO(3)$ be the unique rotation mapping the two initial tangent vectors and the initial unit normal to their counterparts for $F_t$. This definition is independent of the tangent frame and yields a $C^1$ map on $M$, with $dF_t=A\,dF_0$. Write $X=F_0-c$, $Y=F_t-c$ and $\psi=|X|^2/2=|Y|^2/2$. For any tangent vector $v$,
$$
 \langle Y,dF_t(v)\rangle=d\psi(v)=\langle X,dF_0(v)\rangle .
$$
Thus the tangent components match under $A$. The magnitude of each normal component equals $\sqrt{2\psi-|d\psi|_g^2}$, which is independent of time. By continuity, the signed normal components also agree, including at zeros. Consequently $Y=A X$ throughout $M$.

Differentiating this identity shows $dA(v)X=0$. At $X\ne0$ put $e=X/|X|$. The skew map $A^{-1}dA(v)$ therefore has axial vector $\ell(v)e$ for some real one-form $\ell$ at that point. Exterior differentiation of $dF_t=A\,dF_0$ gives
$$
 \ell(u)\,e\times dF_0(v)=\ell(v)\,e\times dF_0(u).
$$
If $e$ is transverse to the initial tangent plane, the two images of a tangent basis under $e\times dF_0$ are independent, so $dA=0$. If $e$ is tangent, take $W=\operatorname{grad}_g\psi$. Here $dF_0(W)=X$, and choosing $v$ transverse to $W$ in the tangent plane shows $\ell(W)=0$. Hence $dA(W)=0$ everywhere, also at $X=0$ where $W=0$.

The $C^1$ vector field $W$ has a complete flow $\Phi_s$ of $C^1$ diffeomorphisms. The identity $A\circ\Phi_s=A$ shows that the rank of $dA$ is constant along every trajectory. If $dA$ has positive rank somewhere, its open positive-rank set contains a point with $X\ne0$ by immersion. Starting there, whenever $\psi>0$ the radial vector must be tangent and therefore
$$
 \frac{d}{ds}\psi(\Phi_s)=|W|^2=2\psi(\Phi_s).
$$
The ensuing positive exponential persists for all forward time, which contradicts boundedness of $\psi$ on $M$. Thus $A$ is constant. Its value for each time depends continuously on $t$ by evaluation at any fixed material frame.

A fixed nonaffine Möbius map of the one-point compactification of $\mathbb R^3$ has length scale $a/|x-c|^2$, with $a>0$ constant and $c$ its pole. This follows by composing an inversion about its pole with a Euclidean similarity. If the original first form is $g$ for all times and the transformed first form is also fixed, the scalar $a^2/|F_t-c|^4$ is fixed pointwise in material. The preceding theorem finishes the proof. This exact statement does not quantify a single finite metric tolerance, time-dependent ambient transformations, or the sphere-coordinate reparametrizations used to solve the static carrier problem.
