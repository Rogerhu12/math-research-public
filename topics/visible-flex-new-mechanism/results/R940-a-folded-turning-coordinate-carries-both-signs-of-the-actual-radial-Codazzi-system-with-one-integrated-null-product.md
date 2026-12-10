# Signed shoulder: an inverse turning chart with a single integrated product

This is a route to **constructing** the missing whole radial metric on a waist with a true inflection. No positivity or ellipticity of the angular second form is imposed. The [current full shoulder](../notes/2026-12-10-smooth-two-sided-penalties-on-the-complete-long-shoulder-improve-the-area-but-miss-a-second-waist-focus.md) has a negative weak arc and a positive tip. A one-sheet normal angle, or dividing by the circumferential curvature on the whole circle, is not available there.

Use $ds^2+J(s)^2du^2$, $J>0$, and the symmetric physical form $(a,b;b,c)$ in the frame $\partial_s,J^{-1}\partial_u$. Write $j=J'/J$, $K=-J''/J$. In particular,
$$
 ac-b^2=K,\qquad (Jc)_s=b_u+J'a,\qquad (J^2b)_s=Ja_u.
$$
On a rectangle choose primitives
$$
 q_u=b,\qquad q_s=a/J-2jq,\qquad
 \lambda_u=J'a,\qquad p_u=Jc,\qquad p_s=b+\lambda .
$$
The compatibility checks are exactly the two displayed Codazzi equations. The free functions are one initial constant for $J^2q$, and a time-dependent translation of $p$ with the corresponding adjustment to $\lambda$. Interpret $s$ as meridian distance, not movie time. For continuous forms satisfying weak Codazzi one can integrate the closed continuous one-forms on rectangles to get the same $C^1$ primitives $p,q$ with $\lambda$ continuous.

The [conservative form on a positive sheet](R940-a-circular-arc-on-a-flat-waist-forces-the-actual-negative-curvature-development-even-for-a-C2-embedding.md) already gives the shared characteristic speeds. Here the position label and a second primitive remove flux derivatives; the signed branches, matching at singular folds and their subsequent use are essential.

## Exact propagation on each sheet

Use $U(s,p)=u$ on any open sheet $c\ne0$, pulling $q,\lambda$ back to that sheet. With $D=\partial_s+\lambda\partial_p$, the entire system becomes
$$
 DU=-q_p,\qquad Dq=K U_p-2jq,\qquad
 \lambda_p=JJ'(q_p^2+K U_p^2). \tag{1}
$$
In fact $DU=-b U_p$, and $Dq=a/J-2jq-b^2U_p$ with $1/U_p=Jc$. Conversely one obtains the signed *physical* coefficients, without a projection, from
$$
 c=1/(JU_p),\qquad b=q_p/U_p,\qquad
 a=J(q_p^2+K U_p^2)/U_p . \tag{2}
$$
Differentiating back gives precisely the primitive equations; commuting their weak derivatives gives both Codazzi equations. Thus (1) is an exact alternative to a physical position correction, not a linearized isometry test.

For $K=-d(s)^2<0$, $w_\pm=q\pm dU$ obey
$$
 (D\pm d\,\partial_p) w_\pm=-2jq\pm d'U,\qquad
 \lambda_p=JJ'(w_+)_p(w_-)_p.                  \tag{3}
$$
The principal speeds differ by $2d$ **independently** of the magnitude or sign of $c$. The nonlocal transport needs only a product of opposite characteristic derivatives. For $K>0$ (1) has the corresponding elliptic principal part. One must solve the new boundary problem there.

## Folds, waist and tests

On a regular moving zero $u=f(s)$ of $c$, with the zero curve $C^1$ and $K<0$, one has $b=\sigma d$, $\sigma=\pm1$ locally fixed. The common endpoint $p_f$ therefore satisfies $p_f'=\lambda+\sigma d$. A real fold is a characteristic, not a fixed boundary. At it $(w_{-\sigma})_p=(b-\sigma d)U_p=a/[J(b+\sigma d)]$ stays bounded if $a$ does. The other derivative may diverge. Even the product in (3) is locally integrable up to the end of a monotone sheet:
$$
 \int|\lambda_p|\,|dp|= |J'|\int |a|\,|du|.
$$
This also fixes the integration constant on the next sheet by continuity. Never identify nonadjacent sheets just because their $p$ values agree. For a finite decomposition into sheets separated by $C^1$ curves, (2) extending continuously with matching traces on the original material rectangle suffices for weak Codazzi across the curves: the two boundary fluxes cancel. The Gauss identity passes by continuity. A further global construction must return the frame and position with the actual material period; a period of $p$ need not be that material period.

At a planar unit-speed mirror waist choose $J(0)=1,J'(0)=0$ and a constant vertical conormal, so $b=0$, $p$ is the signed turning primitive of $c$ up to translation, and $q$ may be initialized at zero. A signed change of $c$ forces $K(0)=0$ and $a(0,u)=0$ on the closure of $c\ne0$. In particular deleting the cylindrical strip and allowing a free radial second derivative does **not** liberate those jets when the sign changes. There must be an initial interval with $K\le0$: two opposite signs of $c$ persist and some $c=0$ remains on each latitude. By contrast, with $c>0$ one may use nonzero $K(0)$ but $a=K(0)/c$. For two axial intercepts $A>B$ and outward-normal derivative convention $c>0$ on a convex waist, the squared quarter discrepancy has second derivative $-2(A-B)K(0)(1/c_A-1/c_B)$ in $s$, since the two vertical velocities agree. A saddle start and $c_A>c_B$ decrease that axial discrepancy locally. These are statements about an exact radial metric, not exclusions from near equality of Gram matrices.
