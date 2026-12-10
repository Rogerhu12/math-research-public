# A saddle starts by enlarging the inverted turning lobes

Use the variables of the [two signed turning charts](R940-a-folded-turning-coordinate-carries-both-signs-of-the-actual-radial-Codazzi-system-with-one-integrated-null-product.md). This test uses moving ends where the angular curvature vanishes. It is not the [fixed angular interval estimate](R940-an-angular-interval-of-the-actual-waist-controls-every-later-positive-latitude-through-the-two-sided-codazzi-flux.md).

Assume a mirrored planar waist $J=1,J'=0,b=0$ at $s=0$. Assume continuous physical second forms, weak Codazzi, $K=-d^2<0$ for $0<s<S$, $d(0)=0$, and $J^2d$ strictly increasing for some initial interval only. Track a single sign reversal $u=f(s)$ of $c$ continuing an isolated waist reversal, with $f$ continuous, $C^1$ for $s>0$. In a fixed neighborhood of the initial reversal suppose $c$ is strictly of one sign to the left and strictly of the other to the right for all sufficiently small positive times. No nonzero bound on $c_u$ is needed. Then
$$
 b(s,f(s))=+d(s)\quad\text{at a turning maximum }(+,-),\qquad
 b(s,f(s))=-d(s)\quad\text{at a turning minimum }(-,+).
$$
The signs persist for the whole connected continuation in $K<0$, by continuity and Gauss. No monotonicity of $d$ is needed after the initial interval.

## Why both incoming traces cannot agree

At a maximum suppose instead $b=-d$. Fix a small $s_*>0$. On each side integrate the other characteristic $p'=\lambda+d$ **back** from $p_f(s_*)$. Since $p_f'=\lambda_f-d$, both curves enter their own open sheet immediately: the gap $p_f-p$ has forward derivative $-2d$ at contact. This is a Peano existence argument, extending the continuous sheet drift by its boundary value outside the sheet. It requires no Lipschitz estimate at the fold. A second contact at positive earlier time is impossible by the same derivative sign. Nor can the curves run out the two lateral sides before $s=0$ for $s_*$ small: the waist values of $p$ there have strictly positive separation from the extremal value, the edges and the fold are continuous, and $\lambda,d$ are bounded. Thus each curve continues to zero. Its material inverse $u_i$ extends continuously there by the strict one-sided monotonicity of the initial turning map and continuity of the chart. For every $0<s<s_*$, $u_L<f(s)<u_R$.

On either open sheet, $u_i'=(d-b)/(Jc)$. The primitive equations and Gauss give
$$
 \frac{d}{ds}\{J^2 q(s,u_i)\}
 = Ja+J^2 b u_i'=-J^2d u_i'.
$$
Subtract the left identity from the right one, integrate by parts first away from the endpoints and then pass to the limit. At the fold both traces coincide. Initially $q$ is constant in $u$ and $J^2 d=0$. This would give
$$
 0=\int_0^{s_*}(u_R-u_L)\,d(J^2 d)>0 .
$$
The last integral is Stieltjes; this proof does not require integrability of the characteristic speeds at the endpoints. At a minimum assuming $b=+d$, take $p'=\lambda-d$ instead, and the sign of the last integral reverses. This proves both assertions.

## Signed mass and a cap test

Suppose a negative lobe $(l,r)$ is tracked continuously between such a maximum and minimum. Let $M=-\int_l^r Jc\,du=p_l-p_r>0$. Then exactly
$$
 M'=2d-J'\int_l^r a\,du.
$$
Here $J'\ge0$. With absolute principal curvature bounded by $\Lambda$ and width bounded by $W$, we obtain
$$
 M(s)\ge M(0)+2\int_0^s d(v)\,dv-\Lambda W(J(s)-1).
$$
A positive lobe has the analogous bound with $a$ replaced in the equality by $-a$. In particular if the right side is strictly positive up to and including the first proposed loss of this lobe (by collapse or by continuation into an opposite definite cap), that loss is impossible. At a mirror the fixed zero of $b$ precludes a change in sign of $c$ while $K<0$; a boundary at a mirror contributes zero instead of $d$ in the one-sided mass formula.

For the negative lobe the $2d$ payment holds even after $J^2d$ starts to decrease. This uses continuity of the two particular folds. The criterion alone makes no assertion for births of extra zero curves accumulating at the waist, an intervening zero of $K$, or the finite Gram tolerance.
