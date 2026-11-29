# R911. A positive-curvature boundary budget on a planar arc of a C² isometric wing

**已证明。** Section 1 is a self-contained boundary theorem. Section 2 applies it to an explicitly specified conditional profile; it does not independently certify an unpublished source parameter range.

## 1. A necessary second-order condition using only a continuous second fundamental form

Take a material strip up to its right boundary $s=b$, with metric $ds^2+D(s)^2d\phi^2$, $D>0$ of class $C^2$. Suppose an open angular interval on that boundary has the following prescribed spatial two-jet. Its position and first and second derivatives agree with an immersion into one fixed plane, with common unit normal $k$. This is true when an actual open flat continuation lies on the other side of the seam. Let $F$ be a $C^2$ isometric immersion on the closed strip with that trace. Its signed height above the plane, $u=k\cdot(F-F_*)$, has all derivatives through order two zero along the indicated arc. On a compact subinterval these identities give uniformly $u(b-x,\phi)=o(x^2)$, $u_s(b-x,\phi)=o(x)$ and $u_{ss}(b-x,\phi)=o(1)$ as $x\downarrow0$. This uses Taylor's formula with the modulus of continuity of the actual second derivatives.

Assume $K=-D''/D>0$ on a whole sufficiently short inner collar. Then necessarily $K(b-x)=o(x)$. To see this, on a connected rectangle over a smaller open subinterval choose the normal agreeing with $k$ at the boundary. The Christoffel formula gives $\nabla^2_gu=(k\cdot N)\,\mathrm{II}$, hence
$
 u_{ss}(u_{\phi\phi}+DD_su_s)-
 (u_{s\phi}-(D_s/D)u_\phi)^2=KD^2(k\cdot N)^2 .
$
The Gauss equation used here holds for $C^2$ immersions with $C^2$ first form. One direct verification is to smooth $F$ in local coordinates on a compact interior subrectangle. The smooth Gauss equation in connection-curvature form passes to distributions since the induced metrics converge in $C^1$, their connection coefficients converge uniformly, and their second forms converge uniformly. All limiting terms agree with the classical curvature of the prescribed $C^2$ metric and the continuous determinant of the limiting second form. Thus the equality holds pointwise.

Shrinking the collar if needed gives $D^2(k\cdot N)^2\ge c>0$. The height Hessian is definite with constant sign throughout the rectangle. Put $M(x)=\sup_{\phi}|u_{ss}(b-x,\phi)|=o(1)$ on its compact angular closure. For a nonnegative smooth test function $w$ supported in this arc with integral one,
$
 cK(b-x)\le M(x)\left|\int w(u_{\phi\phi}+DD_su_s)\,d\phi\right|
 = M(x)\left|\int (w''u+DD_sw u_s)\,d\phi\right|=o(x).
$
Definiteness permits moving the absolute value outside the first integral. Both angular differentiations fall on a fixed test function, so no third derivative of the immersion or second-form trace is assumed. If $D$ has a one-sided third derivative, $D''(b)=0$ and $D'''(b)>0$, the required condition fails since $K(b-x)/x\to D'''(b)/D(b)>0$.

## 2. The exact preselected R904 target at its actual folded shelf

Consider the profile called R904 in the earlier working manuscript, specified here independently. Choose any $q_i$ with $.38<q_i<.622$. The wing has width $L=27/20$, radii $r_-=1.11q_i,\ r_+=.229$, endpoint radial slopes $-q_i,-1$, and zero second radial derivatives. Let $\log D$ be the unique quintic Hermite polynomial with these endpoint two-jets. The present proof uses this stated range as a hypothesis, rather than asserting a separate verification of the unpublished original full-turn integral. Write $y=\log D$, $p_-=-1/1.11,\ p_+=-1/.229,\ a_\pm=-p_\pm^2$. Differentiating the original quintic Hermite polynomial at its right endpoint gives
$
y'''(b)={60\log(r_+/r_-)\over L^3}
 -{24p_-+36p_+\over L^2}+{-3a_-+9a_+\over L},
 \qquad {D'''(b)\over D(b)}=y'''(b)-2p_+^3 .
$
These are derivatives in physical material arclength, increasing toward the fold. In particular $r_+/r_->.33$, so $\log(r_+/r_-)>-1.12$, using the first six positive terms of the exponential series at $1.12$. The four terms in the sum for $D'''/D$ have respective lower bounds $-28,97,-128,165$ by direct rational substitution, giving $D'''(b)/D(b)>106$. A sufficiently short collar therefore has $K(b-x)>100x$.

For $\phi$ near $\pi$, $x_{\rm h}=.229\cos\phi<0<d=.21$. Prescribe a fold which vanishes on that entire arc (the shelf data of the working construction). Its fixed source there is $(\rho\cos\phi,\rho\sin\phi,z_h)$, with $\rho_s=-1$. Thus its full spatial height two-jet is zero in precisely the material used above. The conclusion holds for every choice of the remaining amplitudes whose prescribed trace on this arc is exactly the one just stated. The prescribed second wing has no exact $C^2$ isometric immersion matching the indicated open shelf arc. Consequently no exact complete solution uses this specified target and these boundary data. An application to another construction requires its own parameters and hard trace to satisfy the hypotheses just stated; no assertion about its other pieces is needed.

The argument provides no explicit positive lower bound for the uniform relative Gram error of approximate wings. A sequence can lose control of second derivatives as that error decreases. The already prepared 119-binding calculation records a possible finite diagnostic, with no numerical conclusion from this proof. A different frozen material and a genuinely realized spatial wing require their own endpoint curvature, true metric and global verification.
