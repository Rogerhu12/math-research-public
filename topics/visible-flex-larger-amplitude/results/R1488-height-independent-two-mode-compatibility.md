# R1488 — Exact height independence of the regular two-mode cancellation

Status: proved on the same exact meridian root as [R1484](R1484-a-thick-analytic-sphere-with-three-regular-bending-modes.md) and [R1485](R1485-a-global-second-order-bending-on-the-thick-sphere.md). Changing height changes the actual metric. No new finite movie or thickness bound is inferred.

## Statement and normalization

Keep the exact analytic r(x) from R1484, x in [-1,1], and put X_H=(r(x)cos q,r(x)sin q,Hx) for any H>0. Keep each polar normalization h_k(0)=1. Then the regular scalar fields B_k solve B_k''+(k²−1)(r''/r)B_k=0 independently of H. In particular the simultaneous k=2,4,6 equatorial closures and the nonresonances at k=8,12 are unchanged.

Write Y_k=(-kB_k cos(kq),B_k sin(kq),Z_k cos(kq)) in the moving cylindrical frame. Its vertical amplitude is

    Z_k=[rB_k'+(k²−1)r'B_k]/(kH),   Z_k'=k r'B_k'/H.

If a(H)+c b(H)=0 is the frequency-four second-order compatibility for Y_2+cY_6 in R1485, then for H0=77/20,

    a(H)=(H0/H)² a(H0),   b(H)=(H0/H)² b(H0).

Therefore the unique exact cancellation c=−a(H)/b(H) is independent of positive H. The same rigorous interval [-.2029303531356642,-.023849665598660787] from R1485 encloses it for every such H; it is nonzero. A global analytic second-order correction exists for each H>0. This asserts existence separately for each changed physical metric, without a uniform bound as H approaches zero.

## Complete cancellation of the horizontal contribution

Set u=B_4/r, p_j=B_j', and V_j=Z_j'. The compatibility functional from R1485 is

    I(A,B,C)=integral_0^1 [4u A+4u(r''/r) B−u' C] dx.

The quadratic frequency-four coefficients of the second-order strain are

    A_22=−(3p_2²+V_2²)/4,
    B_22=(9B_2²+4Z_2²)/4,
    C_22=3p_2B_2+V_2Z_2,
    A_26=−(13p_2p_6+V_2V_6)/2,
    B_26=−(105B_2B_6+12Z_2Z_6)/2,
    C_26=35p_2B_6+3V_2Z_6−9p_6B_2−V_6Z_2.

Here a=I(A_22,B_22,C_22) and b=I(A_26,B_26,C_26); the square of the sixth mode has no frequency-four component. These are the same actual three Gram equations, not a change of normalization or a radial average.

Remove every term containing Z or V temporarily. For the 22 coefficient the remaining integrand is

    −3u(B_2')²+9u(r''/r)B_2²−3u'B_2'B_2
    =−3[u B_2 B_2']',

because B_2''=−3(r''/r)B_2. For the 26 coefficient it is

    −26u B_2'B_6'−210u(r''/r)B_2B_6
    −u'(35B_2'B_6−9B_6'B_2)
    =−[u(35B_2'B_6−9B_6'B_2)]'.

The second identity follows by differentiating the last bracket: its middle derivative contains 26B_2'B_6', while

    35B_2''B_6−9B_6''B_2=210(r''/r)B_2B_6

using the two homogeneous equations. Thus no horizontal integral remains except these explicit boundary terms.

Both boundaries vanish. At x=0, B_2'(0)=B_6'(0)=0 by the certified simultaneous closure. At x=1, write w=1−x². True polar regularity gives r=sqrt(w) times an analytic nonzero factor, B_j=w^((j+1)/2) times an analytic factor and hence u=O(w²). The first primitive is O(w^4), and each term of the second is O(w^6). Both tend to zero. This verifies the endpoint contributions directly in the singular height coordinate, consistently with the analytic Cartesian fields.

Every remaining term contains exactly two factors chosen from Z_j,Z_j'. Each is exactly H^{-1} times an H-independent function. The functional I itself is independent of H. This proves both stated H^{-2} scaling identities and, since R1485 certifies b(H0)≠0, the exact height independence and uniqueness of c.

## Global consequence and scope

For every H>0, X_H is an analytic embedded sphere: its height is strictly monotone in x away from the two usual poles, r>0 on the interior, and its polar graph Hessian is nonsingular. R1485's local analytic pole construction therefore applies. The forced frequencies remain 0,4,8,12. Frequency four is cancelled by the same c, the regular returns at8 and12 are unchanged because their scalar ODEs contain no H, and the zero mode is integrated exactly as there. Equatorial parity gives the other regular pole. Thus for each fixed H there is an analytic V_H with I(X_H+eY_H+e²V_H)=I(X_H)+2e³ sym(dY_H^T dV_H)+e^4 dV_H^T dV_H.

This proof uses only the exact closed meridian and the polar normalization. It does not remove a finite center's shooting residual, identify its numerically fitted coefficients with the exact root, or transfer the H0 normal-tube/diameter certificate to another H. Each new height requires its own complete finite Gram, diameter, global tube and material/image checks. The argument establishes no common metric across different heights and no nonzero qualifying amplitude. No new numerical run is needed for this algebraic conclusion; the independent earlier finite-height observations are evidence to be recorded separately.
