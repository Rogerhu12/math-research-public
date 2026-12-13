# The straight-geodesic alternative with different centers on opposite sides of the mirrors

**Proved.** Let a $C^{1,1}$ embedded material sphere $X$ in three-space and its smooth comparison metric $g$ have any subset of the three coordinate mirror symmetries. Use the round sphere for material coordinates with those same reflections, acting by spatial reflections on $X$. Write $A=dX^t dX$ and $0<e<1$ for the maximal relative error. Cut the material sphere by the chosen mirrors into closed pieces $P$. It suffices to have one point $q_P$ of space per piece such that
$$
    (X(p)-q_P)\cdot N(p)>0
       \qquad\text{for }p\in P\text{ with }
          \operatorname{spec}(g^{-1}A)(p)=\{1-e,1+e\}.                 \tag{1}
$$
There is no requirement on which side of the mirror the center lies. Even positivity in the part of the piece with just one sign active is unnecessary. In particular the centers can differ and the surface may have **no star center**.

If a nonzero equilibrium stress of the signed maximizing slots exists, the conclusions of the [saturated geodesic alternative](./R940-a-saturated-straight-geodesic-must-join-the-two-types-of-contact.md) at the [weaker regularity](./R940-the-saturated-chord-alternative-with-only-bounded-first-derivatives-of-the-material-tensors.md) follow, including a straight segment, saturated at constant speed, connecting the two different spectral types in a single pose. The [branching and curvature tests](./R940-branching-or-linear-opening-at-the-end-of-a-saturated-segment.md) apply. The connecting segment need not stay in one piece.

## Boundary cancellation

Average the positive measure on signed active slots over the mirror group. It remains nonzero, positive on the slot space and in equilibrium. Its signed tensor density $S$ cannot vanish because $(A-g):S$ equals $e$ times its positive base mass. Use the notation $\omega$ and $Y_h$ of the [signed area proof](./R940-a-signed-area-test-for-peak-stresses-on-a-strictly-star-shaped-sphere.md). The crucial transformation of the closed vector one-form is, for each generating reflection $J$ and corresponding orthogonal spatial reflection $B$,
$$
                         J^*\omega=-B\omega .                          \tag{2}
$$
Indeed $dX$ applied to the symmetric tensor gives an invariant spatial vector flux with the spatial action $B$. Contracting the flux density into the *oriented* area form changes sign under reflection. This computation is local and hence also valid for measures.

In smoothing by rotations of the round material sphere, choose a conjugation-invariant density about the identity, for example a bump of squared rotation angle. This has all the estimates used in the signed area proof. Conjugating by any $J$ preserves both the density and Haar measure, so (2) holds for the smooth closed forms $dY_h$. With the zero mean normalization this gives $Y_h(Jp)=-B Y_h(p)$. On the fixed circle, $Y_h$ therefore takes values in the **line** normal to the spatial mirror. Differentiation along the circle stays in that line. In particular
$$
               (Y_h\times dY_h)|_{T\partial P}=0                       \tag{3}
$$
on every side of each piece, exactly for every smoothing scale. This avoids any trace assertion for the original measure on the mirror.

Apply Stokes to $(X-q_P)\cdot(Y_h\times dY_h)$ on each piece. By (3) the boundary integrals vanish separately, even with unrelated centers on the two sides. Corners give no extra terms. The other term is controlled by the same global bound $C\|Y_h\|_2 h\|\lambda_h\|_2=o(1)$, since differentiating the position removes its constant shift. Here $\lambda_h$ denotes the smoothed base mass. Thus on every piece
$$
           \int_P (X-q_P)\cdot(Y_{h,1}\times Y_{h,2})=o(1).             \tag{4}
$$
In particular one can deduce a vector area identity for each piece by subtracting two choices of center.

## Localizing the sign

Suppose the averaged stress has no same-sign scalar contact in its support. Its two spectral lines are then distinct with Lipschitz frames locally around this compact support. Write $\lambda_{\pm,h}$ for the separately averaged signed-slot masses, taken positive. At points of $P$ where both smoothed masses are nonzero, the opposite-sign part of the polarization in (4) has a uniform strictly negative coefficient for small enough $h$. Indeed any limiting foot of both signs lies in $P$ and has both extreme eigenvalues. The two prelimit feet can lie in *different* pieces. Compactness and (1) give the claimed sign nonetheless, using the determinant formula at their common limit. If there is no such limit the two masses cannot overlap there at small scales. The equal-sign coefficient still has the $O(h^2)$ bound from the two alternating products. Hence
$$
      \int_P\lambda_{+,h}\lambda_{-,h}
                 \le o(1)+C h^2\int\lambda_h^2=o(1).
$$
Sum over the pieces. The estimates are on smoothed densities with respect to the round area, so no singular mass is discarded at any mirror. Use the Lipschitz flow-box and mutual singularity proof on the **uncut** sphere to exclude such a stress. This forces a same-sign scalar contact in the support. The farthest-point and one-sign propagation argument yielding the saturated connection uses no star condition at all, proving the result.

## Use in physical descent

The same compactness alternative for the [one fixed polynomial middle sphere](./R940-one-polynomial-middle-sphere-and-a-stress-alternative-for-global-best-errors.md) follows on replacing the global star bound by a uniform piecewise positive bound. It suffices to impose this bound on points where both signs are within a fixed positive tolerance of saturation. Indeed any limiting two-sign point in a convergent sequence of near-maximizing poses then obeys (1). With unconstrained single-pose descent one can impose the finite symmetries by averaging after separation as before. An actual obstruction to descent still has to be ruled out in order to conclude convergence. In particular, the [negative support at three actual stations](./R940-three-stations-of-the-long-movie-have-no-star-center.md) does not by itself give an obstruction.
