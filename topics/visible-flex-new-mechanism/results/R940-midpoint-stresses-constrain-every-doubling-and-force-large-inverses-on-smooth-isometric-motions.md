# The midpoint stress of a physical chord and what it costs on a dense time grid

**Proved.** The linear solve used in [time doubling](./R940-one-linear-correction-per-clock-doubling-and-a-frozen-limiting-metric.md) has a distinguished scalar equation at every inserted position. This equation is exact for endpoints on a common metric and has a calculable error for unequal endpoint metrics. When times are sampled from any nonrigid smooth exact motion, inverses for general time data must grow faster than every fixed power of the mesh frequency, even with a freely moving comparison metric. This does not obstruct the specific right sides produced by doubling.

## Two identities for actual positions

Use an oriented closed material surface and a continuous choice of unit normal. Write $G_X=dX^t dX$, $b_X=dN_X\cdot dX$, with positive sign on an outward oriented sphere, and define the contravariant tensor density $S_X$ and the integrated sum of principal curvatures $M(X)$ by
$$
 S_X=((\operatorname{tr}_{G_X}b_X)G_X^{-1}-G_X^{-1}b_XG_X^{-1})dA_X,
 \qquad M(X)=\langle S_X,G_X\rangle.
$$
The brackets mean contraction integrated over the whole material surface. In coordinates $S_X=\operatorname{adj}(b_X)/\sqrt{\det G_X}$ times the coordinate density. Use $L_X W=DG_X[W]$ and $T_X U=DS_X[U]$. Then
$$
      2 DM(X)[W]=\langle S_X,L_X W\rangle,\qquad
      \langle T_X U,L_X W\rangle=\langle T_X W,L_X U\rangle .    \tag{1}
$$
For tangential variations the first equality follows from invariance and the divergence equation for $S_X$ by Codazzi. For normal displacement $wN$, $\delta G=2wb$, $\delta b=-\nabla^2 w+w bG^{-1}b$ by differentiating $-N\cdot X_{ij}$. Also $\delta dA=w\operatorname{tr}_G b\,dA$. Thus $\delta M=\int(-\Delta_Gw+2K w)\,dA$, which gives the first identity on a closed surface. Differentiate and antisymmetrize in two constant ambient variations to obtain the second. These arguments work first for smooth immersions and variations and pass to $C^2$ by approximation, as the expressions in (1) depend continuously on two spatial jets. In particular $T_X U$ is an exact stress for the individual position whenever $L_X U=0$.

Here is a direct evaluation using actual jets. In any coordinates put $n=X_1\times X_2$ with the chosen sign, $a=|n|$, and $m=U_1\times X_2+X_1\times U_2$ with that same sign. Then
$$
 S_X=-\operatorname{adj}((n\cdot X_{ij})_{ij})/a^2,\qquad
 T_XU=-\operatorname{adj}((m\cdot X_{ij}+n\cdot U_{ij})_{ij})/a^2
             -2(n\cdot m)S_X/a^2 .
$$
The adjugate is linear here because the matrices have size two.

## The new row of a bisection

Write $X_\pm=Y\pm U$ and assume $Y$ is immersed. Let $R_\pm=G_{X_\pm}-g$, $E=(R_++R_-)/2$ and $D=(R_+-R_-)/2$. Then $G_Y-g=E-G_U$ and $L_Y U=D$. For a trial correction $W$ at the inserted position and a common correction $H$ to $g$, put $r=G_Y-g+L_Y W-H$. Exactly,
$$
 \langle T_Y U,G_U-E+H\rangle
             =\langle T_Y W,D\rangle-\langle T_Y U,r\rangle .   \tag{2}
$$
This is (1) with the known chord identities. Use the integrated nuclear norm $\|\cdot\|_*$ of tensor densities dual to the pointwise operator supremum norm in any one fixed background metric. Thus if the old two errors are equal then the left side costs at most $\|T_YU\|_* \|r\|_\infty$. For different old errors add $\|T_Y W\|_* \|D\|_\infty$. In particular when the two endpoints are exact for $g$, a necessary condition for an exact linear correction is
$$
       \langle T_Y U,H\rangle=-\langle T_Y U,G_U\rangle .         \tag{3}
