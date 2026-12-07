# An exact material momentum shear for the nonlinear radial correction

Fix the physical metric on the negative band and a smooth reference scalar $v_0$. Write $p=v_\tau$, $a=v_\theta$, $J=w^2$, $C=(v_{\theta\theta}+up)/J-1$, $M=(p_\theta-ua)/J$, $W=2v-(a^2+p^2)/J$, and $p_0=(v_0)_\tau$. The standard type-fixed material Hamiltonian acts by
$$
 s=h_\tau+c h_\theta-A\pi,\qquad r=\pi_\tau+\partial_\theta(c\pi-dh_\theta)+Vh,
 \qquad V=(2k+3JF/W)W^{-3/2}.
$$
The operator has $C<0$, $W>0$, including its two turning sections. In the actual R556 neighborhood put $v_0=v_b-q_3+xd_1 A_3$ with the **same** radius, slope and curvature as $v=v_0+z$. Here $z$ denotes the correction about the corrected $-q_3$ center in commit 29272de3c3e44dc2ba974f9219a7b872728dd763. It has only the four real even material modes through frequency nine. The frozen augmentation retains its original profile.

For the integration variable $\xi$ set $C_\xi=(v_{\theta\theta}+u\xi)/J-1$, $W_\xi=2v-(a^2+\xi^2)/J$ and $g_\xi=3C_\xi W_\xi^{-5/2}$. Define
$$
 \beta=\int_{p_0}^{p}g_\xi\,d\xi,\qquad \widetilde\pi=\pi+\beta h .
$$
For the actual differential equation, $W_\xi>.629$ and $|C_\xi|<7.62$ throughout this short real segment: use $W>.630$, $|C|<7.61$, $|p|<3.64$, $J>.990$, $|u|<1.01$ and $|p-p_0|<6.7\,10^{-7}$. In particular $|\beta|<74|z_\tau|$. The finite angular support and $H^1$ bound of the selected zero give
$$
 \|\beta\|_{L^2_\tau L^\infty_\theta}\le74\sqrt7\,\|z\|_{H^1}<4.19\,10^{-7}.
$$

In sheared variables the two sources are exactly
$$
 \tilde s=h_\tau+ch_\theta-A\widetilde\pi+A\beta h,\qquad
 \tilde r=\widetilde\pi_\tau+\partial_\theta(c\widetilde\pi-dh_\theta)
 -A\beta\widetilde\pi+[V-\beta_\tau-(c\beta)_\theta+A\beta^2]h.
$$
Expansion gives $\tilde s=s$, $\tilde r=r+\beta s$. Therefore the already proven inhomogeneous gains apply in raw coordinates, with the momentum source $\tilde r-\beta\tilde s$. Two waves have the same Wronskian in either momentum. Zero-height input has identical momentum, and an arbitrary endpoint conormal graph gains the local multiplication $\beta h$ in the increasing-material-time convention.

The cancellation of the unknown radial acceleration holds throughout the interval and at both roots. Direct evaluation of the determinant gives
$$
 V=g_p p_\tau-kW^{-3/2}-3[(up+J)C+JM^2]W^{-5/2}.
$$
On subtracting $\beta_\tau$, the acceleration term becomes $g_{p_0}(p_0)_\tau-\int_{p_0}^p(\partial_\tau g_\xi)_\xi\,d\xi$. The derivative in the integral holds $\xi$ fixed, with
$$
 (C_\xi)_\tau=(p_{\theta\theta}-k\xi)/J-2u(C_\xi+1),\qquad
 (W_\xi)_\tau=2p-2a p_\theta/J+2u(a^2+\xi^2)/J.
$$
Likewise $(C_\xi)_\theta=v_{\theta\theta\theta}/J$ and $(W_\xi)_\theta=2a-2a v_{\theta\theta}/J$. These formulas keep all endpoint derivatives when differentiating an integral with moving limits. The transformed coefficients use $z$, $z_\tau$ and their physical angular derivatives but no $z_{\tau\tau}$. Their variations can consequently be integrated using the actual $H^1$ size and material Bernstein bounds, with smooth-reference coefficients evaluated on each closed time panel. The separate shell and metric changes are measured against the R497 reference after this fixed-metric comparison. For a weak test remove the derivative of $c\beta$ a second time by writing the corresponding two terms as $-\partial_\theta(c\beta h)+c\beta h_\theta$. This form has no derivative of the shear multiplier in the momentum forcing. The position forcing still contains $A\beta h$ and its ordinary spatial derivative when tested in the strong energy. Computing the full matched finite wave entries still requires their physical forcing and boundary terms.
