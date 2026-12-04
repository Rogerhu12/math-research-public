# Ordered horizontal tangents close a registered height section at bounded curvature

Consider two smooth horizontal polar graphs in cylindrical world coordinates. At each fixed azimuth $\phi$, let their heights be $z_0<z_1$, their positive radii $r_0,r_1$, and their first two radial derivatives with respect to height be $p_i,q_i$. These data must use the same physical azimuth on the two ends. Write $D=z_1-z_0$, $x=(z-z_0)/D$, $v_i=p_i/\sqrt{1+p_i^2}$ and $k_i=q_i/(1+p_i^2)^{3/2}$. All constants below may vary smoothly with azimuth, with the indicated strict margins uniform on the circle.

## The exact scalar range

Fix $0<m<1$ and $B>0$. Define

$$
l(x)=\max\{-m,v_0-BDx,v_1-BD(1-x)\},\qquad
h(x)=\min\{m,v_0+BDx,v_1+BD(1-x)\},\qquad
g(v)=\frac{v}{\sqrt{1-v^2}} .
$$

Every graph with $|r_z|/\sqrt{1+r_z^2}\le m$ and absolute planar curvature at most $B$ satisfies $|v_1-v_0|\le BD$ and

$$
D\int_0^1g(l)\,dx\ \le\ r_1-r_0\ \le\ D\int_0^1g(h)\,dx .
\tag{1}
$$

Indeed the normalized horizontal tangent $v=r_z/\sqrt{1+r_z^2}$ satisfies $v_z=k$, the signed curvature of the height graph in its vertical plane. Both ends and the Lipschitz bound trap $v$ between $l$ and $h$, and $r_z=g(v)$ is increasing. The integrals in (1) are elementary. On an affine portion of nonzero slope $a$, a primitive of $g(b+ax)$ is $-\sqrt{1-(b+ax)^2}/a$.

Suppose $|v_i|<m$, $|k_i|<B$, $|v_1-v_0|<BD$, and both sides of (1) are strict. Then a smooth section with the prescribed endpoint values, slopes and curvatures exists. For a smooth full-circle family with uniform margins, it can be chosen smoothly in $\phi$. A positive-radius requirement on the interior is an additional spatial condition and can be verified by the bounds below.

To see the endpoint-jet assertion construct two Bernstein polynomials of degree $n$ for the normalized horizontal tangent. Choose $m'<m$, $B'<B$ sufficiently close to retain all strict inequalities. Both polynomials have the endpoint controls

$$
b_0=v_0,\quad b_1=v_0+Dk_0/n,\quad b_{n-1}=v_1-Dk_1/n,\quad b_n=v_1 .
$$

For each interior index $2\le j\le n-2$, use the lower and upper Lipschitz envelopes from controls $1$ and $n-1$, with slope budget $B'D/n$ per index and caps $\pm m'$. Replace each maximum by a log-sum-exp with positive temperature $o(1/n)$, and each minimum by its negative counterpart. Before smoothing, each interior step has size at most $B'D/n$, including the steps adjoining controls $1$ and $n-1$. The endpoint-value, endpoint-difference and slope margins ensure these two anchor controls are in the same feasible strip for all sufficiently large $n$. Smoothing changes a control by at most the temperature times $\log 3$, so all consecutive differences are bounded by $BD/n$. The two outermost differences are exactly the chosen endpoint curvatures times $D/n$. The two smoothed nets stay in $(-m,m)$. Their interior order is strict for large $n$; before smoothing the gap is bounded below by the minimum of $2B'D/n$ and positive endpoint-cap and endpoint-difference margins. The Bernstein weights are nonnegative, so the resulting polynomials $V^-,V^+$ have $|\partial_x V^\pm|\le BD$ and $V^+>V^-$ on $(0,1)$.

The two polynomials converge uniformly to the envelopes for $m',B'$. This follows from uniform Bernstein approximation of the Lipschitz envelopes, the $O(1/n)$ displacement of the two anchoring indices, and the vanishing smoothing error. Their two displacement integrals therefore bracket the required one. The equation

$$
\int_0^1 g\big((1-\lambda)V^-+\lambda V^+\big)\,dx=(r_1-r_0)/D
\tag{2}
$$

has a unique solution $0<\lambda<1$. Its derivative with respect to $\lambda$ is $\int g'(V)(V^+-V^-)\,dx>0$. The implicit function theorem now gives the same angular regularity as the endpoint fields. Integrating $Dg(V)$ from $r_0$ recovers the actual radius, including its two prescribed height derivatives at both ends. At matching open donor strips, composing with their original material coordinates restores the original six traces whenever the joined field and the coordinates have the required two matching jets.

## The physical range and the metric

At an intermediate height the radius has the lower bound

$$
\max\left\{r_0+D\int_0^xg(l)\,dt,\quad r_1-D\int_x^1g(h)\,dt\right\}.
$$

The corresponding upper bound is the minimum of the expression from the left with $h$ and the expression from the right with $l$. Thus a positive lower bound proves positivity of the reconstructed radius on the whole strip. If this lower bound exceeds a prescribed radial ceiling anywhere, (1) alone understates the obstruction. For a surface invariant under a central inversion, a curvature witness $K_*>0$ together with $\operatorname{reach}\ge \operatorname{diam}/10$ forces every point into the centered ball of radius $5/K_*$. On a true vertical reflection mirror the planar curvature is a principal curvature, so either exclusion can be used there under an independently necessary principal-curvature budget. On other fixed azimuths the planar section may have geodesic curvature; the same scalar budget then selects spatial designs.

For numerical reconstruction at a fixed section, write $V=V^-+\lambda H$, $H=V^+-V^-$. Differentiating (2) once and twice gives the angular derivatives of $\lambda$ from the same positive denominator. The height derivatives are $r_x=Dg(V)$ and $r_{xx}=Dg'(V)V_x$. The actual azimuthal and mixed derivatives must also differentiate $r_0$, $D$, $V$ and the angular closure root. They determine the induced form, both principal curvatures and the normal used for spatial rolling-ball tests. The existence statement here prescribes the planar curves with these boundary data. The common rotational metric, a uniform closed normal tube, and the required material motion remain separate conditions.
