# R1774. Arbitrary pointwise rotation speeds cannot join the two thick dihedral ends

Take the two actual maps $F_\pm=X\pm eY$ of [R1600](R1600-a-thick-dihedral-sphere-with-a-macroscopic-material-relabelling.md), with precisely its material labels and poses. For an isometric immersion $F$, let $Q_F$ be the rotation carrying the oriented differential frame of $F_-$ to that of $F$. This is independent of the choice of common oriented orthonormal material basis.

**Only the two endpoints up to translation** are spatial $C^2$ isometric immersions satisfying
$$
                         Q_F Q_{F_+}=Q_{F_+}Q_F
$$
at every material point. There is no regularity requirement on the rotation speed beyond that of the immersion and no proportionality of angles. The condition would in particular hold for interpolation by arbitrary point-dependent angles about the prescribed relative axes. Any genuine path between these two maps must leave those axes, even if no reach condition is imposed in the interior.

More generally, on any compact connected oriented surface without boundary, consider a continuous path in spatial $C^2$ of isometric immersions starting with strictly positive support about some point. If at each material point the relative rotations from the start **commute pairwise** throughout time, then the whole path consists of ambient rigid motions. This includes any prescribed single axis per point, varying freely in space, with arbitrary continuous rotations along it. No temporal derivative is used.

[R1663](R1663-three-isometric-frames-on-one-Cayley-line-force-a-rigid-motion.md) treats three frames with a spatially constant ratio of the two Cayley vectors, without a support hypothesis. Here the spatial ratio is free. The first assertion concerns even a single third frame and uses an actual pointwise obstruction computed on the prescribed dihedral pair. The second uses a signed integral on closed surfaces.

## The local equation at a third frame

Take any two maps $F_\pm$ with the same metric for which their midpoint $X$ is an immersion. Write $V=(F_+-F_-)/2$. At each point there is a unique $C^1$ field $W$ satisfying
$$
                      dV=W\times dX.
$$
Indeed $dV$ is an infinitesimal isometry of $X$ by subtraction of the metrics. In an orthonormal frame the two tangent columns of $dV$ have skew tangential part and two arbitrary normal entries, giving exactly the three components of $W$. The relative rotation is the Cayley rotation of $W$ and has angle strictly below $\pi$. The closure of $dV$ gives $dW\times dX=0$ as an exterior two-form. Thus $dW=dX\,C$ for a trace-free tangent matrix $C$ as in R1663.

On $W\ne0$ write $w=|W|$, $n=W/w$. Any commuting rotation preserves the oriented axis $n$, since the endpoint rotation is neither the identity nor a half turn. Locally this follows also by its nonzero skew part. A commuting third frame has
$$
                 dF=dX+A\,dV+B\,n\times dV .                            \tag{1}
$$
In fact on $n^\perp$ identify $n\times$ with multiplication by $i$. For the unit phase $\zeta$ of the third rotation the equation is $1+iwA-wB=\zeta(1-iw)$, which defines real $C^1$ coefficients. Along $n$ the differential is unchanged. If $B=0$, taking absolute values gives $A=\pm1$, exactly the endpoint differentials.

On taking the exterior derivative of (1), the terms involving $dA,dB$ are perpendicular to $n$. The remaining term is parallel to $n$ since
$$
 dn_1\times(W\times e_2)-dn_2\times(W\times e_1)
               = W(dn_1\cdot e_2-dn_2\cdot e_1)
$$
in an orthonormal tangent frame of $X$. Hence at any genuine third differential,
$$
             P C=(P C)^\mathsf T,\qquad P=I-n_T n_T^\mathsf T ,         \tag{2}
$$
where $n_T$ is the two-component tangent projection. In particular
$$
                              \det C\le0 .                             \tag{3}
$$
For positive definite $P$ this follows from similarity to a real symmetric matrix and trace zero. For rank one take $P=\operatorname{diag}(0,1)$, so $C_{21}=0$ and again the determinant is nonpositive. This includes the rank loss of the displacement differential at a tangential axis.

## The actual dihedral pair carries an open violation

