# Changing the local rotation axis is necessary already in the second isometric jet

**Proved.** Let $X$ be a $C^2$ immersion of a connected closed surface in $\mathbb R^3$. Suppose there is an isometric second-order variation, with both velocity and acceleration $C^2$ in space. At each material point, compare the moving tangent-normal frame to the original one by the proper rotation $R_t$. Write $\omega$ for the spatial angular velocity and $\dot\omega$ for its time derivative at zero. If
$$
                   \omega\times\dot\omega=0
                   \qquad\text{everywhere},                         \tag{1}
$$
then the first variation is an ambient infinitesimal rigid motion. At points of zero angular velocity the hypothesis puts no condition on the acceleration. No convexity, genus, embedding, thickness or analytic regularity assumption is used.

In particular an exact closed motion cannot be made by assigning an arbitrary fixed axis to each point and giving each axis its own angle function of time. Here the angles may vary in space as well as time, with two time derivatives in the indicated topology. This includes the spatially varying rational rotation law specified below. A moving denominator can evade the [finite-dimensional position argument](./R940-a-finite-dimensional-position-space-contains-only-finitely-many-rigid-classes-at-one-metric.md) but the one-factor formula still fails. A nonrigid smooth construction has to turn local axes somewhere in every choice of global moving frame in which the velocity is nonrigid.

## Jet equations

Take the oriented double cover if needed. A second-order variation means fields $Y,Z$ with $X_t=X+tY+t^2 Z/2$ satisfying the metric identities through order two. Equivalently in $C^1$ on the differentials,
$$
 dX_t=R_t\,dX+O(t^3),\quad
 R_t=I+2t[V]+2t^2([V]^2+[U])+O(t^3),
$$
where $[v]w=v\times w$, $2V=\omega$, $4U=\dot\omega$. Indeed the two images of an orthonormal tangent pair have Gram matrix $I+O(t^3)$, so orthonormalizing and adding the positive normal gives the rotation, independent through the two jets of the chosen frame. Equivalently one can use the positive polar correction of the tangential Gram matrix. Orthogonality gives the expansion. For just two time derivatives of an actual motion we apply this to its two-jet. On $r=|V|>0$ write $U=-\mu V$ by (1), where $\mu$ is $C^1$ there.

Exterior differentiation in space and left multiplication by $R_t^T$ give
$$
          (R_t^T dR_t)\wedge dX=0
$$
through order two. The axial vectors of the coefficients of $t,t^2$ on $r>0$ are
$$
          2dV,\qquad -2(\mu\,dV+ V\,d\mu+V\times dV).
$$
For a vector-valued one-form $B$, the identity $B(e_1)\times dX(e_2)=B(e_2)\times dX(e_1)$ in a positive orthonormal pair says exactly that $B$ is tangent and has zero tangent trace. Hereafter identify tangent vectors with their images by $dX$. Thus $A=dV$ is tangent and trace-free everywhere, and $V\,d\mu+V\times dV$ has the same properties on $r>0$.

Let $N$ be the chosen normal, $S=-dN$, $h=V\cdot N$, $W=V-hN$, $u=|W|$. In addition to $dh=-\langle W,S\,\cdot\rangle$, we have
$$
                             SA=(SA)^T.                              \tag{2}
$$
Indeed exterior differentiation of $N\cdot dV=0$ gives $dN\cdot\wedge dV=0$. This is valid distributionally for $C^1$ fields by local smoothing.

## A signed integral across tangencies

Where $u>0$ choose $e_1=W/u$, $e_2=N\times e_1$, and write
$$
             A=\begin{pmatrix}a& b\\c&-a\end{pmatrix}.
$$
Subscripts on functions denote these two derivatives. Tangency and trace of the second form of the jet equations above say
$$
      h\mu_1+uc=0,\qquad h\mu_2-ua=0,\qquad
                           u\mu_1+h(b-c)=0.
$$
Also $r_1=ua/r,\ r_2=ub/r$. Consequently, **including at $h=0$**,
$$
    r_1=(h/r)\mu_2,\qquad \mu_1=-(h/r)r_2,\qquad
          dr\wedge d\mu=(h/r)(\mu_2^2+r_2^2)\,dA_g .               \tag{3}
$$
At $u=0$, $r>0$, tangency gives $d\mu=0$ and also $dr=0$.

