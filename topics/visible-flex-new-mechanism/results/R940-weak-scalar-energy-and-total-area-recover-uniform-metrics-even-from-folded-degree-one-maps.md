# Weak scalar energy and total area recover uniform metrics even from folded degree-one maps

**Proved.** Let $X=Y_0$ and $Y_t$ be smooth connected closed embedded surfaces, with a continuous smooth family of parametrizations and reach at least $R>0$ for all $t$ in a compact interval starting at zero. Write $g$ for the actual initial metric. Use maps
$$
               F_t:X\longrightarrow Y_t,\qquad F_0={\rm id},
$$
continuous jointly and Lipschitz in space at each time. The maps can fold or reverse orientation on parts of the material. Put $e_t=\tfrac12|dF_t|_g^2$ using the Hilbert-Schmidt norm. The following scalar tests suffice, uniformly in $t$:
$$
\begin{split}
 |Y_t|&\ge |X|-\delta ,\\
 \int_X f(e_t-1)\,dA &\le \delta\big(\|f\|_\infty+{\rm Lip}_g f\big)
                                  \quad(f\ge0).                    \tag{1}
\end{split}
$$
Vertical bars on a surface denote its area. For sufficiently small $\delta>0$ there are smooth embeddings $G_t$ continuous in the smooth topology with
$$
\begin{split}
 G_0={\rm id},\qquad G_t(X)&=Y_t,\\
 (1-C\delta^{1/3})g&\le G_t^*e_{\rm Eucl}\le (1+C\delta^{1/3})g,\\
                     \|G_t-F_t\|_{L^2(X)}&\le C\delta^{1/3}.         \tag{2}
\end{split}
$$
If the input maps are also embeddings, the last estimate holds in the **supremum** norm. The constants can be taken to depend only on $R$ and an upper bound for $|X|$.

There is also a finite spatial version. Partition $X$ into measurable cells of intrinsic diameter at most $h$. Retain the total area test and replace the second test of (1) by
$$
                 \sum_B\left(\int_B(e_t-1)\,dA\right)_+\le\delta.   \tag{3}
$$
Then the same conclusions hold with $\delta^{1/3}$ replaced by $(\delta+h^2)^{1/3}$. The cells may change with time. No test of either principal stretch, of the signed Jacobian in a cell, or of the singular directions is required.

This is related to [integrated stretch and area loss](R940-turning-integrated-strain-into-uniform-strain-on-the-identical-physical-movie.md). The new input only tests a scalar quadratic form against slowly varying functions or integrates it before taking the excess. In particular signed cell errors may cancel within each cell, and vertex fits can be used without a separate injectivity proof for the registration. The actual physical surfaces must still pass the rolling and embedding requirements.

## 1. Local scale and the orientation defect

Suppress $t$. In (1) set $l=\delta^{1/6}$. In (3) use $l=(\delta+h^2)^{1/6}$, so $h\le l^3$. Throughout the proof the constants in $O(\cdot)$ have the stated dependence. The signed Jacobian $J$ satisfies
$$
                    \int_X J=|Y|,\qquad
     e-J\ge0,\qquad \int_X(e-J)\le2\delta\le2l^6.                    \tag{4}
$$
Indeed the oriented degree is one by continuity from the initial inclusion, using the given family of targets. Use the constant function in (1) or add (3). In oriented orthonormal coordinates $e-J$ is twice the square of the absolute value of the complex antilinear coefficient of the differential.

For clarity, the degree integration rule used here and on subdisks below holds also for these Lipschitz maps. For a smooth map it follows by the signed change of variables on regular values. For a disk and an open connected component away from the image of the boundary the integer is the local degree there. Approximate a Lipschitz map uniformly and in $W^{1,2}$ by mollification in a finite collection of charts and projection back to the smooth target. The signed Jacobians converge in $L^1$ by the product estimate. The degree on each compact subset away from the boundary image is preserved under sufficiently close approximation. Test first with smooth area densities supported on such compact subsets and then exhaust the component. This gives the stated rule.

We use tangent graphs on balls of radius any fixed multiple of $l$, for $l$ sufficiently small. Their slopes are $O(l)$, heights $O(l^2)$, and the intrinsic areas of disks of radius comparable with $l$ are comparable with $l^2$. These uniform estimates follow from the rolling balls as in the [local graph and chord estimates](R940-integrated-one-sided-stretch-and-area-loss-control-every-chord-in-both-directions.md). At scale $r\le l$ the corresponding bounds use $r$ in place of $l$. In particular the area of each target is bounded below by a positive constant depending on $R$.

