# R3518. Check normal heights on the fixed initial metric alone

On B take a piece of any of R3398's $W_4$, R3494 or R3498 of price below one ppb. In R3474 with R3510, the following alternative on the heights suffices for a linear price $m$ between $.0098$ and $.5$, with final price below $m+.000172$ ppb. Use $C^2$ heights and only the **initial metric** $g_B$ for
$$
 |h|\le1,\qquad |\nabla h|\le200,\qquad \|\nabla^2h\|\le40000 .
$$
The other field hypotheses of R3474 remain. In particular a linear pass at $.0098$ still suffices for the full target. This avoids estimating the connection of a moving surface across all the subdivided cells. No derivative bound on its Gram difference is assumed.

**Transport.** Write $A,Y$ for the initial and current embeddings, $R=.33$, $\rho=.0004$, $\eta=2\cdot10^{-7}$. Both have reach above $R$. At a label $x$ put $b=|\nabla h(x)|$, taking the gradient in world coordinates on $A$. Move intrinsic length $\rho$ on $A$ along the gradient direction by a unit speed geodesic. Denote the chords of this label pair on $A,Y$ by $u,v$. On $Y$ take $q_x=bP_xv/\rho$ for tangent projection $P_x$. Use zero when $b=0$. Then $|q_x|<201$.

For another label $y$ let $a,w$ be the corresponding chords from $x$, $s=|w|$, and $L$ the intrinsic initial distance. The two squared intrinsic distances differ by at most $10^{-9} L^2$. At initial distance $t\le .020$ the squared chord differences are bounded in absolute value by
$$
 D(t)=10^{-9}t^2+.77t^4 .
$$
Indeed shortest paths have curvature at most $1/R$. Integrate the dot product of their tangents to see that squared chords fall short of squared length by at most the fourth power of length divided by $12R^2$. Use the larger shortfall, since both have the same sign.

Suppose $s<.0186$. As in R3510 project the chord and then use the sine bound to obtain $L\le1.0002s<.0187$ and the same upper estimate on moving distance. Integration on $A$ with world gradient derivative bounded by $\sqrt{40000^2+(200/R)^2}<40005$ costs at most $40005 L^2/2$ in approximating the height increment by $\nabla h(x)\cdot a$. To replace the linear term by $q_x\cdot w$ charge
$$
 b\left(\frac{\rho^2L}{6R^2}
 +\frac{\rho(L^2+(1+10^{-9})s^2)}{4R^2}
 +\frac{D(L)+D(\rho)+D(L+\rho)}{2\rho}\right).
$$
The first term follows by projecting the acceleration on $A$ back to its starting tangent plane. At distance $l$ this has size at most $l/R^2$. The second pays for both normal chord products by reach. The last follows by polarization. For $M=\max(L,\rho)$ the numerator there is at most $6\cdot10^{-9}M^2+18(.77)M^4$. For $M=\rho$ the last charge including $b$ is below $9\cdot10^{-8}$, otherwise below $1213L^2$. The first charge is below $.00005L\le L^2+10^{-9}$. Together these estimates give
$$
 |h_y-h_x-q_x\cdot w|\le 21500s^2+\eta .
$$

**One common extension.** For any ambient $z$ choose a nearest point $Y(y)$, with distance $d$. If $r=|z-Y(x)|\ge .018$, then $2+201r\le23000r^2$. Otherwise $r^2\ge d^2+(1-d/R)s^2$ gives $s<.0186$. The normal at $Y(y)$ makes a tangent projection of length at most $1.0002s/R$ at $Y(x)$. Thus
$$
 |h_y-h_x-q_x\cdot(z-Y(x))|\le23000r^2+\eta
$$
by $21500s^2+610sd\le23000[d^2+(1-d/R)s^2]$ (complete the square in $d$).

The same $h_y$ works for every $x$. Hence R3474's upper and lower obstacles with curvature $46000$, shifted outwards by $\eta$, are ordered. Their sandwich gives an ambient height $H$ within $\eta$ of $h$ on $Y$ with gradient of Lipschitz constant $46000$. It also satisfies $|\nabla H(Y(x))-q_x|\le\sqrt{8\cdot46000\eta}$ by comparing the two first-order bounds in the maximizing direction and optimizing the distance. Thus the gradient stays below $202$ there. The extra height error contributes below $6.2\eta$ to the linear test. After smoothing, R3474 and R3510 apply with their unchanged $291$ gradient allowance and the stated increased budget. The choice of chord needs no regular dependence on time or label, because only the resulting ambient fields enter the finite time selection.
