# An infinitesimal rotation field on an ellipsoid is constant on a closed immersed surface

Let $M$ be a connected closed oriented smooth surface, $X:M\to\mathbb R^3$ a $C^2$ immersion, and $u:M\to\mathbb R^3$ a $C^2$ field. Suppose the vector-valued material one-form $u\times dX$ is closed. If there are a constant $c\in\mathbb R^3$, a positive definite matrix $P$ and a constant $r$ such that
$$
 (u-c)^\top P(u-c)=r^2\quad\text{on }M,                                                         \tag{1}
$$
then $u$ is spatially constant. In particular the velocity of any bending with $dV=u\times dX$ is a single infinitesimal Euclidean motion under (1). This is a statement about containment in the boundary of an ellipsoid, not containment in its solid interior. There is no genus, positive-curvature or reach assumption.

Subtracting $c$ preserves closure. For an invertible $L$ with $L^\top L=P$, the identity $(Lz)\times(Lv)=\det(L)L^{-\top}(z\times v)$ shows that $L(u-c)\times d(LX)$ is closed. It suffices to prove the positive constant-length case in Euclidean coordinates. Length zero is immediate.

## The rank-two set

Writing the closure equation in local coordinates yields
$$
 u_1\times X_2=u_2\times X_1 .
$$
In a positively oriented orthonormal tangent frame the two tangential components of this identity show that both $u_i$ are tangent to $X$. The normal component reads $\operatorname{tr}S=0$, where the material endomorphism $S$ is defined by $du=dX\circ S$. Its coefficients are continuous. Write $g=X^*e$ and let $n$ be the consistently oriented normal of $X$.

Let $U=\{p:\operatorname{rank}du_p=2\}$. Since $u\perp du$, at each point of $U$ the tangent plane is $u^\perp$. Locally on that set $u=+rn$ or $u=-rn$, with a constant choice of sign. It follows that $g(S\cdot,\cdot)$ is a symmetric trace-free Codazzi tensor there: it is the signed constant multiple of the second fundamental form. In particular $X$ is minimal on $U$. At any boundary point of $U$, continuity gives a symmetric trace-free limiting $S$ of rank at most one. Such a real endomorphism is zero since its eigenvalues are opposites.

Extend $g(S\cdot,\cdot)$ from $U$ by the zero tensor on its complement. The extension is continuous and trace-free. In isothermal charts of $g$ take its Hopf quadratic differential. On $U$ it is holomorphic by the trace-free Codazzi equations; at the stated $C^2$ immersion regularity one may equally use the weak Codazzi and isothermal-coordinate argument in the registered one-harmonic theorem. Its chart coefficient is now continuous on the complete chart and holomorphic wherever nonzero. Radó's theorem makes it holomorphic on the whole chart. The coefficients transform as a quadratic differential, so this gives a global holomorphic quadratic differential. [Weak Codazzi and the Hopf differential on this same closed material surface](R940B-one-temporal-Fourier-harmonic-on-a-closed-isometric-surface.md) · [Radó's removability theorem, 1924](https://doi.org/10.1007/BF01188068)

If the differential is nonzero, its nonzero locus is dense on the connected surface. This locus lies in $U$, so continuity makes the mean curvature of $X$ vanish on all of $M$. The three coordinate functions of a closed Euclidean minimal immersion are harmonic, hence constant, contradicting regularity. If the differential vanishes identically, $S$ vanishes on $U$, again incompatible with rank two there. Thus $U$ is empty.

## A nonzero rank-one part forces a closed straight line

Suppose $du$ is nonzero somewhere. Choose a constant vector $e$ with $df\ne0$ at such a point for $f=e\cdot u$. Values of $f$ taken in that submersion neighborhood include an open interval. By Sard's theorem for the $C^2$ scalar function on $M$, this interval contains a regular value for the *whole* surface. Choose a connected component $\Gamma$ of its nonempty compact level set. It is a closed regular circle.

Along $\Gamma$, $\operatorname{rank}du=1$ and $\ker du=\ker df$. In local coordinates $(f,y)$ near any point of $\Gamma$, $du(\partial_y)=0$, so $u=\gamma(f)$ locally. The line $\operatorname{im}du$ at the level under consideration is locally constant along the circle, equal to $\mathbb R\gamma'(f)$. It is therefore one fixed spatial line along the entire connected circle. Meanwhile the rank-one endomorphism $S$ has trace zero, hence $S^2=0$ and $\operatorname{im}S=\ker S=\ker df$. Consequently $dX(T\Gamma)=\operatorname{im}du$ at every point of $\Gamma$. A regular closed curve cannot have all its tangents in a single fixed line: its scalar coordinate in that direction attains a maximum, where its derivative would vanish. This contradiction proves $du=0$. The extra $C^2$ assumption on the axis field is used for the global regular value. A $C^1$ field obtained only by differentiating a $C^2$ position is outside that step unless one separately establishes the required regular value.

## Consequence for two material rotation axes and arbitrary common clocks

Take two globally defined $C^2$ material unit fields $a,b$ and a closed immersed motion with
$$
 dX_t=R_a(\alpha(t))R_b(\beta(t))\,dX_*,                                                         \tag{2}
$$
where $R$ is the proper rotation about the indicated axis and $\alpha,\beta$ are $C^1$ scalar clocks. The coframe in (2) must be closed for every $t$. Its time derivative equals $u_t\times dX_t$ with
$$
 u_t=\alpha'(t)a+\beta'(t)R_a(\alpha(t))b,\qquad
 |u_t|^2=\alpha'(t)^2+\beta'(t)^2+2\alpha'(t)\beta'(t)\,a\cdot b .
$$
Thus constant $a\cdot b$ on $M$ forces $u_t$ to be spatially constant at each time. Differentiating closedness gives the hypothesis of the theorem. Integrating the ordinary rigid rotation equation with that single spatial angular velocity gives one proper rotation for the entire material surface. Connectedness supplies only an additional time-dependent translation. The conclusion includes unequal speeds, reversal of a clock, and times where the velocity vanishes.

For the shared clock $\alpha=\beta=\theta$ on an open interval containing zero, one can classify the redundant axes as well. Spatial constancy of $u_\theta=a+R_a(\theta)b$ at $\theta=0$ gives a constant sum $c=a+b$, and differentiating that same constancy there gives a constant vector $a\times b=a\times c$. If $c\ne0$, then $a\cdot c=|c|^2/2$ and $c\times(a\times c)=|c|^2a-(a\cdot c)c$ fix both axes as spatial constants. If $c=0$, the axes cancel pointwise and the product is the identity. Independently, if just one of $a,b$ is already constant in the shared-clock problem, closure of the instantaneous velocity at zero and subtraction of that constant put the other unit field on a sphere as in (1). It too must be constant.

The source of the two-axis coframes is the factorization of a finite temporal Fourier differential. That factorization need not supply two global $C^2$ axes at zeros of its leading coefficient. The result here applies to the globally prescribed axes or to an actual global extension satisfying this regularity. General rational Cartesian positions, varying mutual angles and estimates with a nonzero metric tolerance require their own tests. [Finite temporal Fourier coframes and their material rotation axes](R940B-finite-temporal-Fourier-coframes-and-their-material-rotation-axes.md) 
