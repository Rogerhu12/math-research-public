# R1073. Exact phase cells for a periodic donor and an additive Cartesian time spline

The phase-dependent field of Run132 has a rigidity property on a single open time cell. If the exact length of one fixed material tangent stays constant throughout the cell, the Cartesian correction to that tangent is constant in time on the cell. If both coordinate lengths agree exactly with the fixed initial metric everywhere, every cell has the same time-independent correction. The actual zero initial word and clamping on a rim then force this correction to vanish. A finite set of time samples gives a separate, conditional lower bound on a cell without differentiating the measured metric.

## The actual position and its time dependence

Let \(X(r,q)\) be the fixed Cartesian donor reconstructed by one Run132 family, \((r,q)\) its original material coordinates, \(Q_\alpha\) the rotation around the vertical axis and \(S\) the fixed grip rotation. The physical interval is \(0\leq\alpha\leq\pi\). The code returns the rotation pair \(S(Q_\alpha S Q_\alpha^t)^t,Q_\alpha\). Their product is \(S Q_\alpha S^t\). In column-vector notation the donor position and the additive field are therefore
\[
 B(r,q,\alpha)=S Q_\alpha S^t X(r,q-\alpha),\qquad
 F=B+U,\quad U(r,q,\alpha)=\sum_j A_j(r,q)c_j(\alpha).
\]
Vector coefficients or three scalar Cartesian copies give the same formula. Each \(A_j\) is independent of time. In the actual field these functions are products of the two-rim radial envelope \(64[x(1-x)]^3\), a radial Chebyshev polynomial and a real Fourier mode, with \(x=(r-a)/(b-a)\). In particular \(U\) and both spatial jets through total order two vanish at either rim. Each \(c_j\) is a natural cubic spline on the original time partition and \(c_j(0)=0\). Cancellations among coordinates of a particular stored word need not be resolved.

For a fixed material point \(x_*\) in the annulus and a fixed material tangent \(v\), put \(b(\alpha)=D_v B(x_*,\alpha)\). This is a bounded, real analytic, \(2\pi\)-periodic vector on the entire real time axis. This assertion concerns the donor at fixed \(r\). The piecewise radial clocks and splines are fixed values and radial derivatives there. The angular factors are finite sums and products of sines and cosines, including the terms of the form \(\cos(k(q+w\sin(2q)/2))\) and their derivatives. The frame is a product of rotation matrices. No analytic continuation in the radial coordinate or indistinguishability of two computed donor files is required. At a radial join, either common first derivative yields the same assertion. The code explicitly returns the zero-time donor itself, consistent with \(S Q_0 S^t=I\).

The algebra below is for the exact-real functions defined by the stated coefficients and formulas. The runtime evaluates real knot data and spline coefficients in floating point. Exact analytic equalities on a cell, and rigorous lower bounds from inexact sampled jets, each require their own evidence.

## One tangent and one open cell

Let \(I\) be the interior of one nondegenerate interpolation cell. On \(I\), \(p(\alpha)=D_vU(x_*,\alpha)\) is one vector polynomial of degree at most three. Suppose \(|b+p|^2=G\) on any nonempty open subinterval of \(I\), where \(G\) is the fixed zero-time squared length. Extend this particular polynomial by its algebraic formula on the whole real axis. The real analytic identity theorem gives
\[
 |b(\alpha)+p(\alpha)|^2=G\quad(\alpha\in\mathbb R).
\]
This extends an identity used in the proof. It does not extrapolate the computational spline past its support. Thus \(p\) is bounded by \(\sqrt G+\sup_\mathbb R|b|\) on the real line, so every component of \(p\) is constant. Conversely, an exact constant correction \(d\) in this one tangent requires \(|b+d|^2=G\) on the whole periodic orbit. Constancy on one cell alone does not identify \(d\) with zero.

Suppose the two coordinate diagonal entries equal those of the common initial metric at every material point and all physical times. Apply the one-tangent result twice on every cell. Continuity at the finite time knots identifies the constants in each spatial derivative across all cells. Both \(D_r U(\cdot,0)\) and \(D_q U(\cdot,0)\) vanish identically. Hence \(D_rU=D_qU=0\) on the full physical interval. The annulus is connected and the true rim value is zero, so \(U=0\) throughout. This argument also applies on a connected collection of cells touching the initial time when both diagonal constraints hold on that collection.

Consequently exact *three*-entry preservation by this particular position field is possible precisely when its donor already has the three-entry property. In the original coordinates the donor metric is \(g^X_{ij}(r,q-\alpha)\) since the ambient matrix is orthogonal and the angular shift has identity spatial derivative. All three donor entries must be independent of \(q\) at fixed \(r\) for the full interval. To check the assertion on one orbit it suffices that the equalities hold for every \(q\) over an open interval of shifts; differentiating in the shift gives angular constancy. The two-diagonal argument alone leaves the donor mixed entry to be checked. No property of a different Run125 fitted word is attributed to a freshly reconstructed Run132 donor.