Write $S=\sin2q$, $D=\cos2q$, and use the R1600 profiles and cylindrical frame $e_r,e_q,e_3$. The field determined by $V=eY$ is
$$
               W=-\frac{2eb}r S e_r+\frac{e a'}{Lr^2}D e_q
                                        +\frac{3e}2 h S e_3 .          \tag{4}
$$
The radial and vertical coefficients follow from $V_q=W\times r e_q$, and the middle one from $V_x\cdot e_r$. Here primes denote derivatives in the original $x$.

On the regular cylinder $W$ vanishes only at $x=0,\ S=0$. In fact $a'=-a(u+2P_{\rm ref})$, with $P_{\rm ref}=B_{\rm ref}f'$ in R1600. For $x>0$, $u+P_{\rm ref}/2>0$ by its scalar equation there (or the integrating factor in $w'+(u-P_{\rm ref}/2)w=3P_{\rm ref}^2/4$), and $P_{\rm ref}>0$. Reflection gives the result for $x<0$. Thus the complement of the four zeros on the cylinder is connected.

At $q=0$ direct differentiation of (4), including the rotating basis, gives
$$
 W_x=\frac1r\left(\frac{ea'}{Lr^2}\right)'X_q,\qquad
 W_q=\frac{3eh}{Lr^2}\,X_x .
$$
For the second equation the radial coefficient is $-4eb/r-ea'/(Lr^2)=-3e u h/(Lr)$. The R1600 expansion $a=1-3B_{\rm ref}p_0x^4/8+O(x^6)$ gives $(ea'/(Lr^2))'<0$ for all sufficiently small positive $x$. Hence $\det C>0$ at these actual points.

The skew part in (2) is real analytic on the connected punctured cylinder, viewed as a tensor relative to $g_X$. It is nonzero somewhere by (3), so its nonzero locus is dense. By (1) and continuity $B=0$ everywhere on this cylinder, even for a merely $C^2$ third frame. The sign $A=\pm1$ is constant by connectedness. Continuity at the four punctures and the poles now gives one endpoint differential throughout. Integration proves the assertion. At any of the exhibited positive determinant points alone, a continuous path of commuting differentials could not go from one endpoint to the other.

## A closed-surface test with an arbitrary clock

Consider first any subinterval whose endpoint midpoint $X$ is an immersion with $(X-O)\cdot N_X>0$. The coherence of the pointwise rotations survives a change of starting frame within the path, since products and inverses of commuting rotations commute. At a material point with $W\ne0$, continuity in time supplies at least one genuinely different third rotation on the subinterval. Its time can depend on the point. Thus (3) holds wherever $W\ne0$. It extends to the boundary of that set by continuity, and $dW=0$ in the remaining interior.

The vector-valued differential identity gives
$$
 0=\int_M d\big[(X-O)\cdot(W\times dW)\big]
   =2\int_M (X-O)\cdot N_X\,\det C\,dA_X .
$$
The other term in the product rule vanishes by $dW\times dX=0$. At $C^1$ regularity of $W$ the identity follows by smooth approximation in $C^1$ before integration. Thus $\det C=0$ everywhere. If $dW$ has rank one at a point it has constant rank one near it, and $\ker C=\operatorname{Im}C$ by trace zero. The rank-one continuation argument in the closed-surface lemma of R1663 applies directly. Namely in a constant-rank chart $W=\gamma(s)$ the levels are straight generators of $X$ parallel to $\gamma'(s)$. Using a fixed linear projection $t$ along a generator gives $X=P_0(s)+tV_0(s)$ there. The germs of these two coefficients persist along it, so $\|dW\|\ge|\gamma'|/|P_0'+tV_0'|$ prevents rank loss at any finite end. Such an end has finite material length and extends by compactness. Unbounded $t$ is impossible on the compact surface. This excludes rank one. Consequently $W$ is constant and the two subinterval endpoints differ by a rigid motion.

To pass to the entire path let $S$ be the times whose map is congruent as a material map to the initial immersion. This set is closed by compactness of the orthogonal group and convergence of translations after evaluation at one label. At every time in $S$, strict support holds about the transported origin with a suitable choice of orientation. By compactness and spatial $C^1$ continuity the midpoint with any sufficiently nearby time is an immersion with the same strict support. The subinterval argument shows $S$ is open. It contains the start, proving the claim.

These results allow changes of the spatial rotation axes between intermediate times. They give no quantitative lower bound for the Gram error of a trial and use the commutation condition in the chosen poses.
