# One backward propagation from the parabolic circle tests the entire negative waist

**Proved.** In the single negative waist cases of the [closed negative belt criterion](./R940-the-positive-collar-can-be-dropped-from-the-optical-test.md), the optical hypothesis is equivalent to the following one-dimensional trace test. It uses no Cauchy problem into the positive side. It covers the [planar waist](./R940-a-four-row-kernel-test-for-a-large-closed-background.md) and the [interchanging waist](./R940-an-exact-closed-sphere-reduction-with-no-planar-waist.md), with the same static hypotheses.

Write $l=-A$, $x=-t$, and use the signed strip coefficients of (1) of the [Airy calculation](./R940-the-large-coefficient-Airy-system-has-only-a-finite-obstruction-off-one-shifted-arithmetic-set.md), evaluated at $(-x,z)$. Set $\chi=s/\rho$. Propagate from $x=0$ to $x=A$ by
$$
 \begin{split}
     U_x&=aU-x bV-x V_z+\sqrt{x}\chi,\\
     V_x&=bU-aV-U_z,\qquad U(0)=V(0)=0.                              \tag{1}
 \end{split}
$$
Use the solution which is $O(x^{3/2})$ in both components with all angular derivatives. Let $\Pi$ be the orthogonal projection on real pairs on the seam having angular period $\pi$ and the following additional conditions.

* Planar case: the second entry is zero.
* Interchanging case: the first entry is invariant and the second anti-invariant under the shift by $\pi/2$.

The inner product is the mean angular integral of the ordinary dot product. Define $H=\Pi(U(A),V(A))$. At $t=l$ form the physical vectors
$$
  r=\sqrt{g_{zz}},\quad d=g_{tz}/g_{zz},\quad h=\sqrt{g_{tt}-d^2g_{zz}},
  \qquad T=X_z/r,\quad W=(X_t-dX_z)/h.
$$
All quantities refer to the computational chart pulled back from the embedding, so the interchanging seam need not be the material waist. Take $e$ a unit vector on the axis of the spatial half turn and set
$$
        P=\Pi\left(-s\left(\frac{d\,e\cdot T}{h}
                        +\frac{e\cdot W}{r}\right),
                         \frac{s\,e\cdot T}{h}\right).                 \tag{2}
$$
Then the criterion is just
$$
                          H\notin \operatorname{span}_{\mathbb R}P .    \tag{3}
$$
In the planar case $P$ has first entry $\pm s/r$, since $W$ is normal to the waist plane and $d=0$. Thus (3) asks if $rU(A,z)/s$ is nonconstant. If (3) holds then the conclusion of the [optical transfer](./R940-an-optical-variation-on-a-truncated-sphere-suffices-for-exact-image-change.md) follows. If it fails, the assertion is only about that first-order optical hypothesis.

## Direct and adjoint propagation

Take any smooth pair $(p_A,q_A)$ in the projected space. Solve in the direction of decreasing $x$ the geometric equations
$$
       p_x=-q_z-ap-bq,\qquad q_x=-x p_z+x b p+a q .                    \tag{4}
$$
They give the change of the second form with $L_{zz}=s p$, $L_{tz}=s q$ and the transverse entry from linearized Gauss. At the seam these data extend over the other half by the required symmetry. Indeed on using the smooth signed optical transverse coordinate near the seam the reflected field has precisely the same two initial components. The equations solve for the transverse derivatives there, so their differentiated equations identify all the jets. For the planar case the reflection leaves the angular entry fixed and changes the sign of the mixed one. In the interchanging case it also translates by $\pi/2$.

For completeness (4) gives smooth fields up to the turn. Use the energy
$$
             E_j=x\|p\|_{H^j_z}^2+\|q\|_{H^j_z}^2 .
