# Two true hard ends bound the mean latitude curvature and can determine the sign on every positive-curvature annulus

**Conditional on an exact thick completion.** Let $g=\lambda(t)^2dt^2+P(t)^2du^2$ be a $C^2$ rotational metric on the bridge between the relieved shoulder and the registered, widened spindle disk. The angular period is $2\pi$. Set $ds=\lambda\,dt$ and suppose a $C^2$ isometric immersion retains both physical hard pieces. Use the principal curvature bound $B=5/H$ forced by the diameter of the two fixed poles and the required reach. In the normal convention $N=X_u\times X_t/|X_u\times X_t|$ write
$$
 n=N\cdot X_{tt}/\lambda^2,\qquad m=N\cdot X_{tu}/(\lambda P),\qquad
 \ell=N\cdot X_{uu}/P^2,\qquad Z=P\langle\ell\rangle_u.
$$
Angle brackets denote the normalized integral over every label on a material circle.

For two interior stations define $V(a,b)=\int_a^b|P_t|dt$. If the left and right hard traces satisfy $Z(0)\le-A_L$, $Z(L)\le-A_R$, then every exact completion satisfies
$$
 Z(t)\le\min\{-A_L+B V(0,t),\,-A_R+B V(t,L)\}
 \le\frac{B V(0,L)-A_L-A_R}{2}.                                      \tag{1}
$$
In particular $B V(0,L)<A_L+A_R$ forces a negative mean circumference curvature everywhere. If $K_g(t)>0$, the second form on that connected latitude is definite with constant sign. A strictly negative mean forces the entire second form there to be negative definite. This includes every component of the positive-curvature region. A local version follows directly from the first minimum in (1). Conversely a positive-definite latitude would have $Z(t)\ge P(t)K_g(t)/B$ and hence require $B V(0,L)\ge A_L+A_R+2P(t)K_g(t)/B$.

Indeed the Codazzi equations in this orthonormal frame are
$$
 \partial_t(P\ell)=\lambda\partial_um+P_t n,\qquad
 \partial_t(P^2m)=\lambda P\partial_u n .                         \tag{2}
$$
They hold distributionally for $C^2$ immersions by differentiating the continuous second fundamental form weakly. The target connection is $C^1$. This also follows by integrating the moving frame equations against smooth periodic test functions and commuting the distributional mixed derivatives. In (2), the angular derivative has zero integral. Thus $Z_t=P_t\langle n\rangle$ as distributions, hence classically since the right side is continuous. Integrate this inequality in both directions and use $|n|\le B$ to obtain (1). No second fundamental form derivative bound was assumed.

## Actual donor constants

On the true planar convex waist, $Z=-1$ by the total turning $2\pi$ and the chosen outward normal. The relieved shoulder starts at $P=R=2.56/\pi$ and has $P_{ss}=q^2P\ge0$, $P_s(0)=0$. Thus the entire variation up to its far rim is $P_L-R$, giving $A_L=1-B(P_L-R)$. This estimate holds even if the unknown exterior breaks the waist's reflection symmetries. [Relieved negative shoulder](R938-a-complete-thick-negative-shoulder-exhausts-the-marked-characteristic-sector-before-a-single-spindle-bridge.md)

On the noncircular spindle disk write $h=0.94$, $S=0.35$, $a=0.6$, $d^2=1-z^2$, $b^2=1-h^2z^2$, $|z|\le a$. Its two positive $dN$ principal curvatures are $b/(Shd)$ and $hd/(Sb)$. The former is at least $1/(Sh)$ and the latter is at least $(h/S)\sqrt{(1-a^2)/(1-h^2a^2)}$ by monotonicity of $d^2/b^2$. Therefore one may take
$$
 A_R=ah\sqrt{\frac{1-a^2}{1-h^2a^2}}
$$
at the original disk rim $P=Sa$. Use the coordinate from pole to the wide rim on the taper and ruled extension. There $P_s>0$, and $dN$ is positive semidefinite. More explicitly its radial component is $(K+m^2)/\ell$ in the $dN$ convention, with $K\ge0$ and $\ell>0$ throughout. Consequently $P\langle\ell_{dN}\rangle$ is nondecreasing towards the wide rim by (2). Reversing the radial coordinate to the bridge convention preserves the circumferential normal curvature. Finally $N\cdot X_{uu}/P^2=-\ell_{dN}$, giving the claimed right bound for the whole widened donor. The lower bound is independent of a discrete shoulder or receiver sample. [Positive taper and true ruled extension](R938-the-actual-nonrotational-spindle-disk-extends-isometrically-to-a-wide-ruled-rim-with-its-full-normal-tube.md)

## Integral tests from second derivatives of a single world position

For integer $k$ write $\widehat f_k=(2\pi)^{-1}\int f e^{-iku}du$. The complete equations (2) imply, for all stations,
$$
 \begin{aligned}
 P(t)\widehat\ell_k(t)-P(0)\widehat\ell_k(0)
  &=\int_0^t\big(ik\lambda\widehat m_k+P_t\widehat n_k\big)\,da,\\
 P(t)^2\widehat m_k(t)-P(0)^2\widehat m_k(0)
  &=\int_0^t ik\lambda P\widehat n_k\,da .
 \end{aligned}
$$
These conditions use the normal and the three second derivatives of the same Cartesian position. Their evaluation on a numerical world using the target $\lambda,P$ is a diagnostic. A single finite quadrature discrepancy gives no quantitative lower bound on the uniform metric error. Formula (1), with verified variation bounds, applies to an exact isometric immersion satisfying the stated curvature budget.
