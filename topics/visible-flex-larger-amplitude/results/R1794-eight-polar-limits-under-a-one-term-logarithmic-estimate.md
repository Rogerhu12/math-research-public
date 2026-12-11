# R1794. Eight possible polar limits under a one-term logarithmic estimate

Fix the full metric of any pair from [R1751](R1751-two-sided-reach-on-four-pairs-of-closed-isometric-jacobi-spheres.md), or of the tilted family [R1759](R1759-an-affine-balanced-thick-pair-and-its-exact-moving-equatorial-belt.md), including every balanced root there. At the north pole use the **material** coordinates $\xi=r(\cos q,\sin q)$ of the rotational reference, with $k=1/\sqrt{s}$ and $\ell=ky$ on the final monotone end. All matrices below are covariant second forms in this Cartesian material chart. In particular these are not shape operators in the tilted problem.

Let $B$ be the outward second form of any $C^2$ isometric embedding for this metric. Suppose for a continuous matrix function $D(q)$,
$$
   B(r,q)=\frac{D(q)}{\ell}
       +o\!\left(\frac{\log\ell}{\ell^2}\right)                              \tag{1}
$$
uniformly in the angle. Then $D$ is a **constant matrix with at most eight possibilities**. This does not assume a second coefficient, any differentiated error bound, a finite angular spectrum or symmetry. In particular there is no strongly spatially $C^2$-continuous isometric path between the specified ends if (1) holds uniformly also in time. The conclusion also holds if (1) holds at each time separately and the leading coefficient is continuous in time.

This restriction comes from compatibility with actual positions. The algebraic Gauss paths of [R1790](R1790-whole-gauss-paths-and-simultaneous-mirror-breaking.md) alone are not subject to it.

## The metric datum and the use of normal height

Write $e=(\cos q,\sin q)$, $Q=\operatorname{diag}(1,-1)$. Along the reference end,
$$
 p=r\,d\ell/dr=-1+O(\ell^{-1}),\qquad r\,dp/dr=O(\ell^{-2}).
$$
Indeed $p=k/(H'/H-G'/G)$, $H=a_0 y+b_0+$ exponentially small terms and $G\sim c_0 e^{ky}$ with exponentially small relative errors and their first two derivatives. These follow by variation of constants from the R1751 potentials, with $a_0,c_0>0$. The two endpoint heights along the outward pole normal, after subtracting the pole value, have the form
$$
 u_\pm=r^2\left(\frac{\pm f_0}{\ell}
                 +\frac{d_0\pm d_2\cos(2q)}{\ell^2}+O(\ell^{-3})\right),
 \qquad f_0=A\cos(2q),\quad A>0.                                             \tag{2}
