# R1100. A nonlinear square-root spatial start on the actual mirrored R1099 cap, with four full families of exact Gram integrals and all four boundary two-jets

This uses the R1099 initial metric and *the original R1099 moving boundary traces themselves*. Near the initial phase we give an actual nonseparated two-dimensional cap, retaining every boundary position, tangent and second derivative. On every complete radial fiber its radial and mixed Gram errors have zero integral, and on every complete angular fiber its angular and mixed errors have zero integral. The two mixed requirements share a nonlinear scalar that cannot be corrected by a first-order compact perturbation. Its actual first nonzero source, and the two-dimensional correction with the required sign, are both computed below. A smooth-in-\(\lambda\) perturbation of size \(O(\lambda-1)\) in spatial \(C^1\) cannot solve even the integrated equation at this input. The resulting \(C^2\)-continuous square-root branch solves these four families of integrals, not the pointwise metric. Its leading interior strain may be of order \(\sqrt{\lambda-1}\). We also identify explicitly why a true complete cap solution would have to vary its axial height in the angular variable.

## The same whole physical slot and its quadratic flux

Work on one of the actual \(s\)-end caps, on the nonrigid slot \(Q=[-L,L]\times[0,M]\), using its true radial arclength \(u\) from the upper disk to the lower one and the actual angular material coordinate \(x\) of R1099. Write \(D=3.52,\ W=2L=3.20\). Use a frame rotating and translating rigidly with the saturated tile orientation at the phase in question; this frame change never changes a measured Gram. In it the cap comparison is
\[
 G_\lambda(x,u)=C_\lambda(x)+S(u)E+z(u)n ,
 \quad G_{\lambda,x}=C_\lambda'(x),\quad G_{\lambda,u}=S'E+z'n .
\]
Here \(E,n,H\) are constant mutually perpendicular unit directions; \(E\) is the physical cylinder axis, \(n\) the positive saturated plane normal, and \(H\) its transverse horizontal tangent. \(C_\lambda\) is in the \(H,n\) plane. We suppress an irrelevant constant position. \(S'^2+z'^2=1,\ z(M)-z(0)=-D,\ S(M-u)=S(u),\ z(M-u)=-D-z(u)\). In particular \(S'\) is odd about \(M/2\), \(S''\) even, \(z'\) vanishes at both complete ends, and \(z''\) also vanishes there by the true two-jet join to the flat cover. All coefficients used through their stated differentiations are at least \(C^3\) where needed, from the sixth-power seed, its regular exterior parallel, and smooth interior profiles.

