# R829. The mixed Gram circulation of closed material rings with both real collars fixed

Let $X(\ell,s)$ be a $C^2$ regular closed ring field on the R743 material, already carrying the specified outer and inner data. Its source metric is the original $g_0$. There is a genuine change of the interior position which preserves **every one of its present angular Gram values** and removes the mixed Gram circulation over a complete free radial interval. The two real angular motions are compactly supported without leaving a rotation or a relabeling at the inner end. An explicit bound below shows that the construction applies simultaneously to the R827 nonplanar reference family at every physical phase. It leaves the pointwise mixed and radial equations to be evaluated on the changed field.

Write $h=|X_s|$, $L=\int_0^P h\,ds$, and $\nu(\ell,s)=L^{-1}\int_0^s h\,ds\pmod1$. Write $Z(\ell,\nu)=X(\ell,s(\ell,\nu))$ with $s$ the inverse. Put
$$
 b(\ell)=L^{-2}\int_0^P[X_\ell\cdot X_s-(g_0)_{\ell s}]\,ds,\qquad
 w(\ell)=L^{-2}\int_0^P(e_x\times X)\cdot X_s\,ds=2A_x/L^2.
 \tag{1}
$$
$A_x$ is the signed projected $YZ$ area, with the original clockwise orientation. The integral for closed curves is unchanged by translating the spatial origin. Neither a planar ring nor half-turn symmetry is required.

For actual functions $\tau,\theta$ of material radius, define
$$
 Y(\ell,s)=Q_x(\theta(\ell))Z(\ell,\nu(\ell,s)+\tau(\ell)).
 \tag{2}
$$
Here $Q_x$ is a proper rotation about a fixed spatial axis, using the two native angular halves in one world frame. Then
$$
 |Y_s|=h,\qquad
 L^{-2}\int_0^P [Y_\ell\cdot Y_s-(g_0)_{\ell s}]\,ds
 =b+\tau'+w\theta'.
 \tag{3}
