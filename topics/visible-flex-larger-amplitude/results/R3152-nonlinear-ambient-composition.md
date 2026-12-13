# R3152. Strict descent after nonlinear ambient composition on the 393 motion

Use the single orbit selected in R3120 with its actual stored center $c$, vector $a$ and radius $r_0=.008245915174484253$. Let
$$
 B(y)=\sum_{\sigma} a_\sigma(a_\sigma\cdot(y-c_\sigma))
       (1-|y-c_\sigma|^2/r_0^2)_+^3 ,
 \qquad L_w(y)=y+10^{-9}wB(y).
$$
Here $\sigma$ runs over the coordinate reflections of both center and vector. Allow any finite number of operations on the R3116 full movie $P$.

* Add position fields of R3132, with radial degree at most $25,47$ on the two charts, including the stated common-meridian extension.
* Apply $L_{w(t)}$ to the current image, using either sign for the continuous real weight. The center, vector and radius stay fixed.

The order is arbitrary. Keep spatial $C^2$ continuity and the original initial position. Then **no relative eigenvalue is constant on any open material patch at any positive time**. In particular every resulting embedded movie of peak below one in ordinary units admits a strict first-order decrease within the same class, preserving any strict reach and displacement margins by a short enough step. The result also holds for the R3132 native backgrounds. The degree of the image can increase by a factor seven at each ambient operation.

For a concrete geometric range, the same theorem applies to all powers up to **832 successive applications** of the R3120 selected ambient update on $P$, with the position fed back after each operation. All have the full tube and a common bound of $54.036$ ppb. The bound is coarse. There is no assertion that such repeated steps themselves improve the metric.

## The geometry for powers

Consider ambient operations alone with $\sum_j|w_j(t)|\le13$ at each time and all weights vanishing at both endpoints. R3120 gives
$$
 b_j=2\cdot10^{-9}|w_j|,\qquad
 A_j=10b_j/r_0
$$
as bounds on the first and second differential of the displacement in the $j$-th map. The first two mirror distances exceed $r_0$, so at most two copies contribute. Put $b=\sum b_j$, $A=\sum A_j$. The composition minus the identity has differential norm at most $e^b-1$ and second differential norm at most $Ae^{2b}$. Indeed each second derivative in the product rule is multiplied by the differential bounds $1+b_j$ of later maps and their squares for earlier maps. Here $b\le 2.6\cdot10^{-8}$ and $r_0>.008$. These bounds fit inside R3120's tangent-ball budgets. The relative Gram price is at most
$$
 2.034544+10^9(1+2.035\cdot10^{-9})(e^{2b}-1)<54.036 .
$$
Thus the motion keeps reach $>.330655>D_0/10$ and the R3116 endpoint maps and displacement bounds. The selected height $64/4096$ of the time hat permits the stated 832 factors.

## Leading radial terms under composition

Fix a positive time. In an arbitrary open patch shrink to an open rectangle where all additions have the indicated formulas and each reflected ball at each stage can be treated as active or inactive throughout. This is possible by successive restriction for finitely many inequalities, using the inactive formula on an open subset of equality. Discard inactive operations and zero weights. For a nonempty set $S$ of active copies put
$$
 A_S=\sum_{\sigma\in S}a_\sigma a_\sigma^T .
$$
At most two copies occur. When two occur, they have equal first and second signs and opposite third signs. For the actual vector
$$
 a=(-.19316513791884005,.4109229433591357,.8909711241751105)
$$
all entries are nonzero, $a_3^2>a_1^2+a_2^2$ and $|a_1|\ne|a_2|$. These strict inequalities hold for the stored binary64 values.

We first use the ordinary polynomial radius $\rho$. Denote the current position on the rectangle by $Y$ and its leading coefficient by $E(q)$, so $Y=\rho^d E+O(\rho^{d-1})$. Initially $d\ge43,86$ according to the chart by R3132. Its leading vector $E_0$ consists of trigonometric polynomials of mutually disjoint types, odd-frequency cosines, odd-frequency sines and even-frequency cosines, respectively. At least one is nonzero. Hence $b\cdot E_0$ cannot vanish on an angular interval for any constant vector $b$ with all entries nonzero.