$$
In $E_j'$ the principal terms cancel. The derivative of the weight is positive. Products of $b$ between the two components carry a factor $x$, including all commutators with angular derivatives. The remaining products are diagonal. Thus $E_j'\ge-C_j E_j$ and $E_j$ is bounded in the decreasing direction for each $j$. The solution exists on every strictly positive interval by the ordinary energy construction. One can project to finite Fourier modes there, use the same inequalities and gain compactness at each lower order from the equations. The bounds imply $p_x=O(x^{-1/2})$ in every such norm. It follows first that $p$ and $q$ have limits and then, directly by (4), that all transverse derivatives extend.

For (1) give zero data at $\eta>0$ and propagate to $A$. The energy square root $F_j=(\|U\|_{H^j_z}^2+x\|V\|_{H^j_z}^2)^{1/2}$ satisfies
$$
          F_j'\le (1/(2x)+C_j) F_j+C_j\sqrt{x}.
$$
This follows by the same cancellations with exchanged weights. Integration gives $F_j\le C_j x^{3/2}$ uniformly. The second equation then gives $V=O(x^{5/2})$ by integration of $V_x+aV=bU-U_z$. Two lower cutoffs $\eta'<\eta$ give a homogeneous difference on $[\eta,A]$ with energy square root at $\eta$ at most $C_j\eta^{3/2}$. Its bound at $x$ is at most $C_j\eta\sqrt{x}$. This gives existence, uniqueness in the stated class, and smoothness in $z$. Periodic integration by parts in (1) and (4) gives
$$
           \langle U(A)p_A+V(A)q_A\rangle
            =\int_0^A\sqrt{x}\langle\chi p\rangle\,dx .               \tag{5}
$$
Thus $H$ represents exactly the optical variation before imposing the physical periods.

## The one physical period

Develop the linearized fundamental forms on the universal cover of the belt. Gauss and Codazzi are the local infinitesimal compatibility conditions, so the only obstruction to a displacement on the belt is its circuit rotation and translation. At the initial circle the metric and its connection stay fixed. In the frame $(T,W,N)$ the two normal connection variations along $z$ are, up to a common sign,
$$
                   \frac{s p_A}{r},\qquad
                   \frac{s(q_A-dp_A)}h .
$$
This follows by applying the varied second form to $(\partial_z,T)$ and $(\partial_z,W)$. The corresponding infinitesimal rotation vector in space is therefore, up to an overall sign,
$$
                \frac{s(q_A-dp_A)}h T-\frac{s p_A}{r}W .
$$
Indeed its cross products with the first and second frame vectors give the two indicated normal rates in an oriented frame. Integrating the spatial vector over the circuit gives the infinitesimal rotation holonomy, since the unvaried moving frame conjugates the variation of the frame generator into space. Contributions separated by $\pi$ are related by the spatial half turn. The total vector is therefore parallel to $e$ and vanishes exactly when the inner product of (2) with the data is zero.

Zero rotation variation forces zero translation variation as well. In the planar case the waist remains a planar development to first order because the metric geodesic condition and zero mixed entry are preserved. The half-circuit at the background acts by a half turn in that plane, and a full circuit is its square by periodicity. The half-circuit motion in the plane has a fixed point depending smoothly on its rotation and translation near that half turn. Differentiating its square at the closed reference proves the assertion. In the interchanging case the development along the initial circle under a quarter shift, with the transverse direction reversed, is an improper rigid motion at the reference with eigenvalues $-1,i,-i$. The circuit is its fourth power to first order by the symmetry of the linearized data. The quarter motion again has a smoothly determined fixed point since one is not an eigenvalue, giving the same implication. These arguments use only frame and position development on the circle, which can also be done for a small parameter with the assigned linear change in the connection on that circle. After vanishing of the infinitesimal periods the developed displacement can be averaged under the required symmetries. The indicated form variation is already invariant under their pullbacks, so it is unchanged.

Consequently the attainable optical values on the closed belt are exactly the pairings with $H$ on the smooth projected space perpendicular to $P$. Both representatives are smooth. For (3) take $H$ minus its orthogonal projection on the span of $P$ as initial pair, giving a strictly positive value by (5). If desired average under the meridian reflection as well. It preserves the period-zero condition and the optical integral. Conversely a multiple of $P$ gives zero on every allowed variation. This proves the criterion.