$$
Indeed $Z_\nu=L T$ has constant length at fixed radius. After changing variable to $d\nu=h\,ds/L$, the angular velocity terms in the integral are $L^2(\nu_\ell|_s+\tau')$. The integral of $Z_\ell|_\nu\cdot Z_\nu$ is shift invariant, as is that of $(e_x\times Z)\cdot Z_\nu$. All other original terms are retained. In particular the original nonuniform $h$ and the mixed source term may depend on angle. A rigid translation depending on $\ell$ would add zero to this circulation because $\int Z_\nu\,d\nu=0$.

Take $\chi(\ell)$ zero through the end of the forced sleeve at $.050069$, rising on $[.050069,.052]$, equal to one until $.759$, falling on $[.759,.765]$, then zero through the whole inner hard band. Use a quintic transition with flat first and second endpoint derivatives. Choose two smooth nonnegative unit-integral meridian densities $p_1,p_2$ supported inside disjoint free windows, and put $p=p_2-p_1$. If
$$
 J=\int w p\,d\ell\ne0,\qquad B=\int\chi b\,d\ell ,
$$
set $\theta'=-(B/J)p$, $\tau'=-\chi b-w\theta'$ and integrate both from zero at the outer end. Both have zero net integral; hence both angles and their jets vanish on the full inner hard band. Equation (3) gives the residual exactly $(1-\chi)b$. More generally the two angles multiplied by a free scalar $t$ give precisely $(1-t\chi)b$. At $t=0$ the old position and all old control derivatives agree identically. The closure constraints are on real lifted angles, stronger than a return modulo an unrecorded winding. A single phase shift would leave the endpoint angle equal to $-B$.

## A material lower bound on the twist denominator

Consider the R827 reference family on the genuine final fillet, including its paired nonplanar rotations supported in $.095<\ell<.598$. For $\ell>.602$ all R821 and R827 increments in this family vanish, and the R775 original reference is exactly the R750 rigid image of the source. Its $YZ$ rotation through $.5074\lambda$ preserves the oriented $YZ$ area, as does any axial or transverse translation. Let $P_0,A_0>0$ be the original perimeter and unsigned area of the clockwise R743 plane ring. On the inward parallel at material depth $u$ one has
$$
 L=P_0-2\pi u,\qquad A_{\rm uns}=A_0-P_0u+\pi u^2,\qquad
 w=-2A_{\rm uns}/L^2,\quad w_u=2(P_0^2-4\pi A_0)/L^3.
 \tag{4}
$$
The source ring has reach at least $.18$ and $0\le u<.112$ on the fillet, so these parallel rings are genuine embeddings. The perimeter follows from the integral of clockwise curvature $-2\pi$ and the speed $1+k_0u$. The area follows by integrating $A_{\rm uns}'=-L$. The two main sheets enclose an ordinary vertical material band centered on their common graph. Its horizontal length is at most two and the vertical separation is exactly $.4$, giving area at most $.8$. Each U is monotone in $Z$, with $Z$ variation $.4$. Its $Y$ excursion from its endpoint line is at most $L_U/2$, since the horizontal extrema are at equal arclength from its two endpoints by the symmetric turning profile. Equivalently use both endpoint arclength distances and take their minimum. Each cap contributes at most $.2L_U$. The actual $ .4\le L_U<.64$ gives
$$
 4.8\le P_0<5.28,\quad A_0<1.056,\quad
 P_0^2-4\pi A_0>9.76,\qquad w_u>.132 .
$$
The two disjoint real intervals $I_1=(.604,.609)$ and $I_2=(.752,.757)$ are inside the true freely variable fillet, which begins at $.602$ and ends at $.776$. They precede its required terminal vertical strip. Arclength gives $u\le.007$ on $I_1$ and $u> .109-(.776-.752)=.085$ on $I_2$. Thus $J>.132(.085-.007)>.010$ for any two nonnegative smooth unit densities supported in these respective intervals. If on their union another literal parent satisfies $\|w-w_{\rm ref}\|_\infty<.002$, the corresponding $J$ is $>.006$ for every phase. This is a genuine sufficient domain, and a different retained field may instead furnish a measured nonzero actual denominator.

The action can be made genuinely nonzero on an actual all-phase family. Start with the R827 reference $X^*_\lambda$ above, including a nonzero R821 bend away from phase zero. Set $f(\ell)=\int_0^\ell p$. It and its first two derivatives vanish on both hard collars, with $f=-1$ between the supports. The parent $\overline X_\lambda=Q_x(c_\lambda f)X^*_\lambda$ has the same angular speed and $w$ as $X^*_\lambda$, while its $b$ increases by $c_\lambda wf'$. Both windows lie where $\chi=1$. If $B_\lambda^*$ denotes the original value, choose $c_\lambda=(\lambda J-B_\lambda^*)/J$. Then $B_\lambda=\lambda J$ and the real compensating derivative is exactly $-\lambda p$. At phase zero the chosen reference is the original source and $B_0^*=0$, so $c_0=0$. For every $\lambda>0$ the resulting stationary comparison is between distinct positions, already on some rings of the circular fillet. In fact the derivative of their lifted axial rotation is nonzero on a window and a noncircular parallel is never invariant under all sufficiently small rotations about $x$. A relabeling preserves the geometric set of the ring. More explicitly the compact group of rotational symmetries of its plane image is finite, since a regular embedded simple closed curve invariant under every rotation is a circle, whereas its isoperimetric deficit in (4) is strictly positive. A continuous nonconstant rotation angle on the window takes values outside the countable set $2\pi\mathbb Q$ at some radius. The two compact sets at that radius have positive Hausdorff distance, hence remain distinct on an open interval by continuity. All hard positions and their two-jets still agree. The nonplanar central rings stay nonplanar under this action. For this family the fixed angular source metric holds wherever it holds for the R827 reference, in particular throughout $[.045,\mathrm{ANCHOR}]$ at its fully normalized speed. The formula also applies when a general retained parent has angular strain and preserves its actual value exactly.

## Exact differentiated position

The formulas make no extra radial-regularity assumption: $b,w$ are $C^1$ directly from (1) and the source two-jet. The normalized arclength primitive is $C^2$ even for a $C^2$ input. For $\int|X_s|$ its second radial derivative follows by integrating $T\cdot\partial_sX_{\ell\ell}$ by parts; the other integral is $\int|(I-TT^T)X_{\ell s}|^2/h$. The boundary term and $-\int T_s\cdot X_{\ell\ell}$ are retained on each partial arc, and the endpoint signs cancel only on a complete period. The implicit inverse of the same positive primitive therefore gives $C^2$ material coordinates.

In the original coordinates define $k$ by $\nu(\ell,k)=\nu(\ell,s)+\tau$. Put $D=\nu(\ell,s)+\tau$ and evaluate all primed functions of $k$ at that same shifted material point. Then
$$
 k_i=(D_i-\delta_{i\ell}\nu_\ell)/\nu_s,\quad
 k_{ij}=[D_{ij}-\delta_{i\ell}\delta_{j\ell}\nu_{\ell\ell}
       -(\delta_{i\ell}k_j+\delta_{j\ell}k_i)\nu_{\ell s}
       -k_i k_j\nu_{ss}]/\nu_s .
$$
The derivative $D_i,D_{ij}$ on the right is taken at the original unshifted $s$. With $G=X(\ell,k)$ this gives $G_i=\delta_{i\ell}X_\ell+X_s k_i$ and
$$
 G_{ij}=\delta_{i\ell}\delta_{j\ell}X_{\ell\ell}
 +(\delta_{i\ell}k_j+\delta_{j\ell}k_i)X_{\ell s}+k_i k_j X_{ss}+X_s k_{ij}.
$$
Write $D_x v=e_x\times v$. The true rotated derivatives are
$$
 Y_i=Q_x(G_i+\delta_{i\ell}\theta' D_xG),\quad
 Y_{ij}=Q_x[G_{ij}+\theta'D_x(\delta_{i\ell}G_j+\delta_{j\ell}G_i)
 +\delta_{i\ell}\delta_{j\ell}(\theta''D_xG+\theta'^2D_x^2G)].
$$
At each old control column, both period integrals, both angle primitives, the inverse coordinate and the parent at that very label must vary. The $t=0$ old columns reduce to the original ones exactly.

In an actual finite solver it is possible to tabulate the true shifted **displacement** of the complete ring and interpolate this vector on the old genuine tensor grid, with hard rows held to zero. All five material derivatives of a read come from that same interpolant. Its angular and mixed identities are then continuum design statements. The measured rows must include both the original and final circulation, every pointwise Gram component, physical two-jet and independently evaluated reconstructions. An apparent scalar improvement in (3) does not certify radial strain, local mixed strain, curvature, reach or the path of the rest of the shell.
