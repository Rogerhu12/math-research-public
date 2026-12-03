# One intrinsic hemisphere eigenfunction certifies the weighted normal tube after uniformization

Let $(M,g)$ be a smooth two-sphere with a smooth isometric reflection $j$ whose fixed set is a simple separating circle. Let $w=w\circ j$ be smooth. Use the radial quantities
$$
 r=\sqrt{2w},\quad s=\sqrt{r^2-|dw|_g^2},\quad
 h=r^{-2}(g-dr^2),\quad B=(g-\nabla_g^2 w)/s,\quad
 \delta=\|1-K_h\|_\infty.
$$
Assume $0<s_0\le s\le r\le R$ and $\|g^{-1}B\|\le k_0$. Choose one of the two open hemispheres $M_+$, and on it solve just the first Dirichlet eigenvalue problem
$$
 -\Delta_h\phi=\mu\phi,\qquad \phi|_{\partial M_+}=0,\qquad \phi>0\text{ on }M_+.
$$
Extend $\phi$ oddly and fix its scale by $\int_M\phi^2\,dA_h=\operatorname{area}(h)/3$. For $\rho>0$, $0<\lambda\le1$, define the real functions
$$
 n_*={s\over r}\left(\phi-r^{-1}\langle dr,d\phi\rangle_h\right),
 \qquad
 P_*=s-\rho-(1-\lambda)\big(r\phi\,n_*-\rho n_*^2\big).
$$
If $P_*>\eta$ everywhere and $\|g^{-1}B\|<1/\rho-\eta$, then for sufficiently small $\delta$ the radial uniformization gives an actual closed embedded position with $D\le2\max r$, full signed normal-tube radius at least $\rho$, and relative metric error $O(\delta)$. The required smallness can depend on $s_0,R,k_0,\rho,\eta$. In particular the radial support $s$ may be smaller than $\rho$. The intended anisotropy for the wide-sphere bridge is $\lambda=.23$.

## Identification of the physical height

Use the centered effective uniformization of the smooth metric $h$. For $\delta$ sufficiently small it gives a map $\omega:M\to S^2$ with $h'=\omega^*\sigma=e^{2q}h$ and $\|q\|_\infty+\|dq\|_{h,\infty}=O(\delta)$. This follows from the centered theorem of Klainerman–Szeftel and the round Poisson equation. The underlying Darboux identity is $1-K_h=(r/s)^4\,[\det(g^{-1}(g-\nabla^2w))-K_gs^2]$. [Klainerman–Szeftel, Theorem 3.1 and Corollary 3.8](https://arxiv.org/pdf/1912.12195)

The uniqueness up to $O(3)$ of the centered uniformizing pair implies that $\omega j\omega^{-1}$ is a round isometry. It is an involution fixing a whole simple circle pointwise and reversing orientation. It is therefore reflection through a plane through the origin. Rotate that plane to $z=0$ and choose the sign of $e_z$ to send $M_+$ to the upper hemisphere. Let $z$ denote height on the unit sphere.

In these coordinates set $h=b\sigma$, where $b=e^{-2q\circ\omega^{-1}}=1+O(\delta)$ uniformly. The odd reflection of $f=\phi\circ\omega^{-1}$ is a weak eigenfunction on the sphere and is smooth by elliptic regularity. The weak Dirichlet equation on the round upper half has the same Dirichlet energy as $\sigma$ in dimension two and denominator $\int b f^2$. By comparison with its first round eigenvalue $2$, one has $\mu=2+O(\delta)$. On the full sphere,
$$
 (-\Delta_\sigma-2)f=(\mu b-2)f.
$$
The only degree-one spherical harmonic odd across the equator is $z$. Write $f=c z+v$ with $v\perp z$ in round $L^2$. The odd orthogonal complement has eigenvalues at least $6$. The right side has $L^2$ norm $O(\delta)$ because the chosen normalization bounds $\|f\|_2$. The spectral gap gives $\|v\|_{H^2}\le C\delta$. Consequently $\|f\|_\infty$ is bounded. The same equation with its right side now bounded in $L^p$ for any fixed $p>2$ gives $\|v\|_{W^{2,p}}\le C_p\delta$ and hence $\|v\|_{C^1}\le C_p\delta$. Positivity on the upper hemisphere gives $c>0$, and $\int b f^2=\int b/3$ with $\int z^2=4\pi/3$ gives $c=1+O(\delta)$. Transferring to $M$, this proves
$$
 \|\phi-z\circ\omega\|_{C^1(h)}\le C\delta .
$$
This estimate uses neither a derivative of $K_h$ nor a chosen approximate polar eigenfunction. A numerical application must control the original residual and the eigenfunction enclosure used for $P_*$.

## Evaluation of the actual support, shape and all offsets

For $X=r\omega$ let $N$ be its outward unit normal and $s_X=X\cdot N$. Its metric is $g_X=dr^2+r^2h'$. The radial graph has $s_X>0$, and $s_X^2=r^2-|dw|_{g_X}^2$. The conformal estimate, the strict $s_0$ lower bound, and uniform equivalence of $h,g$ give $|s_X-s|=O(\delta)$. With height coordinate $z_\omega=z\circ\omega$ the exact normal and height satisfy
$$
 N={s_X\over r}\big(\omega-r^{-1}d\omega(\nabla_{h'}r)\big),\qquad
 N_z={s_X\over r}\big(z_\omega-r^{-1}\langle dr,dz_\omega\rangle_{h'}\big),
 \qquad X_z=r z_\omega.
$$
The eigenfunction estimate yields $|N_z-n_*|+|X_z-r\phi|=O_{s_0,R}(\delta)$. Since $A=\operatorname{diag}(1,1,\lambda)$,
$$
 N\cdot A(X-\rho N)=s_X-\rho-(1-\lambda)(X_zN_z-\rho N_z^2)
                     =P_*+O(\delta).
$$
Also $\nabla_g(g_X-g)=O(\delta)$ because $g_X-g=(e^{2q}-1)(g-dr^2)$ and $\nabla_g^2r$ is bounded by the stated radial and shape bounds. The true form $B_X=(g_X-\nabla_{g_X}^2w)/s_X$ satisfies $\|g_X^{-1}B_X-g^{-1}B\|_g=O(\delta)$. Thus the whole surface has strict curvature and weighted-support margins. Support at offset $d$ increases by $(d+\rho)N\cdot AN$ for $d\in[-\rho,\rho]$. The transverse-flow covering theorem now gives injectivity of the entire signed tube and the claimed reach. [Full normal-tube theorem](R938-a-transverse-flow-certifies-the-entire-signed-normal-tube-of-a-closed-surface.md)

If there are smooth exact rigid donors on enlarged open collars with the path-length and cutoff derivative bounds used in radial uniformization, matching their directions by a rigid pose per connected donor changes $\omega$ in $C^2(h)$ by $O(\delta)$. Hence the physical $N,X_z,B_X$ estimates and the strict support margin above persist after normalized cutoff gluing. For a waist donor crossing the reflection circle in the plane $z=0$, choose the registration point on that circle. The image directions and their equatorial tangents for both maps lie in the same horizontal plane, so its pose may be chosen to preserve that plane. A specified relative pose of any additional donor still needs its own compatibility test.

On one fixed smooth material and with fixed strict margins, a sequence with $\delta\to0$ therefore supplies embedded positions whose full common metric error tends to zero. The argument supplies a conditional test, and evaluates neither $\delta$ nor $P_*$ for the distinct already returned finite hard-disk bridge.
