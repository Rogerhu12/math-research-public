# Two actual parallel cuts with strictly hemispherical normal data

Keep the spatially closed physical band and a sufficiently small piece of each genuine positive collar. Change the radial metric only farther toward each pole. There are **constant material radii** on the two continued wings with the following simultaneous bounds, in polar orientation going outwards from the respective pole. The unit $p$ is the positive axial pole on that side, $u=w_r$, $U=X_r$, $V=X_\theta/w$, $N=U\times V$, $Q=w\,II(V,V)$.

|side|$u$|$p\cdot N$|$p\cdot U$|$Q$|
|---|---:|---:|---:|---:|
|south|$.46$|$>.299$|$>.36$|$>.454$|
|north|$.59$|$>.021$|$>.11$|$>.485$|

The new outer cuts bound complete round-metric material disks. The projected spatial tangent of each actual cut has positive angular velocity and winds once. All conditions concern the true incident piece, independently of the unknown isometric filling of the remaining disks. In particular the angular speed of $\Pi V$ is not a lower bound for $p\cdot\Omega$.

## Control of the full angle through the slope change

Use the [rapid continuation](R634-crossing-the-meridian-maximum-outside-the-actual-northern-turn.md) in polar conventions and the frames of the [northern round cut](R634-a-round-normal-cut-and-a-whole-receiver-beyond-the-northern-turn.md). At each original turn denote the slope and angular entries by $u_0,Q_0$ and use
$$
 j=\sqrt{u_0^2+Q_0^2},\quad E=(-u_0U_0+Q_0 N_0)/j,\quad B=V_0\times E,\qquad e=p\cdot E,\quad b=p\cdot B .
$$
Increasing the slope inward to $m$ by the positive layer has the uniform zero-width limits
$$
 Q=\sqrt{j^2-m^2},\quad
 z=p\cdot N=e\sqrt{1-m^2/j^2}+bm/j,\qquad
 A=p\cdot U=b\sqrt{1-m^2/j^2}-em/j.
 \tag{1}
$$
The true short layer is used only where the limiting $Q$ is uniformly positive. The estimates below apply with strict slack, first at the limiting original cut and then at sufficiently close genuine positive cuts and sufficiently short layers.

On the southern turn the [joint cell test](../notes/r508_physical_material_integral/r634_southern_round_normal.py) gives $e<.230,\ b>.7608$ and the slope of first height $.30$ below $.447418$ and above the starting slope. Use $j\ge\sqrt{.64516^2+.04466^2}$. For $.04466\le m\le.46$ we have
$$
 A\ge .7608\sqrt{1-(.46/.64516)^2}-.230(.46/.64516)>.369 .
$$
Consequently $z$ is strictly increasing there by $z_m=A/Q$, and at $.46$ it is above $.30$. Also $Q\ge\sqrt{.64516^2+.04466^2-.46^2}>.4545$.

For the cited cell test use run [48665907939](https://github.com/Rogerhu12/math-research-public/actions/runs/48665907939), source dcbb629889a3a8deb8a7cb363bdfe5446809fe00, one OpenBLAS thread, Python 3.12, NumPy 2.3.5, $n=16384$, row $m_{\rm index}=30$ of the envelope search. The [workflow](../../../.github/workflows/exact-nearby-e68-r634-southern-round-normal.yml) specifies the two original archives, verified inputs, arguments and installation. The output line including newline has SHA-256 32428516bb20d1db4e96addd2c5e9dbaa577e4daf9dc11c97e8978535375c190. The simultaneous enclosures use the [same original real root and frame](R634-all-proximal-normals-of-the-physical-two-turn-annulus.md), with angular allowance $.055993$ and frame allowance $.00018860$ including the reference comparison. On each cell the formula for the stopping slope is $j(hb-e\sqrt{1-v^2-h^2})/(1-v^2)$ for $v=p\cdot V_0$, from (1) on the increasing branch.

On the northern turn the cited normal-cut bounds give
$$
 .76378<\sqrt{.72833^2+.230^2}\le j<1.252,\quad b>.762,\quad
 -.497+.230(.8679)/1.252<e<.478.
$$
The lower estimate uses the signed northern $u_0<-.230$ and $p\cdot N_0>-.497$. At $m=.59$ equation (1) gives
$$
 Q>\sqrt{.72833^2+.230^2-.59^2}>.48503,\qquad
 z>-.497+.230(.8679)/1.252+.762(.59)/1.252>.0215 ,
$$
$$
 A>.762\sqrt{1-(.59/.76378)^2}-.478(.59/.76378)>.114 .
$$
On the whole intermediate northern interval $Q$ stays positive since $|u_0|<.391$. For either side the limiting tangent $V_0$ is unchanged, with projected angular numerator $u_0 p\cdot N_0+Q_0 p\cdot U_0=jb>0$ and winding one by the original marked symmetry and degree. These properties persist for the actual layer.

## Matching the radial metric to the intended cap

Let $k_s>0$ be the scaled curvature at the chosen positive start and $k_e=1-m^2$. In conformal distance $\epsilon y$ inward, $0\le y\le1$, prescribe
$$
 \epsilon w^2 K=6y(1-y)(m-u_{\rm start}-\epsilon(k_s+k_e)/2)
                         +\epsilon((1-y)k_s+y k_e).
$$
The right side integrates to $m-u_{\rm start}$, so $u$ reaches exactly $m$. This gives both endpoint curvature values. Use the analytic strip estimate of the rapid continuation with the signs reversed for inward time. In the limit $Q$ is bounded away from zero on the full closed cylinder as verified above. The $O(\epsilon)$ end terms in the scaled curvature and the unchanged angular data at a fixed strictly positive starting parallel obey that same estimate. Integrate the spatial frame and position from the actual initial values. Their period remains closed by the flat frame connection and the initial Euclidean period. At the start the full second jets match by the given first jets, unchanged angular and mixed entries and the Gauss equation. At the other end the round cap of radius $w_e/\sqrt{1-m^2}$ has the prescribed material metric through two derivatives. One may use a smooth ramp flat to every order against the old and new curvature germs in place of the linear end blends: take fixed nonnegative cutoff weights on $[0,1]$ supported near their respective ends, include the two continued endpoint profiles in the scaled coefficient with factors $\epsilon$, and normalize a positive interior bump to obtain the same total change in slope. For the round germ in conformal distance from the endpoint the scaled curvature $w^2K=1-u^2$ depends only on the prescribed terminal slope and time, independently of the final radius.

Both continuations can be embedded with the original annulus. In the zero-width limit the rotation of $U$ about the fixed $V_0$ has size at most $\arcsin(.46/.64516)$ on the south and $\arcsin(.59/.76378)+\arctan(.391/.72833)<1.39$ on the north, below $\pi/2$. Thus the old transverse component stays positive and the tubular projection proof in the rapid continuation applies on each end. The original compact ends are separated. The two complete *material* caps still require genuine spatial fillings with the full incident traces, and the short layers have no asserted uniform reach.
