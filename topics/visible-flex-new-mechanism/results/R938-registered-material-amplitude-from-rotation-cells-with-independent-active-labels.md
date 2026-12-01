# The registered material amplitude from rotation cells with independent active labels

Fix finitely many corresponding material points with positions $x_i,y_i\in\mathbb R^3$ in two configurations. Write $d=\min_{R\in O(3),b\in\mathbb R^3}\max_i |y_i-Rx_i-b|$. This finite value is a lower bound for the same infimum over an entire material surface. The construction below resolves the two components separately and uses common poses on all labels. It complements the [two-component weighted registration test](../scripts/r938_two_rigid_parities_for_the_labelled_material_amplitude.py).

## Removing the translation at a specified rotation

For a probability vector $w$ write $\operatorname{Var}_w(z)=\sum_i w_i|z_i-\sum_jw_jz_j|^2$. At fixed $R$ put $z_i=y_i-Rx_i$. Then
$$\min_b\max_i|z_i-b|^2=\max_{w\ge0,\ \sum w_i=1}\operatorname{Var}_w(z).$$
Indeed any choice of $b$ gives $\sum_iw_i|z_i-b|^2=\operatorname{Var}_w(z)+|b-\sum_iw_i z_i|^2$. Conversely take the center $b_*$ of the smallest containing ball. It lies in the convex hull of the contact points. Otherwise strict separation gives a direction that decreases the distances at every contact point, and all other points have a positive margin. By Carathéodory's theorem at most four contact points have weights with centroid $b_*$. Their variance equals the squared radius. The one-point case has radius zero.

It follows that $d^2=\min_R\max_w\operatorname{Var}_w(y-Rx)$. A single weight valid over an entire rotation component suffices for a lower bound there. Allowing different weights on different rotation regions recovers the full finite test, including cases in which the optimal residual support changes with the pose.

## A complete family of finite lower certificates

For parity $p$ use $x_i^{(p)}=\operatorname{diag}(p,1,1)x_i$ and a proper column rotation $R(q)$ with homogeneous quaternion $q=(q_0,q_1,q_2,q_3)$. The signed zeros of the quaternion coordinates require no special choice of hemisphere. Divide by a coordinate of maximal absolute value, making that coordinate $1$ and putting the remaining three in $[-1,1]^3$. Four such closed cubes cover $\mathbb{RP}^3$.

For fixed $p,w$ center $x_i^{(p)},y_i$ by their weighted means and write the centered columns as $a_i,b_i$. Set $S=\sum w_i(|a_i|^2+|b_i|^2)$ and $C=\sum w_i a_i b_i^T$. With $T=\mathrm{tr}(C)$ and $z=(C_{23}-C_{32},C_{31}-C_{13},C_{12}-C_{21})$ put
$$K(C)=\begin{pmatrix}T&z^T\\z&C+C^T-TI_3\end{pmatrix}.$$
The unit-quaternion rotation formula gives
$$ |q|^2(\operatorname{Var}_w(y-R(q)x^{(p)})-s^2)= q^T[(S-s^2)I_4-2K(C)]q. $$
For each dyadic subcube choose weights supported on at most four labels. The polynomial on the right has degree at most two in each free coordinate. If its 27 tensor-product quadratic Bernstein coefficients are positive, the entire cell has residual greater than $s$ for every translation. All signs are exact rational comparisons for dyadic coordinates and weights and rational $s$. Both parities must be covered. Any explicitly specified rational quaternion and translation provide an independent upper bound by evaluating all corresponding positions.

For completeness take any $0\le s<d$. At each rotation one set of at most four labels and their weights gives variance greater than $s^2$. Approximate the weights by nonnegative dyadic masses and normalize, retaining the strict inequality. The same labels and rational weights work on an open neighborhood. Compactness gives a finite subcover. On closed cubes small enough, one selected quadratic has a positive uniform lower bound. Its Bernstein coefficients converge uniformly to its value at a point of the shrinking cube. This follows directly by substituting $z=z_*+h\xi$ into the quadratic: linear terms are $O(h)$ and degree-two terms are $O(h^2)$. The Lebesgue number of the subcover and one further uniform refinement give the required certificate. This argument proves existence of a finite certificate for every strict lower threshold. A budgeted solver can return unresolved cubes. For an upper threshold greater than $d$, rational projective coordinates and rational translations approximate an attaining pose with the required strict clearance by continuity. No assumption about equality at the threshold enters either assertion.

## Finite spatial changes on both surfaces

For affine Cartesian displacement columns at the two configurations write $e_i=\delta y_i-R(q)\delta x_i^{(p)}$. For every individual quaternion,
$$\operatorname{Var}_w(z+e)=\operatorname{Var}_w(z)+2\sum_iw_i(z_i-\bar z)\cdot(e_i-\bar e)+\operatorname{Var}_w(e).$$
Drop the last, nonnegative term. The remaining expression multiplied by $|q|^2$ is again quadratic in $q$ and affine in the displacement coefficients. Indeed the terms involving both rotated factors simplify using $R^T R=I$ and every remaining term has at most one rotation factor. Equivalently take the first variations
$$\delta S=2\sum_i w_i(a_i\cdot\delta a_i+b_i\cdot\delta b_i),\qquad
\delta C=\sum_iw_i(\delta a_i b_i^T+a_i\delta b_i^T).$$
The new lower polynomial has matrix $(S+\delta S-s^2)I_4-2K(C+\delta C)$. Each of its 27 Bernstein coefficients on a specified cell is an affine scalar function of the true shape increments. Keeping all these coefficients nonnegative on the covering cells therefore gives a convex, finite-step sufficient region for amplitude at least $s$. If the reference diameter budget also varies, use a fixed genuine upper bound for it or treat the quadratic threshold in a separate convex constraint. The same field and coefficients must determine both the old and new material positions. Nonlinear changes need their own remainder bound or a fresh evaluation.

A cell may use weights chosen by any method. Positive coefficients on all cells are what certify the resulting step. Sampled subfamilies of constraints can supply search directions, with the missing cells still requiring a check for a full lower certificate. Selecting witnesses over all retained labels frees the geometry from any one originally selected tip pair.

Finally, suppose $|x_i-X_i|\le e_0$ and $|y_i-Y_i|\le e_1$ at the labels used by a completed cover. Every rigid residual changes by at most $e_0+e_1$. A certified lower bound $s$ on the numerical positions gives $s-e_0-e_1$ on the corresponding physical positions. It suffices to enclose the union of the finitely many supports actually used by the cover. An upper bound for the finite sample alone still permits a larger amplitude elsewhere on the surface. Image discrepancy without material labels is a separate condition.