For every tangent disk of radius $r$ with $l^2\le r\le C_0 l$, the energy integral is $O(r^2)$. In (1) use a cutoff equal to one there, supported in a disk of twice the radius and with Lipschitz constant $O(1/r)$, since $\delta/r\le r^2$. In (3) use all the cells touching the disk. Their union is in a disk of comparable radius and the sum of their excesses is at most $\delta$.

Fix a nonzero smooth nonnegative radial kernel $K(|u|^2)$ supported in the open unit disk of the plane, normalized to have integral one. At any $x\in X$ use tangent coordinates $u$ centered at $x$. For $r=l,l/2$, put $f=K(|u|^2/r^2)$, extended by zero outside the chart. Then
$$
                      \left|\int_X f(e-1)\,dA\right|=O(l^4).        \tag{5}
$$
In (1) the upper error is $O(\delta/l)$, and the lower one follows by using $\|f\|_\infty-f$ and $\int_X(e-1)\ge-\delta$. In (3) the sum of the absolute integrated cell errors is at most $3\delta$ by the same global lower bound. Replacing $f$ by one value on each cell costs at most $O(h/l)$ times the energy plus area on the cells meeting its support. This is $O(hl)=O(l^4)$.

## 2. A single target chart captures the local energy

Use the source disk centered at $x$ in the preceding coordinates. Some circle of radius between $6l$ and $7l$ has image length $O(l)$, by the local energy bound, radial integration and Cauchy-Schwarz. Call the disk inside it $\Omega$. The image of its boundary is contained in a target tangent graph disk $V$ of radius $C_1l$ centered at a point $y_0$ of that boundary image. Take the radius large enough for strict containment. The complement of the closed disk in $Y$ is connected.

The degree from $\Omega$ on this complement is zero. A nonzero degree would require energy at least the area of the complement by the degree rule and $e\ge |J|$, contradicting $O(l^2)$. Hence
$$
                       \int_{\Omega\setminus F^{-1}(\bar V)}e
                              \le 2l^6                              \tag{6}
$$
by (4). Thus excursions out of the single chart are permitted. If $F$ is an embedding there are no such excursions, since any point attained in the open complement would have local degree one. The same disk argument for embeddings applies at radius $l^2$ and bounds the diameter of the image of the concentric disk of that radius by $O(l^2)$.

Use the oriented tangent plane at $y_0$ as a complex plane. Write $w$ for the two projected components of $F-y_0$ and $v$ for its normal component in that frame. On the preimage of $\bar V$, replacing source and target orthonormal coordinates by the two tangent projections changes a differential matrix by $O(l^2)$ times its norm in suitable oriented frames. Indeed both graph metrics are identity plus $O(l^2)$, and one can use their positive square roots. On the rest of $\Omega$ the projected derivative has square integral $O(l^6)$ by (6). It follows from (4) and the local energy bound that
$$
 \|\partial_{\bar u} w\|_{L^2(\Omega)}=O(l^3),\qquad
 \|Dv\|_{L^2(\Omega)}=O(l^2),\qquad
 \|v\|_{L^2(\Omega)}=O(l^3).                                        \tag{7}
$$
For the second estimate the normal component on the good chart costs a slope $O(l)$ times $|dF|$. For the third use $|v|\le C l^2$ on the boundary and the zero-boundary Poincaré inequality on $(|v|-Cl^2)_+$. All chart integrals here use plane measure. In (5) replacing $e\,dA$ by $|\partial_u w|^2\,du$ costs $O(l^4)$, by the same estimates and $e_{\rm plane}=|\partial_u w|^2+|\partial_{\bar u}w|^2$.

## 3. Two scalar means determine the center slope

There is a holomorphic function $H$ on $\Omega$ with
$$
                 \|D(w-H)\|_2=O(l^3),\qquad \|w-H\|_2=O(l^4).       \tag{8}
$$
Indeed extend $\partial_{\bar u}w$ by zero to the plane. Act on it by the Fourier multiplier whose symbol is that of $\partial_u$ divided by that of $\partial_{\bar u}$ off zero. The result has the same $L^2$ norm and its $\partial_{\bar u}$ derivative on $\Omega$ is $\partial_u\partial_{\bar u} w$. Subtracting it from $\partial_u w$ gives a holomorphic function in the disk, by the distributional Cauchy-Riemann equation. This last observation also follows by local convolution and the mean value bound on smaller disks. Take a primitive $H$ and choose its additive constant by Poincaré's inequality.

For $r=l,l/2$ define
$$
         M_r=\int_\Omega r^{-2}K(|u|^2/r^2)|H'(u)|^2\,du .