$$
The same $H$ is required for every chord. For any real weights $c_j$ the absolute weighted sum of the right sides in (3) is at most $\|\sum c_j T_{Y_j}U_j\|_* \|H\|_\infty$. These rows can be enforced before spending a solve on the remaining equations. For the actual nonlinear update to $Y+W$, replace $r$ in (2) by the final metric error minus $G_W$.

There is also a scalar interpretation of the forcing. For exact endpoints on a common metric, if the entire chord stays immersed, (1) gives
$$
 M(Y+U)-M(Y-U)=\int_{-1}^1 s\langle S_{Y+sU},G_U\rangle\,ds
       =\tfrac23\langle T_Y U,G_U\rangle+O(\|U\|_{C^2}^5).
$$
The estimate follows by Taylor expansion through order two with a cubic remainder on a uniformly bounded set of two-jets bounded away from loss of immersion. In particular for endpoints on a smooth exact isometric motion with consistent normals the cubic pairing is of fifth order. Using a frozen common metric in (3) with general exact endpoint pairs need not have this cancellation.

## Why a general inverse cannot have the desired time bound

Let $X(t)$ be a smooth isometric motion of a connected closed oriented surface, nonconstant modulo ambient isometries. Then $T(t)=\partial_t S_{X(t)}$ is nonzero on an open time interval in the sense that it is a nonzero density there. Otherwise $b_{X(t)}$ would be fixed by the coordinate adjugate formula and constancy of $G$. Integrating the same equations for the tangent and normal frames from a fixed base point after rigid alignment gives congruence. By (1), $T(t)$ annihilates $L_{X(t)}$ for every $t$.

Choose one fixed smooth tensor $B$ with $\langle T(t),B\rangle\ge c>0$ on a smaller time interval. On a uniform time mesh of step $\tau$ take $k+1$ consecutive nodes in it, for any fixed integer $k\ge1$. Let $a_j=(-1)^j {k\choose j}$ and prescribe the data $f_j=(-1)^j B$ on these nodes and zero elsewhere. In the simultaneous linear equations $L_{X(t_j)}W_j-H=f_j$ every solution satisfies
$$
    2^k c\le|\langle\sum_j a_j T(t_j),H\rangle|
            \le \tau^k \sup_t\|\partial_t^k T(t)\|_*\,\|H\|_\infty .
$$
The last bound follows by $k$ successive applications of the fundamental theorem of calculus. A zero derivative bound makes the data insoluble. Otherwise any general right inverse must pay at least a constant times $\tau^{-k}$ for the common tensor on uniformly bounded data, even measuring the input by a maximum of arbitrarily high fixed spatial norms. This holds for each $k$ separately. The same argument works for the chord midpoints of an exact smooth motion by using
$$
        T_{(X(t+\tau)+X(t))/2}
                  \big[(X(t+\tau)-X(t))/\tau\big].
$$
These are individual exact stresses, converge to $T(t)$, and their derivatives of any fixed order are uniformly bounded since the quotient is the average velocity. The midpoint rows do not require knowledge of the actual velocity. The argument explains why the [finite tuple result](./R940-the-simultaneous-free-metric-derivative-is-onto-for-a-generic-finite-tuple-of-immersions.md) cannot be extended to a polynomial unrestricted cost on such a refining path. It leaves open the structured right sides of (2).

## A scalar target for approximate paths

Define
$$
   C_g(X)= M(X)-\tfrac12\langle S_X,G_X-g\rangle
         =\tfrac12\langle S_X,G_X+g\rangle.
$$
For any piecewise $C^1$ path in $C^2$ with fixed comparison metric and uniform relative operator error $\epsilon$, (1) yields
$$
 2\big|C_g(X_b)-C_g(X_a)\big|
         \le \epsilon\int_a^b\|\partial_t S_{X(t)}\|_{*,g}\,dt .  \tag{4}
$$
Indeed the derivative is $-\langle\partial_t S,G_X-g\rangle/2$. This prices changes in $C_g$ against the variation of a computable tensor density with no time derivative on the error. One may also use the chord formula on exact nodes of a $C^1$-spatially Lipschitz motion continuous in $C^2$. The intervening chords stay immersed for short time intervals, and the integral formula gives $O(|t-s|^2)$ change of $M$ between exact nodes by boundedness of $S$ and the first derivative of the position increment in space. Summing proves constancy of $M$ on such a motion, including the regularity produced by the doubling criterion. We have used extra time regularity here. The merely continuous time requirement alone has not been strengthened.