Let \(Y\) be the spatial change from this comparison on \(Q\), with zero positions on the four edges. There is an exact, unnormalized identity
\[
 \iint_Q ((G_\lambda+Y)_u\cdot(G_\lambda+Y)_x-g_{*,ux})\,dxdu
             = I(\lambda)+\iint_Q Y_x\cdot Y_u\,dxdu,                  \tag{1}
\]
\[
 I=-D\int_{-L}^L d_\lambda(x)\,dx,\qquad
 d_\lambda(x)=n\cdot C_\lambda'(x)-n\cdot C_1'(x).
\]
Indeed \(G_{\lambda,xu}=0\) and the two linear changes are divergences with zero boundary integrals. The reference and target normal components here are taken in their respective saturated frames. Use R1099 notation \(p,\ k=.28,\ d=\sqrt{1+2k^2},\ f_k,h_k,\ \mu=\bar p=-.0175\), where bars are uniform \(x\) averages. Since \(n\cdot\overline{C_\lambda'}=(\lambda h_k/d)(f_k\mu-k\overline{f_\lambda'})\), its derivative at 1 equals
\[
              [\mu-k-k^3+k\overline{p^2}]/d <0 .                       \tag{2}
\]
In particular \(I(1)=0,\ I'(1)>0\). If the complete mixed row were correct even in this sole mean at positive phase, (1) would force
\(\|Y\|_{C^1}^2\ge I(\lambda)/(MW)\), with a \(C^1\) norm dominating both first derivatives. This is a rate statement and permits strongly \(C^2\)-continuous time changes.

## Tangential and axial test directions of the *actual* surface

The goal of the construction below comprises four functions, not four quadrature numbers:
\[
 \int_0^M\Delta g_{uu}\,du=\int_0^M\Delta g_{ux}\,du=0\quad
     \text{at every }x,\qquad
 \int_{-L}^L\Delta g_{xx}\,dx=\int_{-L}^L\Delta g_{ux}\,dx=0\quad
     \text{at every }u.                                                \tag{3}
\]
These are parameter integrals of the actual Cartesian Gram entries on the fixed material chart. The two mixed equations must give the same complete integral (1).

Choose smooth compactly supported radial functions \(\varphi,h\) in the interior of the *real* cap meridian such that
\[
 K_r=\int S''\varphi\ne0,\quad \int S'\varphi=0,\qquad
       \int S''h=0,\quad K_c=\int S'h\ne0 .
\]
Use an even bump near the strictly curved outwardmost point for \(\varphi\), where \(S''\ne0\); use an odd function supported near a pair of symmetric interior points where \(S'\ne0\) for \(h\). All integrals have their whole coordinate ranges unless otherwise indicated.

Similarly choose smooth compact angular functions \(\psi,\chi\) such that, writing \(a_\lambda=C'_\lambda\cdot H>0\),
\[
 K_a=\int a_\lambda'\psi\ne0,\quad \int a_\lambda\psi=0,\qquad
       \int a_\lambda'\chi=0,\quad K_d=\int a_\lambda\chi\ne0 .
\]
For \(\chi\) use a positive bump inside the true central flat angular interval. To make \(\psi\), choose a bump where \(a'_1\ne0\) and subtract the multiple of \(\chi\) killing its integral against \(a_\lambda\). Such an interval exists: in the initial moving frame the real horizontal component of the unrotated velocity \((1,p/e)\) after rotation by \(-\phi_1(k)\) is \(\cos\phi_1(k)+(p/e)\sin\phi_1(k)\). Its derivative is nonzero on a real changing shoulder. These choices have smooth dependence on the phase and uniform nonzero denominators on a small common interval.

We require one real interior spatial field \(Z_\lambda(x,u)\) with four zero *linear* marginal changes and negative quadratic integral
\[
 \iint Z_{\lambda,x}\cdot Z_{\lambda,u}<0.                              \tag{4}
\]
Here is a construction for the actual cap. Write \(A=C_\lambda''(x)\) and \(B=S''(u)E+z''(u)n\). On a compact small rectangle about an interior changing angular point and the outwardmost radial point, \(A\times B\ne0\) at phase one, hence also at nearby phases. Indeed \(A\) is nonzero in the cross-section plane, and \(B\) at the outwardmost radial point has nonzero \(E\) component. With a nonzero fixed smooth cutoff \(\chi_0\) supported there take the trial
\[
             Z^0_N=\chi_0(A\times B)\cos[N(x-u)] .
\]
This field pointwise annihilates the two diagonal linear normal forces \(A,B\). Correct it by subtracting
\[
 h(u)E\,{\int_0^M G_{\lambda,u}\cdot Z^0_N\,du\over K_c}
 \;+\;
 \chi(x)H\,{\int_{-L}^L G_{\lambda,x}\cdot Z^0_N\,dx\over K_d}.
\]
The first correction annihilates the radial force integral by \(\int S''h=0\), and pointwise is perpendicular to \(A\). The second annihilates the angular force integral by \(\int a_\lambda'\chi=0\), and is perpendicular to \(B\). Since \(G_{\lambda,u}\cdot H=G_{\lambda,x}\cdot E=0\), one correction does not change the marginal canceled by the other. The resulting \(Z_\lambda\) thus satisfies
\[
 \int B\cdot Z_\lambda\,du=0,\quad \int A\cdot Z_\lambda\,dx=0,\quad
 \int G_{\lambda,u}\cdot Z_\lambda\,du=0,\quad
 \int G_{\lambda,x}\cdot Z_\lambda\,dx=0 .
\]
The two projected scalar coefficients and each of their fixed finite derivative orders are \(O_j(N^{-j})\) for arbitrary \(j\), by repeated integration by parts in the integrated variable on the smooth support (use additional integrations after differentiating the free variable). Before projection the true quadratic integral has leading term
\(-N^2\iint\chi_0^2|A\times B|^2/2+O(N)\), by differentiating and one oscillatory integration. Thus one finite \(N\) can be fixed once at the initial field to obtain (4), still strictly negative at all sufficiently close phases. All angular and radial frequencies in what follows are thereafter fixed; the result takes no frequency to infinity along its physical time path.

## Four genuine one-variable controls and one common compatibility

Put
\[
 Y=tZ_\lambda+[b(x)\varphi(u)+c(x)h(u)]E+
                     [a(u)\psi(x)+j(u)\chi(x)]H .                     \tag{5}
\]
The unknown functions \(b,c,a,j\) will have zero jets through order two at both ends of their own intervals. In particular *all* true Cartesian two-jets of (5) vanish on all four edges, regardless of the values at intermediate coordinates.

Define \(P=\int |Y_u|^2du,\ T=\int |Y_x|^2dx,\ U=\int Y_x\cdot Y_u\,du,\ V=\int Y_x\cdot Y_u\,dx\), retaining their free variables in each case. Let
\[
 r(x)=-D d_\lambda(x),\quad q(u)=z'(u)\int d_\lambda(x)\,dx,\quad
        J= I(\lambda)+\iint Y_x\cdot Y_u .
\]
Then \(\int r=\int q=I\). Choose fixed smooth probability densities \(\pi_x,\pi_u\) compactly supported inside the respective intervals. Use the following equations for the actual coefficients:
\[
 \begin{split}
 b(x)&=P(x)/(2K_r),& a(u)&=T(u)/(2K_a),\\
 c(x)&=-K_c^{-1}\int_{-L}^x (r+U-\pi_x J),&
 j(u)&=-K_d^{-1}\int_0^u(q+V-\pi_u J).                              \tag{6}
 \end{split}
\]
Both primitives return exactly to zero at the other end. Integration by parts in the true coordinates, with (5)'s zero boundary positions, shows that the two diagonal marginals are \(-2K_r b+P\) and \(-2K_a a+T\). For the mixed term, integrating the two linear terms in \(u\) gives just
\(\partial_x\int G_{\lambda,u}\cdot Y\,du=K_c c'\).
Integrating in \(x\) similarly gives \(K_d j'\). The other divergence vanishes at the fixed boundaries in each case. Thus the two complete mixed marginals are \(\pi_x J,\pi_u J\) after (6); this includes their full variable dependence and not only their total means.

For completeness these are solved nonlinear equations on full intervals. In the Banach space of four \(C^2\) functions with endpoint two-jets zero the right side maps the same space into itself. For instance at an angular end both \(Y_u,Y_{xu}\) vanish, so \(P\) and its first two angular derivatives vanish there (the twice-differentiated formula is understood by the explicit separated forms in (5)). The radial-end statement for \(T\) is identical. For the primitives use the flat angular stop of \(d_\lambda\), the true \(z'=z''=0\) at the radial ends, the compact supports of the densities, and the two-jet zeros of the integrated quadratic cross terms there. Near \(t=0,\lambda=1\) the map is smooth. There is no hidden derivative loss: differentiating \(P\) twice in \(x\) differentiates \(b,c\) at most twice and uses at most one, *integrated*, derivative of \(a,j\); \(T\) has the opposite roles. Differentiating either primitive twice requires only one free derivative of \(U\) or \(V\), hence at most two free derivatives of any of the four controls. The fixed smooth \(Z_\lambda\) supplies any additional mixed derivatives appearing in these formulas. All terms varying with the controls on the right of (6) are quadratic in \(Y\). Thus the derivative with respect to the controls is zero at the origin. The Banach implicit function theorem for identity minus this map (or a direct contraction on a small ball) gives a unique small solution, smooth in the finite parameters \((t,\lambda)\), of size \(O(t^2+|\lambda-1|)\) in \(C^2\). Every cost here is on these same finite physical intervals.

Now \(J(t,\lambda)=I(\lambda)+t^2 Q_0+O(|t|^3+|t||\lambda-1|+|\lambda-1|^2)\), where \(Q_0=\iint Z_{1,x}\cdot Z_{1,u}<0\). Substitute \(\lambda=1+\sigma^2,\ t=\sigma v\). The quotient \(J(\sigma v,1+\sigma^2)/\sigma^2\) extends smoothly to \(\sigma=0\) by Taylor's integral formula and \(J(0,1)=J_t(0,1)=0\). Its value there is \(I'(1)+v^2Q_0\). At \(v=\sqrt{-I'(1)/Q_0}\) its derivative is nonzero. One last ordinary implicit equation gives a real smooth \(v(\sigma)\) for small \(\sigma\ge0\). Thus \(J=0\) and all four equations (3) hold on the same spatial field with the actual \(\lambda\) from R1099. This uses a nonlinear branch of actual maps, neither a formal series nor an assumption that the normalized first derivative in \(\lambda\) has a finite limit.

Reflect the complete correction to the other physical cap, rotate back from the saturated frame, and keep the original two disks, whole torso and the established exterior saturated regions. The two-jet matching just proved makes the result a strong-\(C^2\) path on the single initial sphere. On its sufficiently small common phase interval the R1099 strict normal-tube margin above \(.03D_0\) persists by uniform compact \(C^2\) stability. No quantitative continuation of (6) to the full stroke 1.62 has been shown. For example the endpoint data still describe the same finite mast excursion if the complete path is eventually constructed, but one must not claim its macroscopic held threshold on this small interval.

## Why a two-dimensional axial displacement is relevant to the pointwise problem

There is also a direct restriction on an exact solution for which the physical axial coordinate \(E\cdot F\) is a function \(h(z)\) of just the native height on this whole variable slot. On its interior \(z\) is a regular strictly monotone coordinate. Write \(S=S(z)\) and \(Q(x)=n\cdot C_1'(x)/b(x)\). The induced metric *after horizontal projection onto \(E^\perp\)* would be
\[
 b(x)^2dx^2+2b(x)Q(x)dx\,dz+
             k(z)dz^2,\qquad k(z)=1+S_z^2-h_z^2 .                     \tag{7}
\]
Here \(Q\) is nonconstant with \(Q'\ne0\) on open actual slope transitions. If the true planar projection is nonsingular throughout this open slot, \(k>Q^2\). In coordinates \(d\ell=b\,dx,\ dt=\sqrt{k}\,dz\), the projected plane metric is a Chebyshev net with cosine \(Q/\sqrt{k}\). Locally write its two unit planar tangents as \((\cos\alpha,\sin\alpha),(\cos\beta,\sin\beta)\). Since they are independent, equality of the mixed derivatives implies \(\alpha_t=\beta_\ell=0\); hence the mixed derivative of their angle difference vanishes, also distributionally. Direct differentiation of \(\arccos[Q(\ell)/\sqrt{k(t)}]\) gives a nonzero smooth factor times \(Q_\ell (k^{-1/2})_t\). Consequently \(k\) is constant throughout this slot. The argument only needs \(C^2\) for the actual map on the open slot: the mixed derivative just computed differentiates each of the two one-variable factors only once.

At the caps' outwardmost \(z=-D/2\), \(S_z=0\), so the identity for real \(h_z^2\) gives \(k\le1\). On the other hand \(h(0)=h(-D)=2.10\) at the two actual complete rims. Rolle gives an interior zero of \(h_z\), and therefore \(k\ge1\). Thus \(k=1\). The plane projection metric is exactly the original projected metric in the saturated frame. It is positive definite, and the original projection \((x,z)\mapsto C_1(x)+zn\) is regular. Two planar local isometries of the same simply connected connected patch differ by a single rigid plane motion (their Euclidean frame derivatives agree in developed coordinates). Their marked upper rim curves would then agree up to one planar rigid motion, by continuity. The R1099 terminal, and already each nearby positive phase, has a different angle between the tangent on its \(p=-k\) interval and on its \(p=k\) interval: this angle is \(2\phi_\lambda(k)\), strictly increasing. The plane curves are not marked-congruent even allowing a planar reflection. This rules out the stated globally regular one-variable-height class. It does not exclude singular planar projections or general two-dimensional height fields.

In particular neither the simple original height nor vanishing of all four Gram marginals can be promoted to pointwise isometry. Formula (5) genuinely changes the axial height across angular labels and realizes the required signed flux on actual fields while maintaining the two real rims. A solution of the remaining pointwise Darboux and registration equations on both types of the true cap, with a controlled finite-phase continuation, is still open.