## A quantitative test at finitely many times in one cell

Take \(v\ne0\) with \(G=g_0(v,v)>0\) at a fixed material point and let \(J\) be a closed nondegenerate subinterval of one time cell. Construct the following real functions on \(J\):
\[
 {\cal V}=\operatorname{span}\left\{\alpha^j:0\le j\le6;\quad
               \alpha^k b_m(\alpha):0\le k\le3,\ 1\le m\le3\right\}.
\]
It has dimension \(d\le19\), possibly smaller. For any real vector cubic \(p\), all terms in \(|b+p|^2-G-|b|^2\) belong to \({\cal V}\). For any distinct real nodes \(t_k\in J\) and nonzero signed weights \(w_k\) annihilating every member of \({\cal V}\),
\[
 \sup_{t\in J}\left|\frac{|b(t)+p(t)|^2-G}{G}\right|
 \ \ge\
 \frac{\left|\sum_k w_k\,|b(t_k)|^2\right|}{G\sum_k|w_k|}.
\]
This includes the full normalized Gram operator since its operator norm dominates its Rayleigh quotient in the material direction \(v\). The inequality uses a larger linear space than the actual nonlinear set of quartic-to-sextic products and requires no positivity hypothesis on \(w_k\).

There is a positive witness of this form exactly when the entire periodic curve traced by \(b\) is not contained in any sphere. Indeed a sphere gives \(|b|^2=c+h\cdot b\), an element of \({\cal V}\). Conversely suppose on \(J\) that \(|b(t)|^2=P(t)+\sum_m Q_m(t)b_m(t)\) for polynomials of degrees at most six and three. The identity extends to all real \(t\). Fix \(t\), then substitute \(t+2\pi n\) for all integers \(n\). The polynomial \(P(s)+\sum_m Q_m(s)b_m(t)\) takes the fixed value \(|b(t)|^2\) at infinitely many arguments \(s=t+2\pi n\). Evaluating the resulting constant polynomial at \(s=0\) gives \(|b(t)|^2=P(0)+\sum_mQ_m(0)b_m(t)\) for every \(t\). Completing the square gives the sphere, allowing a point as a sphere of radius zero. The center and radius furnished by this relaxed criterion need not satisfy the desired length and the clamped coupling of all material points.

If no sphere contains the orbit, a basis of \({\cal V}\), together with \(|b|^2\), is linearly independent on the interior of \(J\). Its evaluation vectors span \(\mathbb R^{d+1}\); otherwise one nonzero linear combination would vanish at every point of that interval. Choose \(d+1\le20\) independent rows. A left null vector of the first \(d\) columns has nonzero contraction with the last. This supplies the finite witness. The actual node choices, values, null residuals and rounding bounds would be needed before reporting any numerical tolerance for a specific donor. A violation of the metric by the uncorrected donor alone does not prove its derivative orbit is noncospherical.

## Fixed-space limit and scope

There is also a qualitative statement on any *fixed* finite pair of spatial and temporal spaces in this construction. Consider their vector space of actual clamped displacement functions, identifying words representing the same displacement. The supremum of the two spatial first derivatives on the compact material-time domain is a norm on this space, since the common rim value fixes every spatial constant. If a sequence of words had full uniform metric error tending to zero, its spatial first derivatives would be uniformly bounded: the two metric upper bounds control the lengths of the two spatial derivatives of \(B+U\), and the two derivatives of \(B\) are bounded. Finite dimensional compactness then gives a convergent subsequence of represented functions. The limit is an exact field in this space. A non-axisymmetric donor metric therefore implies a strictly positive infimum in that fixed space. This argument gives no value for the infimum and makes no lower-bound claim uniform in the number of time knots.

Run132 actually fits positive phase knots, retains the zero-time word, and interpolates for the independent native, doubled and complete replays. The four stage partitions have 5, 9, 17 and 33 knots; the independent refits have 17, 33 and 65. This calculation can return an arbitrarily different *measured* error from the qualitative fixed-space statement. None of the preceding arguments excludes the requested \(10^{-6}\) tolerance or passes a fixed-cell bound to arbitrarily fine partitions. They establish no conclusion about the principal curvatures, the normal tube, embedding, reflected image separation or convergence of the numerical solver.

The generating source is Run132 main commit 328f4ba7a1365c743259695742b4ffd407b3d2be. The additive phase field is r1057_phase_cartesian_annulus.py (Git 44dfabdfe90139f6f78feb873c53a0bb5a2a5274). Its physical donor and registered rotations are r1028_registered_two_height_annulus.py (f2288169ab3713341c456e592f0cdae10d392438) and r1028_elliptic_grip_and_registered_caps.py (75721af05f52018e4219f04d4d85d1f2b58b8997). Its original parameters are the immutable Git blob 260721bf8e20c904d3dc0f4e856497f777882949. No new fit, sampled witness or numerical lower bound accompanies this proof.
