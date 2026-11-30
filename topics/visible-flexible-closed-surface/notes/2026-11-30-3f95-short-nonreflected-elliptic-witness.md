# An exact-transverse closed packet position retaining one normal-curvature sign through the elliptic witness

The R407 target has positive intrinsic Gaussian curvature at $(x,y)=(.252,.0096)$. On a new closed material position with the same original 48-phase target, $G=g_{yy}$ on the whole inlay and both other metric entries are exact on the entire central band. The signed normal curvature in the material $y$ direction at this particular point is strictly negative throughout $0\le t\le\pi$ for the upward inlay orientation. The new closed family consists of embedded graphs attached to the original shell, retains the complete fixed holding rectangle, has held displacement greater than $.05D$, and has noncongruent endpoints. The $0.1D$ quantitative normal tube and convergence of $E,F$ for this new family still need proof. Other elliptic regions may require additional changes of the physical positions.

## Turning schedule with matching two-jets

Start from the exact-transverse construction in `2026-11-30-3f95-short-unequal-exact-transverse-metric.md`. Keep its $X$ coordinate, $W=X_y$ and $L=(g_{yy}-W^2)^{1/2}$. Write $u=|y|/w$ on the first packet, $c=\cos t$, $k=1/(.476\cdot.985)$. Let $B(z)=(1-z^2)_+^3$ on $|z|\le1$, zero outside, and $J(z)=\int_{-\infty}^z B(h)\,dh$. Here $J(+\infty)=32/35$. Let
$$
u_0=96/97,\quad h=1/4000,\quad u_1=19965/20000,\quad h_1=1/800,
\qquad T(u)=-kh[J((u-u_0)/h)-J((u-u_1)/h_1)] .
$$
Replace $v_0=p c$ on that packet by $v=p c+[.2+.8c^2-c]T$. Keep the three other packet turns and the original negative-$y$ odd extension. In particular the holding plateau retains $v=c$ and $v_y=0$. The two integrals of $T'$ cancel, so the original open neighborhoods of the outer transverse seams are unchanged. Integrate $L(\cos(a\beta v),\sin(a\beta v))$ and impose exact horizontal closure as before. The implicit function and seam argument is the same.

For the numerical bounds below use `3f95_short_unequal_nonreflected_bounds.cjs`, which integrates the pulse polynomials as rationals and checks all final inequalities with integers. On the modified intervals $|v-v_0|\le H=2kh(32/35)$, $|v_0|\le p_m=k(1-u_0+h)$, and $p_m+H<1$. Their total proportion of a positive four-packet train is bounded by $b=(u_1+h_1-u_0+h)/4$. Consequently the second moment of $v$ is at least $S_2 m_2-bH(2p_m+H)$. At the original closing angle the additional error divided by $a^2$ is at most $b\theta^2 L_{\max}(p_m+H)H<9.499\,10^{-11}$. Both root intervals from the preceding proof remain valid, including the tighter $.04059797<\beta<.04060203$ on the central strip. The full equations for exact $G$ and for the central isometry remain unchanged.

## Embeddedness and the actual sign of the second form

Here are the first-derivative estimates used to retain the sign of the second form. With $h_0=1+b_H$, $M=b_1+h_0\theta^2$, $Z=\theta(b_1+h_0)$, one has $|(\gamma_a)_Y|\le4waM$, $|(\gamma_a)_Z|\le4wZ$. A uniform bound for $|b_{aa}|$ is
$$
b_2=\theta^2 S_2(m_2+b_Hq_2+2b_1q_2)/d .
$$
The corresponding component bounds for $\gamma_{aa}$ are $4wM_2$ and $4wZ_2$, where $M_2=b_2+h_0\theta^2+2b_1\theta^2$, $Z_2=\theta(b_2+h_0\theta^2+2b_1)$. These follow by differentiating the defining native arclength speed and turn twice. Differentiating $W=-a_x\gamma_a\cdot\gamma_y$ with $|a_x|<5.387, |a_{xx}|<169$ now gives $|W|<.000764a$, $|W_x|<.028061$. For the transverse derivative use $\gamma_{ay}\cdot\gamma_y=b_a q(1+bq)$ and $\gamma_{yy}=\lambda_y e+\lambda a\theta c_j p_y e_\perp$, obtaining $|W_y|<.077977$.

Product differentiation of $L^2=\operatorname{mean}_{48}(W_j^2+\lambda_j^2)-W_t^2$ gives $|L_y|<.155020$ and
$$
 |L_x|\le a[2\eta\sup|W_x|+h_0 b_1\sup|a_x|]/(1-\eta^2)=a l_x .
$$
For $\alpha=a\beta$, differentiating the closing equation gives $|\alpha_x|\le l_x/s$, where $s>.00541295$ bounds $\langle L v\sin(\alpha v)\rangle/a$ from below. Integrating $\partial_x[L(\cos(\alpha v),\sin(\alpha v))]$ from the nearer exterior edge gives $|(Y_*,Z_*)_x|<.013988$. The native $X_x>.999$ follows from the exact native tangent estimates (in particular its directed determinant lower bound $.99893439$ together with $\det_{\rm lower}=(1-d_x)(1-\theta^2/2)-d_y|a_x|Y_1$). The Jacobian of the horizontal projection of the new inlay is then $>.9981629$. Its boundary maps identically to the original rectangle. The positive local degree and fixed boundary therefore make it a graph over that whole rectangle. Its distance from the old graph, at matched material points, is less than $c_0=3.914\,10^{-6}$: integrate the sum of $|L-\lambda|$ and $L|a\beta v-a\theta v_0|$ over at most the nearest half-width $4w$, using the preceding averaged bounds over that half-width. This leaves the graph disjoint from the bottom and quarter shell. The static faces and original two-jets give the full closed embedding.

Let $e=(\cos(\alpha v),\sin(\alpha v))$, and decompose $(Y_*,Z_*)_x=B_0e+A_0e_\perp$. With $J_0=X_xL-WB_0$ the signed numerator of the second form is exactly
$$
 (P_x\mathbin{\times}P_y)\cdot P_{yy}
 =J_0 L\alpha v_y+A_0(WL_y-LW_y).
$$
At $y=.0096$ one has $u=u_0$, $p'=-k$, $T'=-k$, so $v_y=-k(.2+.8\cos^2 t)/w$ at every phase. In particular it has one sign even at both endpoints. Dividing the uniform bound $|A_0|(|W||L_y|+L|W_y|)$ by the lower bound for $J_0L\beta(.2)k/w$ gives $<.000614$. At $x=.252$ the original taper satisfies $a(x)\ge1-5.387(.252-.111)=.240433$. The first term strictly dominates with negative sign. This conclusion is about the actual physical second form, including the horizontal displacement.

The initial diameter is $<1.106523579+2c_0$. At either endpoint the registered grip-center displacement is at most $c_0$ and the grip rotation changes by at most $.00000203$ radians. Thus in registered coordinates the two closed surfaces differ from their respective native endpoint by less than $2c_0+1.107(.00000203)$. Deducting twice that amount from the native $.0554794547$ witness leaves $\delta_{\rm hold}/D>.05$. The exact holding diameter remains at least $.2219998$. The common-projection volume comparison on both endpoints costs at most $2(.86)(.082)(1+.041)c_0$. The native volume difference exceeds $3.25833559\,10^{-6}$ and remains positive.
