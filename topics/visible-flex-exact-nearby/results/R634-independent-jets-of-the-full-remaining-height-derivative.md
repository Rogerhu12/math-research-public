# Controlling the actual remaining height derivative at arbitrarily many marked points

Consider the [embedded full-height receivers](R634-both-real-height-traces-on-embedded-round-metric-disks.md) at $m=.46,.59$. In each case the incident spatial curve $C(\theta)$ and the receiver have the same metric boundary, with radius $w$, slope $m$, and the same height $f=p\cdot C$. There is a single unresolved function
$$
 \mathcal R=p\cdot U-\partial_\nu F ,
$$
where $U$ is the outward material unit meridian of the incident piece, and $F$ the height solution on the round disk with this boundary value. Its vanishing gives full attachment by the [weak criterion](R634-a-one-sided-weak-darboux-test-on-both-actual-parallels.md).

On each side one can prescribe arbitrary sufficiently small changes of $\mathcal R$ at any fixed finite list of distinct points in some open subinterval of the first mirror sector, keeping the terminal round metric fixed. The incident layer may be chosen sufficiently short depending on the list. One can prescribe any fixed finite number of angular derivatives there as well. The changes use only smooth radial alterations of the interior of the layer with unchanged length, terminal radius and all endpoint metric jets. The two ends can be treated independently. This is a statement about the difference of the two actual responses, with no restriction that the original difference vanish.

## The limiting second-order operator

Use $V=C_\theta/w$, $j=|V_\theta|$, $E=V_\theta/j$, $B=V\times E$, $\tau=E_\theta\cdot B$. Then
$$
 E_\theta=-jV+\tau B,\qquad B_\theta=-\tau E,\qquad
 U=(-m E+Q B)/j,\quad N=(Q E+m B)/j,\quad Q=\sqrt{j^2-m^2}.
$$
Use the zero-duration limit of the layer for the following first variations. The full fixed-end physical variations have in their smooth closure the columns $\dot C=-B G$ for $G=g(j)$ with $g$ smooth, as detailed below. Such curves satisfy $V\cdot\dot V=0$. Differentiation gives
$$
 w\dot V=\tau G E-G'B,\qquad
 w\dot V_\theta=-j\tau G V+(\tau'G+2\tau G')E+(\tau^2G-G'')B .
