# R935. Isothermal coordinates and both polar Hopf conditions on the actual affinely stretched ring

This supplies the fixed linear Codazzi operator of [R940B11](R940B11-one-mean-curvature-field-on-the-fixed-material-sphere-and-recovery-of-the-full-position.md) on the whole nonaxisymmetric ring, using only a contraction on a cylinder and Fourier integrals in their bounded direction. The [annular Hopf formula in R866](R866-one-real-mean-curvature-field-and-both-marked-Enneper-Hopf-moments.md) has two physical boundary curves. Here the two ends are regular poles, all angular modes of the conformal factor are retained, and the six real remaining moments come from polar removability. All spatial inputs stay fixed throughout a proposed time family.

## The affine isothermal coordinate

Let
\[
 X=(\rho(r)\cos\phi/\sqrt{P_x},\rho(r)\sin\phi/\sqrt{P_y},\tanh r),\qquad
 P_x=\sigma+q,\quad P_y=\sigma-q,\quad |q|<\sigma .
\]
Take $\rho=\operatorname{sech}r\,V$ with $V>0$, smooth in the polar square radius with positive polar limits. This includes the smooth released ring. Define $x(0)=0$ and
\[
 \frac{dx}{dr}=\frac{\sqrt{\sigma\,\operatorname{sech}^4 r+\rho_r^2}}{\rho}.
\]
With both horizontal factors replaced by $\sigma$ the metric becomes $(\rho^2/\sigma)(dx^2+d\phi^2)$. Also $dx/dr=1+O(e^{-2|r|})$. The charts $w=\exp(x+i\phi)$ at the south and $\tau=\exp(-x-i\phi)$ at the north differ from regular round material charts by smooth positive radial factors. For the actual metric $g=E\,dx^2+2F\,dx\,d\phi+G\,d\phi^2$ on the cylinder set
\[
 \mu=\frac{E-G+2iF}{E+G+2\sqrt{EG-F^2}} .
\]
The relative eigenvalues of $g$ with respect to the circular metric lie in $[\sigma/(\sigma+|q|),\,\sigma/(\sigma-|q|)]$. Indeed the two horizontal squared coordinates of the circular immersion acquire these two respective constant factors and the vertical squared coordinate keeps its factor one. Therefore
\[
 \|\mu\|_\infty\le\kappa=
 \frac{\sqrt{(\sigma+|q|)/(\sigma-|q|)}-1}
      {\sqrt{(\sigma+|q|)/(\sigma-|q|)}+1}<1 .
\]
The cap sharpness does not enter this bound. In the frozen continuous ring, $\sigma=21/25$ and the archived $q<.073$ give $\kappa<.044$.

Write $z=x+i\phi$, $\partial=(\partial_x-i\partial_\phi)/2$, $\bar\partial=(\partial_x+i\partial_\phi)/2$. With $e(\phi)=\cos\phi/\sqrt{P_x}+i\sin\phi/\sqrt{P_y}$ choose the continuous degree-zero branch of $\arg e-\phi$. A lift with the correct two polar linear parts is
\[
 f_0=z-\tanh x\,\log|e(\phi)|+i(\arg e(\phi)-\phi).
\]
At the south its exponential has leading part $e^x e(\phi)$. At the north $\exp(-f_0)$ has leading part $e^{-x}\overline{e(\phi)}$. These are the appropriate complex coordinates of the actual tangent ellipse up to constant scale. The smooth polar expansions of $g$ in these tangent coordinates have constant isotropic term, with an $O(e^{-2|x|})$ remainder and the same decay for its bounded-order angular derivatives. This follows also from the graph over the physical horizontal tangent plane: the height gradient vanishes to first order at each tip, and the relation of $\rho$ to $e^{-|x|}$ has a constant leading factor and a relative quadratic radial remainder. Hence $r_0=\mu\partial f_0-\bar\partial f_0$ is $O(e^{-2|x|})$ and belongs to $L^2(\mathbb R\times S^1)$.

On this cylinder let $\mathcal S$ have Fourier multiplier $(i\xi+m)/(i\xi-m)$ for real axial frequency $\xi$ and integer angular frequency $m$, away from the measure-zero double origin. It is an $L^2$ isometry and $\partial u=\mathcal S\bar\partial u$ for a single-valued periodic correction $u$ of finite Dirichlet energy. The identity follows on all nonzero frequencies, including the nonzero axial frequencies at $m=0$. A constant gradient is excluded by its infinite energy on the cylinder. Consequently the unique solution
\[
 b=(I-\mu\mathcal S)^{-1}r_0=\sum_{j\ge0}(\mu\mathcal S)^j r_0
\]
has tail after terms $j=0,\ldots,N$ of norm at most $\kappa^{N+1}\|r_0\|_2/(1-\kappa)$. The zero-single-valued-angular-period gradient with $\bar\partial u=b,\ \partial u=\mathcal S b$ gives an $u$ up to one complex constant. Equivalently, take the smooth uniformization of this metric sphere with the two material poles sent to zero and infinity, and lift its logarithm to $f$. Then $\bar\partial f=\mu\partial f$. In the physical tangent-plane coordinates the leading isothermal change at a pole is a nonzero complex similarity. Hence $f-f_0$ tends to a constant at each end with $O(e^{-|x|})$ first derivatives there. Its finite-energy derivative solves the preceding equation and is therefore exactly the convergent Neumann sum. The two end constants can differ. Adding one common complex constant fixes the residual scale and longitude. In particular the globally defined solution represents a genuine isothermal chart. The $L^2$ tail estimate alone does not control pointwise Jacobians of a truncated finite-box approximation.