To integrate the signed identity on a closed surface we need to prevent flux from the possibly very irregular set $h=0$. Equation (2) gives $S_{11}b=2S_{12}a+S_{22}c$. Thus
$$
\begin{aligned}
 (dh\wedge dr)(e_1,e_2)
     &=-\frac{u^2}{r}(S_{11}b-S_{12}a)\\
     &=-\frac{u^2}{r}(S_{12}a+S_{22}c)
      =-\frac{u h}{r}(S_{12}\mu_2-S_{22}\mu_1).
\end{aligned}                                                        \tag{4}
$$
In particular $|dh\wedge dr|\le C|h|$ on each compact region $r\ge r_0>0$, also at $u=0$. No bound on $\mu$ near $r=0$ is needed.

For any nonnegative smooth cutoff $\chi(r)$ compactly supported in $r>0$, let $\sigma_\eta(h)$ be a smooth approximation to the sign function, equal to the sign outside $|h|<\eta$, with derivative bounded by $C/\eta$ and absolute value at most one. Integrate the exterior derivative of
$$
                      \chi(r)\sigma_\eta(h)\mu\,dr .
$$
The integral vanishes, by local smoothing or the weak exterior derivative formula for products of $C^1$ functions and exact differentials. There is no term from $d\chi\wedge dr$. The term containing $\sigma_\eta'$ tends to zero by (4) and dominated convergence, since $|h|\mathbf1_{|h|\le\eta}/\eta$ is bounded and tends pointwise to zero. We have proved
$$
       \int_M\chi(r)\operatorname{sign}(h)\,dr\wedge d\mu=0.
$$
By (3) the integrand is nonnegative. Everywhere with $uh\ne0$ we get $\mu_2=r_2=0$, hence $d\mu=dr=0$ and all entries of $A$ vanish. This argument requires neither regular level sets nor a global choice of sign for the normal component.

## Excluding the two exceptional regions

On $u>0,h=0$ the original equations give $a=c=0$. Hence on the whole surface
$$
                              dV(W)=0 .
$$
Use the complete flow $\Phi_s$ of the $C^1$ tangent field $W$. The identity $V\circ\Phi_s=V$ implies that nonvanishing of $dV$ persists along any orbit, by invertibility of $d\Phi_s$. Nonvanishing of $W$ also persists there. If both were nonzero somewhere, the entire orbit would have $h=0$, so
$$
          \frac{d}{ds}X(\Phi_s(p))=V(p)\ne0
$$
for all real $s$. This contradicts boundedness of the closed immersion. Thus $A=0$ wherever $u>0$.

On the interior of $\{u=0\}$ we have $V=hN$, $dh=0$, $A=-h S$. It follows by continuity that $A$ is symmetric everywhere. Its intrinsic Codazzi equations follow from $d(dV)=0$ by taking the tangent part, valid weakly by the same product rule. It is trace-free. By the conformal-chart proof in [the finite position space theorem](./R940-a-finite-dimensional-position-space-contains-only-finitely-many-rigid-classes-at-one-metric.md#the-support-of-the-leading-tensor), a nonzero such tensor cannot vanish on an open set. If $A$ is nonzero we must therefore have $u=0$ on all of $M$, and $h$ is a nonzero constant. Then $\operatorname{tr} S=0$ globally, making $X$ harmonic on a closed surface, an impossibility. This proves $dV=0$. Finally $dY=2V\times dX$ gives the stated infinitesimal rigid motion.

## Consequence for actual rotations

If relative to a reference material frame the local rotations have a fixed axis at each point, their angular velocities and accelerations are collinear at every regular time, including times when the rotation is the identity. Apply the result with the instantaneous immersion as base at each time. The global angular velocity is spatially constant at each time, and so is the translation velocity after subtracting its rotation field. Solving this ordinary rigid-motion equation puts all poses in one rigid class. For example the unit quaternions proportional to
$$
                     (1+t\mu(p),\,t V(p))
$$
where defined, have the indicated property for arbitrary spatial coefficients. Multiplying the whole movie by any time-dependent global rigid motion cannot convert it into a nonrigid one. Condition (1) only at a single time need not rule out a later nonrigid velocity. The argument does not concern time-irregular continuous motions or local axes which turn.