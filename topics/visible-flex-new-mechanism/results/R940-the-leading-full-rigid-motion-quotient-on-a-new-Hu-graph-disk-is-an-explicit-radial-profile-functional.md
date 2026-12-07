# The leading marked amplitude of a new Hu graph disk is an explicit profile functional

Hu's Theorem 10.3 produces a particular small smooth parameter interval around a designed radial profile. Its leading angular mode is two. The infinite structure lies in the radial endpoint cells and in the higher even modes of the nonlinear solution. The theorem constructs a family of profiles $w_q$ and heights $z_q$; changing the branch parameter $q$ may change the metric. One first fixes a single nonzero $q$ and then takes the material phase in the graph mechanism. The cap construction in §2 eventually closes the disk; the theorem does not prescribe an arbitrary external waist curve. [Hu, original manuscript, Proposition 3.1, Proposition 4.2 and Theorem 10.3](https://hexagonmath.org/pdf/2611.00534v1)

**A quantity to optimize when the entire input is changed.** Use the polar orthonormal horizontal frame $(e_r,e_\theta)$, write $h'=w$, and incorporate the normalization $\sqrt2$ into the leading height $\phi$. Fix the development to be the identity in the outer planar collar. At $q=0$ the graph is $(r e_r,h(r))$, and the first velocity is
$$
 V=a(r)\cos(2\theta)e_r-\tfrac12a(r)\sin(2\theta)e_\theta
                         +\phi(r)\cos(2\theta)e_z,\qquad
 a=\frac{w(r\phi'-4\phi)}3 .
$$
Indeed Theorem 10.3 gives $z_q=h_{w_q}+q\phi\cos(2\theta)+O(q^2)$ and $w_q=w+O(q^2)$. The first derivative of the first fundamental form therefore vanishes. With radial and angular tangent coefficients $a\cos(2\theta)$ and $b\sin(2\theta)$ the $rr,\theta\theta,r\theta$ equations read $a'=-w\phi'$, $a+2b=0$, and $rb'-2a-b-2w\phi=0$. This gives the displayed formula. Its compatibility condition is exactly $(w\phi')'-4 w'\phi/r=0$. The homogeneous horizontal motion is a planar infinitesimal rigid motion and is removed by the outer normalization. The smooth branch controls the uniform remainder for each fixed chosen reference.

At phase angle $\pi/2$ the first velocity of the radially compensated family changes sign. Assume the closing cap contains four affinely independent points kept fixed during each phase; this holds on any ordinary closed cap with three-dimensional affine span. It may be chosen fixed as $q\to0$ after fixing the outer-height additive convention and leaving a strict separation margin. Put $L=\max_r\sqrt{a^2+\phi^2}$. For the marked supremum modulo **all** Euclidean rigid motions,
$$
 \delta_{\rm mat}(q;0,\pi/2)=2|q|L+O(q^2).
$$
The identity rigid motion gives the upper bound. For the lower bound, a minimizing or $q^2$-near-minimizing rigid alignment is $O(q)$ from the identity by the four fixed affinely independent points. Its linear part is $I+\Omega+O(q^2)$ with $\Omega$ skew, and its translation is $O(q)$. On each circular latitude apply the contraction
$$
 (\Pi W)(\theta)=\tfrac14\sum_{j=0}^3(-1)^j R_{-j\pi/2}W(\theta+j\pi/2).
$$
It preserves $V$ and annihilates the full infinitesimal rigid displacement $\Omega(r e_r+h e_z)+c$: under the compensated circle action the rotation and translation vectors have only weights zero and one. Thus the supremum of the aligned displacement is at least $2|q|\|V\|_\infty-O(q^2)$, with $\|V\|_\infty=L$. An orientation-reversing rigid alignment cannot be near the identity and cannot alter this bound. The normalized objective available before doing the full nonlinear continuation is $2L/D_{\rm radial}$, with the same genuine closed cap included in $D_{\rm radial}$.

**Reconstruction and finite-amplitude limits.** For finite $q$, let $E=1+w_q^2$, $k=z_r$, $p=z_\theta/r$ and $D=E(1-p^2)-k^2$. The preliminary checks are $D>0$ and vanishing curvature of the remainder metric. The coframe and closed connection given in Proposition 3.1 are
$$
 \eta_1=\sqrt{D/(1-p^2)}\,dr,\qquad
 \eta_2=r\sqrt{1-p^2}\,d\theta-kp\,dr/\sqrt{1-p^2},\qquad
 \alpha=(d\theta+k\,dp/(1-p^2))/\sqrt D .
$$
Integrate $d\psi=\alpha$ modulo $2\pi$ with $\psi=\theta$ on the outer collar, then integrate $d(P_1+iP_2)=e^{i\psi}(\eta_1+i\eta_2)$. The planar filling removes the apparent annular holonomy. This gives the entire genuine graph and the phase family $F_\tau=R_{-\tau}(P,z_q)(r,\theta+\tau)$ with the complementary cap stationary. It is possible to compare altered input profiles directly with the functional above; uniformly enlarging $w$ preserves the homogeneous scalar kernel equation, but changes the flux normalization, nonlinear tame bounds, intrinsic metric, diameter and reach. At the radial state the discriminant margin in invariant slope units is $(1+\max w^2)^{-1}$. Its two principal curvatures are $w/[r\sqrt{1+w^2}]$ and $w'/(1+w^2)^{3/2}$.

The source supplies no numerical lower bound for the branch radius $q_0$ and no enclosed quadratic coefficient good enough to conclude $2|q|L>.3D$ before the first loss of rank, tube or continuation. A longer rotational cap can increase the denominator without increasing the leading displacement. On both exactly flat end collars the phase is the identity on the marked material, so attaching a large rigid cap there adds fixed material. Keeping the original closed geodesic in a graph of radial metric $Edr^2+r^2d\theta^2$ is separately impossible: at a positive-radius local maximum on a geodesic $r''=r(\theta')^2/E>0$. Changing to the entire graph input removes that incompatibility. The amplitude formula above is a quantitative screening and continuation target for such a new input. Establishing one fixed finite $q$, a suitable visible physical closing cap and the required global normal tube still requires actual bounds.