$$
By (5), (7), (8) and $\|Dw\|_2=O(l)$ we have $M_r=1+O(l^2)$. The power series of $H'$ about zero and angular integration express $M_r$ as $|H'(0)|^2$ plus a sum of nonnegative multiples of $r^{2j}$ for $j\ge1$. Thus
$$
  0\le M_l-|H'(0)|^2\le\tfrac43(M_l-M_{l/2}),\qquad
                      |H'(0)|^2=1+O(l^2).                          \tag{9}
$$
The second mean prevents a large slope variance from looking like a correct average metric.

## 4. A single continuous registration

On the actual surface put
$$
 B(x)=
 \frac{\int_X K(|z-x|^2/l^2)F(z)\,dA_z}
      {\int_X K(|z-x|^2/l^2)\,dA_z},
                       \qquad Q(x)=P_Y(B(x)),
$$
where $P_Y$ is nearest projection. In the source tangent chart the normalized weight at $x$ differs from the flat radial weight by $O(l^{-2}l^2)$, and its derivative in a unit tangent direction differs from the derivative of the translated flat weight by $O(l^{-3}l^2)$. For the first assertion use the graph height $O(l^2)$ in the squared distance and the area factor $1+O(l^2)$. For the second, differentiate before changing coordinates, with the chart fixed at the evaluation point. The squared distance derivative uses only the horizontal coordinate $u$ and the differentiated denominator has the same scaled error bound since the leading odd term vanishes.

The mean $B(x)$ lies within $O(l)$ of $y_0$ by the boundary bound and Poincaré as in (7) applied to all components. By (7) its normal height is $O(l^2)$, so it lies within $O(l^2)$ of $Y$. In the tangent projection at $y_0$ its differential equals multiplication by $H'(0)$ up to $O(l^2)$. In detail, subtract the plane mean of $w$ when testing the derivative of the weight difference. The $L^2$ norm of this mean-subtracted function is $O(l^2)$ by Poincaré and the $L^2$ norm of the derivative error is $O(1)$. Using the flat derivative on $w-H$ costs $O(l^{-2}l^4)$, and the flat radial convolution on $H$ reproduces $H$ near zero. The normal differential costs $O(l^{-2}l^3)=O(l)$ by (7). The target normal at $Q(x)$ differs from the one at $y_0$ by $O(l)$. Hence tangent projection of this differential changes its squared lengths by $O(l^2)$. Differentiating nearest projection adds a relative $O_R(l^2)$ since its input is within $O(l^2)$ of the target. Together with (9) these estimates give
$$
                         Q^*e_{\rm Eucl}=g+O(l^2)g .               \tag{10}
$$

The maps $Q_t$ vary continuously in the smooth topology, by the common ambient kernel and the smooth family of target projections. They are local diffeomorphisms by (10). At time zero $Q_0$ is within $O(l^2)$ of the identity by the graph and radial weight estimates, hence is homotopic to the identity by projection of the straight interpolation. The local diffeomorphisms have degree one at all times, so they are diffeomorphisms onto their targets. Put $G_t=Q_t\circ Q_0^{-1}$. This changes positions by at most $O(l^2)$ by (10) and short-chord comparison, and preserves (10).

## 5. Material positions

On a source disk of radius $l$ in the coordinates at $x$, compare the plane projection of $B$ at every point to $H$. A weight centered at a different point of this disk still differs from the corresponding translated flat weight by $O(l^{-2}l^2)$ in the fixed chart. Indeed the difference in graph heights is bounded by $O(l^2)$ throughout the enlarged disk. By the same mean subtraction, (8) and the holomorphic mean value formula, the plane projection of $B-y_0$ differs from $H$ by $O(l^3)$ there. Its normal height is $O(l^2)$ by (7). Thus $\int_{D_l}|B-F|^2=O(l^6)$. A cover by $O(l^{-2})$ such disks exists by taking a maximal separated set and using the local area bound. This proves the $L^2$ estimate in (2) after projection and the initial correction.

For embeddings use the smaller radius $r=l^2$ at $x$. Its image diameter is $O(l^2)$ by Section 2. The flat radial mean of $w$ at this radius differs from $H(0)$ by $O(r^{-1}l^4)=O(l^2)$ by (8). Thus $w(0)$ differs from $H(0)$ by $O(l^2)$. Also $|v(0)|=O(l^2)$ since the larger disk stays in the target chart. The preceding estimates on $B$ at $x$ prove the uniform conclusion.

For degree-one data a marked lower bound can instead use positive area. For instance, at a designated time suppose every rigid alignment leaves a set of material area at least $a>0$ with displacement at least $d$. Then the aligned maximum for $G_t$ is at least $d-C\delta^{1/3}/\sqrt a$ in (1), and likewise with the replacement in (3), by the $L^2$ estimate. This avoids relying on isolated marks in an input that may have very thin excursions. All unmarked and rolling tests apply to the unchanged physical movies.