For any finite sequence of these active sets, the product
$$
 A_{S_1}\cdots A_{S_m}a_\sigma
$$
has all entries nonzero. To see this, a reflected vector has horizontal part $h=(\pm a_1,\pm a_2)$ and vertical entry of magnitude strictly exceeding $|h|$. Keep vectors whose horizontal part is a nonzero multiple of some such $h$ and whose vertical magnitude exceeds the horizontal norm. A singleton acts by projection and nonzero scaling along a reflected vector, because two vectors in these cones cannot be orthogonal. A pair acts by
$$
 (u,z)\longmapsto 2(h(h\cdot u),a_3^2 z).
$$
The horizontal dot product cannot vanish since the two absolute horizontal entries are unequal, and vertical domination persists.

On a polynomial branch the leading term after an ambient step is
$$
 \rho^{7d}\,(-10^{-9}w/r_0^6)|E|^6 A_S E .
$$
Consequently $E$ equals a nonzero scalar function times $A_{S_m}\cdots A_{S_1}E_0$ after shrinking the angular interval if necessary. Indeed every dot product needed with the next $a_\sigma$ is nonzero on a subinterval by the preceding product property. One can restrict to that subinterval for all finitely many tests. Thus the degree really becomes $7d$ and none of the allowed low-degree additions changes the leading vector.

## The area column

Write $I=25,47$ on the two charts and $N=Y_\rho\times Y_q$. We maintain
$$
 \deg N>d+I-1 . \tag{1}
$$
R3132 gives this initially even with the first low-degree addition. Further additions of degree at most $I$ change the cross product in degrees at most $d+I-1$. Let the leading vector of $N$ be $n$, nonzero on a subinterval. Then $n\cdot E=0$ since $N\cdot Y_\rho=0$.

For an ambient operation write $J$ for the differential of its active polynomial branch at $Y$. In the following estimates let $\rho$ tend formally to positive infinity on that branch, regardless of where its support ends. Then
$$
 J=I_3+\lambda\rho^{6d}A_S M+O(\rho^{6d-1}),
 \qquad M=I_3+6EE^T/|E|^2,\qquad
 \lambda=-10^{-9}w|E|^6/r_0^6\ne0 .
$$
The new area vector is $\operatorname{cof}(J)N$.

For a singleton put $v=a_\sigma$. Exactly $J=I_3+v g^T$. The cofactor is $(1+g\cdot v)I_3-g v^T$. Its leading action on $n$, apart from $\lambda$, is
$$
 (v^TMv)n-(v\cdot n)Mv .
$$
This cannot vanish since $n\perp E$ and $(Mv)\cdot E=7v\cdot E\ne0$. The area degree increases by $6d$.

For two copies take their span as the first plane. The last row of $J$ in this splitting is exactly $(0,0,1)$, since the displacement lies in that plane. The leading two-by-two block of $J-I_3$ is invertible, as the product of the positive definite restriction of $A_S$ and the positive definite compression of $M$, times $\lambda$. Thus $|\det J|$ grows as a positive constant times $\rho^{12d}$ and $\|J\|=O(\rho^{6d})$. The inequality
$$
 \|\operatorname{cof}(J)N\|\ge |\det J|\,\|N\|/\|J\|
$$
again increases the area degree by at least $6d$. This proves (1) at the new degree. But a constant relative eigenvalue would give area degree at most $d+I-1$ by the R3132 determinant identity.

For the nonaffine common meridian of R3132 use instead the ring in $s,\rho$ and the formal $\rho$ degree of $Y_s\times Y_q$. Now the invariant is degree strictly greater than $d+I$. The top coefficient of $Y$ is still independent of $s$, and its $s$ derivative along the curve has top coefficient $-2d(s-X)E/\ell^2$. Thus its leading normal is still perpendicular to $E$. At fixed interior $s$ on a smaller rectangle the same two cofactor arguments apply. The identity would hold formally by transcendence and again contradict the area degree.

Finally apply R2942 and the R3132 approximation by piecewise quintic corrections vanishing initially. The same obstruction excludes zero peak. This gives a further strict descent after any finite number of the operations, with no uniform lower bound on the cumulative improvement.
