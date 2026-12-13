# A short circular arc sets the full curvature budget on a positive shoulder

**Proved.** This is a local design test and a construction for a common material strip at the outside of a changing circular bend. In particular it applies to an **interval** of angular labels, with no periodicity, no prescribed end curves and no symmetry hypothesis on the filling. The angular rate of the actual circle is free.

Use a rectangle with metric
$$
                    ds^2+R(s)^2 d\theta^2,\qquad \theta\in I,
$$
where $I$ is an open interval, $R>0$ smooth, and $K=-R''/R>0$ on $0<s<L$. At $s=0$ allow $K=0$ of arbitrary order, including infinite order. In this case require $\mu=R^4K$ to be nondecreasing for a short distance into the shoulder. Let a $C^3$ isometric immersion send a nonempty open subarc of the initial row to a circle of radius $A$ and put $\omega=R(0)/A$. Require $|R'(0)|<\omega$. A cylindrical strip with the same initial data and constant $R$ can precede the shoulder.

After a rigid motion and a possible reversal of angle, **every** such immersion has on the whole positive rectangle the form
$$
 X(s,\theta)=
 \left(\frac{R(s)}{\omega}\cos(\omega\theta),
       \frac{R(s)}{\omega}\sin(\omega\theta),
       \int_0^s\sqrt{1-R'(u)^2/\omega^2}\,du\right).
 \tag{1}
$$
Here $|R'|<\omega$ throughout the open rectangle. The two absolute principal curvatures are
$$
             \frac{\sqrt{\omega^2-R'^2}}{R},
             \qquad\frac{|R''|}{\sqrt{\omega^2-R'^2}} .
 \tag{2}
$$
Consequently to realize the strip with all rates $\omega\in[a,b]$, $0<a\le b$, subject to the focal radius bound $r>0$, the exact tests in the interior are
$$
          R'^2+r^2R''^2\le a^2,\qquad R^2\ge r^2(b^2-R'^2).
 \tag{3}
$$
For sufficiency at a closed end take $|R'|<a$ there as well and impose the non-strict bounds there. Formula (1) realizes all these rates continuously and gives embeddings if $b\,|I|<2\pi$, by strict monotonicity of height. Global normal injectivity including other parts of a shell is a separate condition.

## Local continuation through a degenerate initial row

For a full circle one can integrate over the angle period as in [positive propagation](./R940-one-round-orbit-propagates-across-every-simple-change-of-curvature-on-a-C2-closed-surface.md). The issue here is that an arbitrarily short subarc has two uncontrolled lateral ends. We prove local uniqueness by integrating on sloping slices whose two ends are still on the given row. We use the extra derivative of the immersion in this localization.

Take the meridian, mixed and angular entries $k,m,n$ of $dN$ in the orthonormal frame, with $n>0$ near the arc. As in [circular data](./R940-one-round-orbit-or-a-round-positive-subarc-forces-the-entire-circle-action-to-be-rigid.md), the initial values on the arc satisfy
$$
      P=Rn=\sqrt{\omega^2-R'(0)^2},\qquad m=0 .
$$
Indeed the angular unit tangent differentiates to $-R'X_s-PN$ in angle and the derivative of this vector along the circle is tangential to the circle. For the given $C^3$ immersion use the local flow
$$
 \theta_s=-m/P,\quad\theta(0,\eta)=\eta,\quad
 W=1/P,\quad V=R^2m/P,\quad H=P\theta_\eta .
$$
After composing the fields with this flow, Codazzi and Gauss give
$$
  H_s/H=B=\frac{R'}R\left(R^2KW^2+V^2/R^2\right),
       \qquad (HW)_s=-V_\eta/R^2,\qquad (HV)_s=R^2K W_\eta .
 \tag{4}
$$
These are the local identities (2) of the positive propagation proof. In particular $H>0$ is $C^1$ by integrating its first equation from the constant initial value. If one starts instead at a circular subarc of the preceding cylinder, then $K=R'=0$ on that strip. Equations (4) give $HV=0$, $\theta_s=0$ and $HW$ constant there, hence the same circular data at the shoulder. Continuation along any smaller closed subarc is valid since $P$ stays at its original positive value.

Write $W_0=(\omega^2-R'^2)^{-1/2}$ near zero, $u=W-W_0$, $v=V$, $c=(R^2H)^{-1}$ and $B_0=B(W_0,0)$. Then
$$
 u_s=-c v_\eta+f,\qquad v_s=\mu c u_\eta+g,\qquad
 f=-BW+B_0W_0,\quad g=-Bv .
$$
The initial values of $u,v$ vanish. For $K(0)=0$ we have $v=O(s\mu)$, by integrating the last equation of (4) with bounded $W_\eta$ and monotone $\mu$. In particular $v_s=O(\mu)$ and $v^2/\mu$ extends by zero. Throughout a sufficiently short strip,
$$
          |f|+|g|/\sqrt\mu\le C(|u|+|v|/\sqrt\mu).
$$
For $K(0)>0$ all denominators are regular and no monotonicity is needed.

Center $\eta$ in the arc, set $x=\eta$, $t=s+x^2$, $d=2x$, and integrate in $x$ from $-\sqrt t$ to $\sqrt t$ for small positive $t$. In these coordinates, with $s=t-x^2$,
$$
 \begin{aligned}
 D&=1+\mu c^2d^2,\quad p=D/c,\quad q=-\mu c d,\\
 p u_t&=-v_x+q u_x+F,\qquad p v_t=\mu u_x+q v_x+G,\\
 F&=f/c-d g,\qquad G=g/c+\mu d f.
 \end{aligned}
$$
Thus $p$ and $1/p$ are bounded, $p_t,q_x,(q/\mu)_x$ are bounded, and $|F|+|G|/\sqrt\mu$ has the same bound as the original forcing. All partial derivatives in the following integrals refer to the new coordinates.

Set
$$
 E=\int p(u^2+v^2/\mu)\,dx,\quad
 Q=\int(vu_x-uv_x)\,dx,\quad
 Y=\int(\mu u_x^2+v_x^2)/p\,dx.
$$
Cauchy gives $Q^2\le EY$. Moreover
$$
      E'\le 2Q+CE,\qquad Q'\ge 2Y-C\sqrt{EY}.
 \tag{5}
$$
For the first inequality differentiate under the integral. The derivative of $1/\mu$ has favorable sign if $\mu(0)=0$ and is bounded otherwise. The two drift terms are integrated by parts on $q(u^2)_x$ and $(q/\mu)(v^2)_x$. They cost at most $CE$. The traces vanish at the moving endpoints. Even with $\mu(0)=0$ the differentiated quotient is integrable since $v=O(s\mu)$, $v_t=O(\mu)$ and $\mu'$ is bounded. For the second inequality the identity
$$
 Q'=2\int(v_tu_x-u_tv_x)\,dx
   =2Y+2\int(G u_x-F v_x)/p\,dx
$$
follows by Stokes on a region between two slices. The lateral paths have $u=v=0$ and the drift cancels identically. This Stokes identity uses only $C^1$ regularity, for example by smooth approximation before taking the traces.

On any open component with $E>0$ put $J=Q/E$. Where $J\ge0$ the bounds imply
$$
  J'\ge 2(Y/E-J^2)-C\sqrt{Y/E}-CJ\ge -C_1(1+J),
$$
using $\sqrt{Y/E}\le J+\sqrt{Y/E-J^2}$. Integration backwards from an interior point bounds $J$ from above to its left, stopping at zeros when needed. Thus $E'\le C_2 E$ there. Since $E$ is continuous and tends to zero at the left end of the component, this is impossible. At $t=0$ continuity follows from the bounds for $v^2/\mu$. Hence $E=0$ on every sufficiently small slice.

In a nonempty open positive patch this gives $m=0$, $P^2=\omega^2-R'^2$. For completeness the [interior positive-region argument](./R940-one-round-orbit-or-a-round-positive-subarc-forces-the-entire-circle-action-to-be-rigid.md#a-circular-subarc-in-a-positive-region) now applies to the connected overlap of the rectangle with each sufficiently small shift of itself. Use there the potential $\Phi_s=Rk$, $\Phi_\theta=R^2m$. Its translated difference vanishes on an open patch and solves the locally uniformly elliptic divergence equation (2) of that proof. The identical two-dimensional unique continuation gives zero throughout the overlap. Thus $\Phi$ is independent of angle on the positive rectangle, $m=0$, $k$ and $n$ are radial. Integrating $(Rn)'=R'k$ and $kn=-R''/R$ gives $(Rn)^2+R'^2=\omega^2$. Positivity excludes $Rn=0$ inside. The angular unit tangent satisfies $E_{\rm ang,s}=-mN=0$. Integrating this tangent from the initial arc and using the frame equations of the row extends the same circle directions throughout. Orthogonality leaves only an axial displacement, with its derivative of constant sign. This proves (1), and differentiation gives (2) and (3).

## Costs and attainable strips for the long bend

Use the [long bend](./R940-a-long-bend-with-one-whole-stationary-side-and-only-two-unpaid-disks.md), with $R(0)=2.93+1.004$ and angle measured in the initial angular units. At the final clock the same outer arclength labels turn with rate
$$
        a=\frac{2.93+1.004}{10.6945/1.92+1.004}
              \in (.598,.599).
$$
This applies on any short open part remaining on the outer circle. For a common warped shoulder beginning at such labels, leaving the initial circular cross section unchanged on even a short interior piece of its quarter turn would give
$$
   R=2.93+1.004\cos z,\qquad
   R'^2+R''^2=\sin^2 z+\cos^2 z/(1.004)^2>.992,
$$
where $z$ is cross-sectional arclength from the turn divided by $1.004$. This contradicts (3) for $r=1$. It also excludes perturbations sufficiently small in two derivatives on such a piece while keeping the connected positive shoulder and the entrance conditions. Even without a focal requirement the fixed circular section cannot pass $|R'|=a$. Allowing the new filling to lose rotational symmetry on the positive sector does not remove these restrictions.

There is a sharp constructive alternative on a **partial** shoulder. For any $h>1$, $0<\lambda<a$ take
$$
         R(0)=3.934,\qquad R'=-\lambda\sin\beta(s),
         \quad 0\le\beta'\le1/h,\quad 0\le\beta<\pi/2.
$$
Take $\beta$ to start flat to all orders, increase strictly thereafter, and restrict to $R>1$. For instance set $\beta'=h^{-1}\exp(-\epsilon/s)$ for $s>0$, and $\beta'=0$ before the start. Then $\mu=-R^3R''$ increases initially by the positive $\epsilon/s^2$ term in its logarithmic derivative. Conditions (3) hold strictly with $b=1$ as the upper angular rate and $r=1$. These sections glue smoothly to the cylindrical patch. They attain slopes arbitrarily close to $a$ while keeping both absolute curvatures strictly below one for every pose. Indeed take $h$ close to one, $\epsilon$ small, stop near $\beta=\pi/2$ and take $\lambda$ close to $a$. The length to this stop tends to $\pi/2$ and the loss in $R$ tends to $a$, by dominated convergence. In the initial pose even this limiting meridian has turned only $\arcsin a$ from vertical. A common complete cap will need to leave this class or the given angular data. This construction gives neither terminal closure nor a reach check for a whole shell.