$$
Differentiating $U\cdot V=0$ and $U\cdot V_\theta=-m$ yields
$$
 p\cdot\dot U=\frac{1}{w j}
 \left[v(Q G'+m\tau G)+
 z\left(G''-\tau^2G+\frac{m}{Q}(\tau'G+2\tau G')\right)\right],
$$
where $v=p\cdot V,\ z=p\cdot N$.

The smooth solution of the Dirichlet problem depends smoothly on the prescribed height by the linear isomorphism in its proof. For boundary values $a$ let $\Lambda a$ be the outward derivative of the solution of $\mathcal L h=0$ with those values. The full limiting variation is therefore
$$
 \dot{\mathcal R}=p\cdot\dot U+\Lambda((p\cdot B)G).
$$
The leading coefficient of the differential term is $z/(wj)>0$. The second term satisfies the ordinary Dirichlet Schauder bound from $C^{k+1,\alpha}$ to $C^{k,\alpha}$ for every integer $k\ge1$, and its value at a point is bounded by the $C^{1,\alpha}$ norm of the data by boundary regularity for smooth coefficients. This use of an elliptic inverse concerns the whole actual disk.

## Actual radial parameters

On any interior slope interval of the layer write $D(u)=-dr/du>0$ as slope increases inward. Then $w_u=-uD$ and $X_u=-D U$. Smooth variations $\delta D$ of compact support with $\int\delta D=\int u\delta D=0$ preserve length and terminal radius exactly. In the thin limit on fixed interior slope intervals $D=O(\epsilon)$; choose start and end ramps as in the parallel-cut construction. At zero duration $V,E,B,j$ are frozen, so
$$
 \dot C=-B\int \sqrt{1-u^2/j^2}\,\delta D(u)\,du .
$$
The $\int u\delta D$ term cancels at every angle. For rigor about differentiating at the singular limit, vary $D$ by $\epsilon a\delta D$ on the fixed subinterval, with $a$ in a small complex disk. The two exact moments allow the old downstream metric. There $w$ is obtained by a linear integration. In the angular analytic system of the rapid layer the principal terms still have factor $O(\sqrt\epsilon)$ in $(Q,\sqrt\epsilon P)$, since the conformal time derivative with respect to slope is $-D/w$ and $D=O(\epsilon)$ on the varied interval. The zero-duration ODE for $Q$ and the frame is independent of $a$. The same analytic strip estimates apply uniformly also to complex $a$, using the analytic branch from the unperturbed positive $Q$. The compactly supported functions need only be smooth in the real evolution variable. The finite Fourier approximations are holomorphic in $a$, and uniform convergence on a smaller strip gives holomorphic dependence, or one can use normal families and uniqueness. Thus $\partial_a U=o(1)$ in each fixed angular norm, also downstream by the unperturbed rescaled evolution from the end of the varied interval. Integrating $X_u=-D U$, dividing the $a$ derivative by $\epsilon$ and using total remaining length $O(\epsilon)$ proves the claimed limit in every fixed angular norm. Choose the genuine initial cut sufficiently close to the root first. The old limiting data enjoy all strict conditions used in the height estimates.

The integral columns are dense in $g(j)$ in every fixed $C^k$ topology on the angle circle. Indeed apply a continuous annihilator to the functions $\sqrt{1-u^2/j^2}$. The result must be affine in $u$ on the chosen open interval because both moments of the tests vanish. The functions are analytic in $u$ for $|u|<\min j$ in every fixed angular norm. Expanding at zero shows that the annihilator kills $j^{-2m}$ for every $m\ge1$. Polynomials in $j^{-2}$ without constant term approximate any smooth $g(j)$ with all derivatives through a prescribed finite order, since $j$ stays in a compact positive interval. Divide by $j^{-2}$ first and approximate the highest derivative and integrate for the scalar polynomial approximation. One additional derivative gives density in the Hölder norms used here.

## Separating all the requested jets

The true $j$ is nonconstant on both rims. For example, at the two mirror marks $P=0$ and the [opposite signs of the measured relative tensor](R634-three-turns-of-the-true-relative-tensor-at-both-ends.md) put $Q$ on opposite sides of $\sqrt{1-u_0^2}$. This remains true on sufficiently close cuts. Choose a subinterval where $j'\ne0$ and $j$ is one-to-one. Let a linear combination of the desired evaluations of the residual jets annihilate the limiting variations. By the density just proved it annihilates $\dot{\mathcal R}$ for all smooth $g(j)$. Take a marked point with nonzero coefficient at the largest order $k$ present. For $j_*$ its value there test
$$
 g_\delta(s)=\delta^{k+2}\chi((s-j_*)/\delta),
$$
with a compactly supported smooth function $\chi$ equal to $x^{k+2}/(k+2)!$ near zero. The global $C^{k+1,\alpha}$ norms of these composed inputs tend to zero for $\alpha<1$, including at any other preimages of $j_*$. The elliptic contribution to all the chosen observations therefore tends to zero. All other selected points are outside the support. At the chosen point the surviving term is the specified coefficient times $z(j')^{k+2}/(wj)\ne0$. This is impossible. Thus all evaluations have full rank simultaneously.

Select a finite collection of smooth moment-free control columns giving an invertible square matrix for these observations. The actual matrices after the indicated rescaling converge to it since the height solution and its Dirichlet inverse depend smoothly on the data. They remain invertible on sufficiently short genuine layers. The finite-dimensional inverse theorem gives the assertions, preserving positive curvature and all strict height and embedding margins for small changes. There is no uniform inverse estimate as the locations become dense, and the result alone does not prescribe an arbitrary large change or an entire function.