$$
The remainder bound includes up to two scaled derivatives $r\partial_r,\partial_q$. Indeed the second-mode coefficient divided by $r^2$ is
$$
 \frac{e_2 G^2\widehat f_2}{LH}
 \left(\frac{G'}G-\frac34\frac{H'}H-\frac{\widehat f_2'}{4\widehat f_2}\right).
$$
The numerator factor $G^2\widehat f_2$ approaches a strictly positive constant with exponentially small error and the bracket tends to $3k/2$. Expanding $1/H$ gives (2) for this mode. The mean height uses $-L\int_y^\infty G^{-2}$ and the eighth mode is $O(r^8/\ell^7)$. The affine map of R1759 preserves the horizontal plane and has third row $(0,0,1)$, with the inverse transpose fixing the vertical vector. The extra height from the inverse transpose on the horizontal bending is $O(r^3/\ell^3)$, including these derivatives. Thus (2) is unchanged. No ambient choice of pose changes the outward coefficients.

For any candidate let $u=(F(\xi)-F(0))\cdot N(0)$. One has
$$
 D^2u=B(N(\xi)\cdot N(0))+\Gamma^j\,\partial_j u=B+O(r)
$$
by $C^2$ regularity and the common $C^1$ metric in this chart. Thus
$\det D^2u=K\det g+O(r)$, and every coefficient at inverse logarithmic orders can be compared directly with (2). No derivative of $B$ is used.

## First coefficient

Rescale $u$ to $\ell(\rho)u(\rho x)/\rho^2$ on fixed annuli as $\rho\downarrow0$. Its Hessian converges to $D(\arg x)$ because $\ell(\rho|x|)-\ell(\rho)=O(1)$ there. Integrating from the origin gives a homogeneous limit $|x|^2 f(\arg x)$ with $f(q)=e^tD(q)e/2$. For detail, use Taylor's integral formula with $u(0)=du(0)=0$. The scaled Hessians on the whole bounded disk are bounded by (1) and monotonicity of $\ell$. Dominated convergence on radial segments gives the function and gradient limits and the local uniform Hessian convergence identifies the $C^2$ limit away from the origin.

In the polar orthonormal frame the Hessian of this homogeneous function is
$$
 \begin{pmatrix}2f&f'\\ f'&2f+f''\end{pmatrix}.
$$
The endpoint determinant at this order is $-4A^2$. Hence
$4f^2+2ff''-(f')^2=-4A^2$. On $f\ne0$ the equation gives smoothness and differentiation yields $f'''+4f'=0$. Every zero is simple since $|f'|=2A$ there. Matching $f,f',f''$ across those isolated zeros continues the very same solution. Consequently
$$
 f=e^t M e=c+b\cos(2q-\phi),\qquad b=\sqrt{A^2+c^2},
 \qquad D=2M,\qquad \det M=-A^2.                                             \tag{3}
$$

## A forced angular derivative at each characteristic

For a constant matrix $M$ as in (3), product differentiation gives
$$
 D^2(r^2 f/\ell)=\frac{2M}{\ell}+\frac{P_f}{\ell^2}+O(\ell^{-3}),\quad
 P_f=2(Me\otimes e+e\otimes Me)+f(I-2e\otimes e).
$$
Here and below the Hessian is in the material Cartesian plane. With $J=\operatorname{adj}M$,
$$
 J:P_f=-4A^2+2 f^2-2cf,\quad
 J:D^2(r^2 v(q))=\mathcal L_f v=f v''-f' v'+4c v .
$$
Write the exact residual height as
$$
 u-r^2 f/\ell=r^2 v(\ell,q)/\ell^2 .
$$
By (1) its Hessian is $o(\log\ell/\ell^2)$. Radial integration from zero bounds its first and zeroth jets by that same order times $r$ and $r^2$, respectively. Hence $v$ and every partial derivative of total order at most two are $o(\log\ell)$ uniformly. The coordinate conversion uses $p$ bounded away from zero. The three polar Hessian entries of the residual times $\ell^2$ are
$$
 2v-3v_\ell+v_{\ell\ell},\qquad v_q-v_{\ell q},\qquad
 2v+v_{qq}-v_\ell
$$
up to $O(\log\ell/\ell)$, by the estimates on $p$.

Take the determinant comparison with (2), subtract its leading term and multiply by $\ell^3/2$. The remaining quadratic error is $O((\log\ell)^2/\ell)$. The term from $d_0+d_2\cos2q$ in (2) paired with $\operatorname{adj}(AQ)$ is constant in $q$. Average over $T\le\ell\le2T$. Every term containing an $\ell$ derivative averages to $O(\log T/T)$ by endpoint subtraction. Therefore $\bar v=T^{-1}\int_T^{2T}v\,d\ell$ satisfies
$$
 \mathcal L_f\bar v=F+\epsilon_T,\quad
 F=\mathrm{const}+2f_0^2-2f^2+2cf,\qquad
 \|\epsilon_T\|_\infty=O((\log T)^2/T),\quad
 \|\bar v\|_{C^2}=o(\log T).                                                \tag{4}
$$

Let $q_*$ be any zero of $f$. On a small interval to its right,
$$
 (\bar v''+4\bar v)'=(F'+\epsilon_T')/f
$$
in distributions since $f''=4c-4f$. Integrate from $q_*+T^{-1/2}$ to $q_*+\delta$ with $\delta>0$ fixed and small. Integration by parts on $\epsilon_T$ costs at most $O(\sqrt T\|\epsilon_T\|_\infty)=o(1)$, using $|f|\gtrsim q-q_*$ and bounded $f'$. This is valid for continuous errors by the distributional product rule, with primitive $\epsilon_T/f+\int\epsilon_T f'/f^2$. The integral of $F'/f$ is
$$
                \frac{F'(q_*)}{2 f'(q_*)}\log T+O(1).
$$
The left side is $o(\log T)$, so $F'(q_*)=0$. In particular no smooth second-order ansatz was needed to impose the characteristic compatibility.

## The finite set

Put $\cos\alpha=-c/b,\ \sin\alpha=A/b$ with $0<\alpha<\pi$. At the two directions $2q=\phi\pm\alpha$ one has $f'=\mp2A$. The two conditions $4f_0 f_0'+2c f'=0$ read
$$
 \sin(2\phi+2\alpha)=-c/A,\qquad
 \sin(2\phi-2\alpha)=c/A.
$$
If $c=0$ these give $\phi=0,\pi/2,\pi,3\pi/2$ modulo $2\pi$. Otherwise addition gives $\sin(2\phi)\cos(2\alpha)=0$ and subtraction gives $\cos(2\phi)=(A^2+c^2)/(2A^2)>0$. Either $\cos(2\alpha)=0$, giving $c^2=A^2$, or $\cos(2\phi)=1$, giving the same equality. Thus $c=\pm A$ with $\phi=0,\pi$. These are the other four matrices. Necessity alone was shown.

The initial and final polar coefficients in (2) are $2AQ$ and $-2AQ$. A uniform estimate (1) makes $D$ the uniform limit of the continuous functions $\ell B_t$ on successively smaller material circles. A continuous path in this finite set is constant, contradicting the two values. In particular increasing angular or radial order while fixing a continuous family of ordinary two-term logarithmic polar expansions cannot give the desired **exact** motion. The conclusion does not extend by this argument to bare spatial $C^2$ continuity, which need not control the scaled remainder or even give a leading matrix. It supplies no positive metric error floor at finite accuracy.
