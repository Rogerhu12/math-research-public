# R462. A positive middle band between two independently chosen polar caps

A closed rotational metric may use different polar disks, independently scaled, with independent boundary heights and an arbitrary relative material phase. The middle band then has two genuine boundary shape fields. The sign and integral constraints in this result apply to this construction, including central circles with no reflection symmetry.

## Boundary orientations and the complete seam

Use $g=w^2(d\tau^2+d\theta^2)$, $w_\tau=uw$, $u_\tau=-k$, and the oriented orthonormal frame $(U,V,N)=(F_\tau/w,F_\theta/w,U\times V)$. The scaled second form in this frame is
$$
 w\,\mathrm{II}=\begin{pmatrix}S&P\\P&Q\end{pmatrix},\qquad SQ-P^2=k .
$$
Suppose two polar collars are given in their own outward conformal coordinates, with the same material angular period $\pi/2$. This means periodic shape coefficients; a material shift by $\pi/2$ may rotate the embedded collar in space. Scale the upper collar by a positive factor $\sigma$, reverse its meridian, and set $\theta_+=\epsilon\theta+\delta$ with $\epsilon=\pm1$. Choose an orthogonal map $A$ with $\det A=-\epsilon$. The terminal frame of this collar, in the orientation of a band running from the lower pole toward the upper pole, is
$$
 U=-A U_+,\qquad V=\epsilon A V_+,\qquad N=A N_+ .
$$
Its required terminal data are
$$
 w=\sigma w_+,\quad u=-u_+,\quad k=k_+,\qquad
 Q=Q_+,\quad P=-\epsilon P_+,\quad S=S_+ ,                 \tag{1}
$$
with every angular field evaluated at $\theta_+$. These identities follow by differentiating the scaled immersion and the angular frame equations. In particular $w\,\mathrm{II}$, $u$, $k$ are invariant under homothety.

For any chosen smooth radial metric interpolating the two collars, the exact middle equations are
$$
 Q_\tau=P_\theta+uS,\qquad P_\tau=S_\theta-uP,\qquad QS-P^2=k.   \tag{2}
$$
Prescribe at the lower boundary the actual outward $Q_-,P_-$ and at the upper boundary the two entire functions in (1). At a positive-$Q$ port $S$ follows from Gauss. At a zero of $Q$ the complete $S$ datum must be retained. A regular solution of (2) with these genuine data has the actual spatial period. Indeed the Gauss and Codazzi equations are the compatibility conditions for the Euclidean frame and position equations on the universal cover. Initialize this linear system by the true lower collar. Translating $\theta$ by $2\pi$ now yields the same solution by uniqueness, since it agrees on the initial collar. At the far boundary choose the single orthogonal motion with the determinant above and a translation to match point and oriented frame at one material angle. The angular frame and position ordinary differential equations then identify the whole terminal circle with the given cap. Matching the full second forms and metric jets gives the $C^2$ seam. Thus the actual upper cap takes the position dictated by this development. Ordered normal balls, size, whole-image displacement, marker placement and embedding of the developed compact surface remain geometric requirements. This argument supplies the exact gluing implication when the full solution is given.

## Weighted change of phase

Use $q=\langle Q\rangle$, $\psi=\partial_\theta^{-1}P$, $\chi=\partial_\theta^{-1}(Q-q)$ and $J=\langle P\chi\rangle+(u/2)\langle\psi^2\rangle$ from [R461](R461-a-full-circle-phase-condition-for-positive-return-to-either-reflecting-waist.md). Averages refer to the material angle; $\langle P\rangle=0$ and the primitives have mean zero. In (1) the primitives become $-\psi_+(\theta_+)$ and $\epsilon\chi_+(\theta_+)$ respectively. Therefore the terminal $J$ is $-J_+$ for either orientation and every $\delta$. This statement does not require the two caps to coincide.

Assume now that $k\ge0$ and $Q>0$ throughout the intervening band. Set
$$
 m=\min_\theta Q/q,\quad A_0=q\langle P^2/Q\rangle,\quad
 B=q\langle 1/Q\rangle-1,\quad D_0=A_0+kB .
$$
With $c=\pi^2/48$ in general, or $c=\pi^2/64$ when $Q$ is even and $P$ odd about a common material axis on the slice, put $d(m)=m/16+(1-m)c$. Then
$$
 \langle\psi^2\rangle\le d(m)A_0 .                          \tag{3}
$$
To see this, take $h=\psi$ and $f=\partial_\theta^{-1}h$. Fourier frequencies are $4j$ and the mean vanishes. Parseval gives $\langle f^2\rangle\le\langle h^2\rangle/16$. Cauchy–Schwarz in the full Fourier series gives $\|f\|_\infty^2\le(\sum_{j\ne0}(4j)^{-2})\langle h^2\rangle=(\pi^2/48)\langle h^2\rangle$. In the reflection case $h$ is even and $f$ is odd. On $[0,\ell]$, $\ell=\pi/4$, $f$ vanishes at both endpoints. Writing $f(x)$ as the integral of $h$ from either endpoint, and using that $\int_0^\ell h=0$, gives
$$
 |f(x)|^2\le\frac{x(\ell-x)}{\ell}\int_0^\ell h^2
 \le\frac{\ell^2}{4}\langle h^2\rangle .
$$
This yields the smaller constant. Now $\langle Qf^2\rangle\le qm\langle f^2\rangle+q(1-m)\|f\|_\infty^2$. Integration by parts gives $\langle\psi^2\rangle=-\langle Pf\rangle$; weighted Cauchy–Schwarz and cancellation prove (3), including its zero case.

Suppose $|\kappa_i|\le L$, $|u|\le U$ and $wLq\le M$ throughout the band. At an angular minimum of $Q$, Gauss and the shape bound give $k\le Q S\le wLqm\le Mm$. Consequently, with
$$
 \eta=\tfrac12\max_{0\le v\le1}(U^2+Mv)d(v)<1 ,
$$
the two independent outward data must obey
$$
 -w_-J_- -\sigma w_+J_+
 \ \ge\ (1-\eta)\int_{\tau_-}^{\tau_+} w(A_0+kB)\,d\tau .  \tag{4}
$$
This follows by applying (3) in the exact derivative (1) of R461. In particular the outward phases contribute with the same sign on the left, even when $u$ passes through zero inside the band. For $U\le.81$ and $M\le17$, maximizing the displayed quadratic gives $\eta<.662$ in general and $\eta<.577$ with slice reflection. These rational upper bounds also follow by inserting $\pi<355/113$ in the quadratic. Each is conditional on the indicated geometric bounds along the entire band. A nonpositive bound on $k$ at an opening requires a smooth transition before starting this positive-band test. On intervening negative pieces the signed identity of R461 tracks $wJ$ without division by $Q$.

For orientation, the floating outward values of the .86 lower disk after the long negative interval of conformal length $.32$ give $w_-=2.08241783$ and $J_-\simeq-.04195162$. A shallow cap from the same donor truncated at $w_+=1.22$ gives $J_+\simeq+.02717$. Scaling the second by $\sigma\simeq1.7306$ gives approximately $.0300$ on the left of (4). Replacing the first port by the one following conformal flat time $.09$ and negative time $.46$ gives $w_-=2.45775874$ and $J_-\simeq-.003109$; with the same upper scale the left side is negative. These are floating comparisons of distinct ports, including their still-unpaid transitions to positive curvature. No exact closed bridge or completion of the metric and reach estimates follows from them.