## The signed Fourier integration and the six real conditions

In the true coordinate $f=s+i\theta$ write $g=W(ds^2+d\theta^2)$. A real signed mean function is denoted here by $H$. For a real symmetric second form $B$, put $q_H=(B_{ss}-B_{\theta\theta})/2-iB_{s\theta}$. The two linear Codazzi equations are
\[
 (\partial_s+i\partial_\theta)q_H=W(\partial_s-i\partial_\theta)H .
\]
For example $B_{\theta\theta,s}-B_{s\theta,\theta}=W_s H$ and $B_{s\theta,s}-B_{ss,\theta}=-W_\theta H$. With Fourier convention $a_j=(2\pi)^{-1}\int a(\theta)e^{-ij\theta}d\theta$, set $v_j=(q_H-WH)_j$. Integration by parts in the angular derivative of the product gives
\[
 v_j'-jv_j=f_j,\qquad f_j=2j(WH)_j-\big[(W_s-i W_\theta)H\big]_j .
\]
In particular the operator can use an undifferentiated input $H$. Its bounded branches are
\[
 v_j(s)=
 \begin{cases}
 -\displaystyle\int_s^\infty e^{-j(y-s)}f_j(y)\,dy,&j>0,\\
 \displaystyle\int_{-\infty}^s e^{j(s-y)}f_j(y)\,dy,&j<0,\\
 \displaystyle\int_{-\infty}^s f_0(y)\,dy,&j=0.
 \end{cases}
\]
Here $f_0$ inside these integrals denotes the angular-zero source coefficient, independently of the preceding coordinate lift. The extra requirements are exactly
\[
 \int_{\mathbb R} f_0\,ds=0,\qquad
 \int_{\mathbb R}e^{-s}f_1\,ds=0,\qquad
 \int_{\mathbb R}e^s f_{-1}\,ds=0 .
\]
Each is a complex equality; the underlying six real conformal-Killing tests may be dependent for a material with genuine Killing fields. Keeping both signed $j=\pm1$ matters even when $H$ is real because $q_H$ can be complex.

To verify necessity, a smooth covariant quadratic differential in the plane $w=\exp(s+i\theta)$ has cylindrical coefficient equal to $w^2$ times its plane coefficient. Thus $q_H=O(e^{2s})$ at the south. At the north the analogous bound in $\tau=1/w$ is $O(e^{-2s})$. Also $W=O(e^{-2|s|})$. Multiplication of the three equations for $j=0,\pm1$ by $e^{-js}$ and integration gives the tests.

For sufficiency one can use the original source $a=W(H_s-iH_\theta)$ instead of $f$; the three weighted integrals agree because the difference is an integrating-factor derivative of $WH$. Smooth $H$ and the polar expressions for $W$ imply $|\partial_\theta^k a|\le C_k e^{-3|s|}$ at both ends, for each fixed $k$. Consequently $|a_j(s)|\le C_N(1+|j|)^{-N}e^{-3|s|}$ there. At the south, negative modes are integrated from that end and have the required decay. The tests for $j=0,1$ permit integration from the south without a constant or a slow $e^s$ term. For positive $j\ge2$ integrate backward from a fixed interior $s_*$ with bounded, rapidly decaying Fourier coefficients there. The homogeneous term is $O(e^{j s})$ at the south. Integrating the $e^{3s}$ source gives $O(e^{2s})$ for $j=2$, $O((1+|s|)e^{3s})$ for $j=3$, and an $O(e^{3s}/(j-3))$ term for $j>3$ besides a rapidly decaying multiple of $e^{j(s-s_*)}$. These bounds sum uniformly with any fixed number of angular derivatives by increasing $N$. The reversed argument at the north uses the $j=-1$ moment. Thus the cylindrical solution is $O(e^{-2|s|})$ and the plane coefficients at both poles are bounded. Their local $\bar\partial$ equations have smooth right-hand side. Subtracting a smooth local Cauchy solution leaves a bounded holomorphic function on a punctured disk, whose singularity is removable. This proves smoothness over both poles. The homogeneous equations have no solution regular at both poles except zero, either by the same mode formulas or because the sphere has no holomorphic quadratic differential.

The recovered second form in this chart has matrix
\[
 \begin{pmatrix} WH+\Re q_H&-\Im q_H\\-\Im q_H&WH-\Re q_H\end{pmatrix}.
\]
The remaining complete Gauss equation is $H^2-|q_H/W|^2=K_g$. The construction is linear in $H$ until this last quadratic equation, and it applies separately at every time of one fixed material. For a smooth exact bending $\int H\,dA$ is constant, giving a further independent physical condition on trial increments where it is not redundant. The nonconstant-time Gauss solution, actual reconstructed positions, reach, and registered motion still require separate verification.

The finite implementation uses a periodic axial box only for the Beurling correction, retains its zero-mode linear axial part, and measures the actual induced conformality and equation residual. Its Hopf solve independently anchors the two polar ends for $j=0,\pm1$ and reports its finite moment correction and original first-velocity comparison. Expanding the spatial rule, angular spectrum, polar box and time representation tests distinct approximation errors. These finite operations do not inherit an uncomputed all-space error from the infinite-cylinder identities.
