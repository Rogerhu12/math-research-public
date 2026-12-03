# Which two physical time moments a clamped Codazzi potential can restore on the same metric

A returned full angular circle of the [one-potential development](R938-one-frozen-Codazzi-potential-bounds-the-full-physical-shoulder-Gram-and-recovers-its-six-jets.md) contains $F,F_t,H,J$ from that evolution. On a new continuous interpolation of the same stored $F,F_t$, the correct $H,J$ are integrals of the new $F$. They need not recover the other stored traces. The following finite construction realizes all compatible physical time moments while keeping the same marked waist, the same meridian and the same endpoint values and derivatives of $F$.

Let $p>0$ be $C^2$, write $v=p'$, fix one interval $[a,b]$ of length $h$, and write $z=(t-a)/h$. For any one real cosine coefficient $f=F_k$ let $\Delta H_k$ and $\Delta J_k$ be the desired changes on this interval. The continuous physical equations impose
$$
 \Delta H_k=\int_a^b f/p^2\,dt,\qquad
 \Delta J_k=\int_a^b (v/p)f_t\,dt .
$$
For any change $\delta f$ with vanishing endpoint values and first derivatives their variations satisfy
$$
 \delta H_k=\int_a^b \delta f/p^2\,dt,\qquad
 \delta J_k=\int_a^b D\,\delta f/p^2\,dt,\quad D=v^2-pp''.
$$
This is one integration by parts. The combination giving the actual angular second form is $Z_k=J_k-k^2H_k$. Its full change satisfies
$$
 \Delta Z_k=[(v/p)f]_a^b+\int_a^b (D-k^2)f/p^2\,dt .
$$
These equations use physical arclength and apply separately to the mean $k=0$.

For a concrete initial interpolation take the unique cubic with the four endpoint data. If one-sided physical values of $f_{tt}$ are available, the unique quintic matches them as well. In the normalized variable, add $z^2(1-z)^2[(1-z)c_0+zc_1]$ to the cubic. Here $2c_i$ is the difference at endpoint $i$ between the target $h^2f_{tt}$ and the cubic second derivative in $z$. No time differentiability across an intrinsic $p'''$ jump is required of these second-derivative data. The adjacent pieces match $f,f_t$.

Where $L=\kappa+H_{uu}+J>0$, the finite numerical semidiscretization used a fixed angular projection $P$ and
$$
 M=F_u,\quad R=(M^2/p^2-pp'')/L,\quad Q=F_t=PR .
$$
The correct one-sided endpoint force for its quintic, when $p'''$ exists from that side, is
$$
 Q_t=P\!\left[\frac{2M Q_u/p^2-2vM^2/p^3-vp''-pp'''-R L_t}{L}\right],\qquad
 L_t=F_{uu}/p^2+vQ/p .
$$
The $R$ multiplying $L_t$ is evaluated before applying the angular projection. The interpolant uses these physical forces as optional interior data. All subsequent position readings still use the continuous $H,J$ of the chosen interpolant.

## Exact range and the constant-slope degeneracy

Set $\psi=z^3(1-z)^3$, $A=\int_a^b\psi/p^2\,dt>0$, and introduce the probability measure $d\mu=(\psi/p^2)\,dt/A$. Write $\bar D=\int D\,d\mu$. Let $d_H,d_J$ denote the two desired increments minus the increments of the current interpolant. A correction $\delta f=\psi\alpha$ with constant $\alpha=d_H/A$ recovers the first moment. The remaining physical mismatch is $d_J-\bar D d_H$.

If $D$ is constant on this interval, the range of the two variations is exactly the line $\delta J_k=D\,\delta H_k$. A pair of target increments is attainable precisely when $d_J=Dd_H$. In particular on an affine cone $D=v^2$. For a single target physical shape increment the necessary compatibility is instead $d_J-k^2d_H=0$ when $D=k^2$ everywhere. When $\bar D\ne k^2$ the single constant
$$
 \alpha=\frac{d_J-k^2d_H}{A(\bar D-k^2)}
$$
matches $Z_k$. On the negative-to-flat metrics considered here $pp''\ge0$ and $|v|<.21$, so every even nonconstant mode $k\ge2$ has $k^2-\bar D\ge4-.21^2$. This lower bound does not apply to the mean.

If $D$ is nonconstant then some polynomial $r$ has
$\int(D-\bar D)(r-\bar r)\,d\mu\ne0$. To see this, uniformly approximate the continuous function $D$ by polynomials. The corresponding covariances tend to the strictly positive variance of $D$, since the measure has positive density on the interior. With $c$ the nonzero covariance, a correction of the form
$$
 \delta f=\psi\left(\frac{d_H}{A}+
       \frac{d_J-\bar Dd_H}{A c}\,(r-\bar r)\right)
$$
recovers both moments. Its value, first derivative and second derivative vanish at both endpoints. This also supplies a single-shape correction when $\bar D=k^2$ but $D$ varies. The range statement gives existence for exact data. It gives no uniform bound on the size of the correction as the variance of $D$ tends to zero.

The finite implementation compares the centered polynomials $z,z^2,z^3$ by their covariance divided by their standard deviation. It checks the proposed second direction with an independent quadrature and records its scale and the unresolved part of the two moments. When the two directions cannot be resolved it keeps the single shape condition whenever its denominator is resolved, and reports any unresolved mean. All physical moments are integrated again using the actually rounded coefficients. Floating comparisons are diagnostics, including the two-clock rank reading.

Each resulting finite map is defined by the old dyadic endpoint $F,Q$ and a new dyadic polynomial $B(z)$ in $z^2(1-z)^2 B(z)$. All these maps have the old one-sided value and first derivative at every knot *as exact real algebra*. They have different interiors. A fixed-map accuracy study uses the identical stored $B$, and a change of the time representation is a new map on the original fixed metric. No finite recovery of shape moments implies that Gauss vanishes between the stored circles, that the underlying map is embedded, or that it has the required full normal tube.
