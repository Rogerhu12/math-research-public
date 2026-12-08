# A tangent cusp between two saved states and a regular closed alternative

The sixfold tangent waveform with the saved positive coefficients at $h=13/24$ and $14/24$ cannot carry the original strictly positive material curvature through the intervening times. The twenty surfaces and their [measured finite spectral update](../notes/2026-12-08-an-actual-all-time-pair-spectral-step-moves-every-saved-torus-physically-and-releases-both-material-coordinates.md) remain individual physical configurations. The alternative below specifies one smooth continuous family of closed spines and evaluates its registered unit normal circles.

## A signed scalar detects the loss of the curvature clock

Write $a=3(1-h)/10$, $z=4\sqrt{3/10}(1-h)$ and
\[
 W=(-\sin t-3a\sin3t,\ \cos t-3a\cos3t,\ z\cos2t+b\cos6t),\quad T=W/|W|.
\]
The horizontal part has length at least $1-3a>0$. Vanishing $T_t$ requires
\[
 \det(W_{xy},W'_{xy})=1-27a^2+6a\cos4t=0.
\]
For $1/9<a\leq 3/10$ this gives an interior value of $\cos4t$. At such a point impose $W'_{xy}=\lambda W_{xy}$ in the vertical equation $W'_z-\lambda W_z=0$. Substitution of $\cos6t=\cos2t(2\cos4t-1)$ and the horizontal determinant gives precisely
\[
 D(a,b)=3az+b(-81a^2+45a-5)=0 .
\]
The omitted factor is nonzero there. At $a=1/9$ the same vertical test follows directly at $\cos4t=-1$.

At the two saved coefficients, rational evaluation using $5477225575051/10^{13}<\sqrt{3/10}<5477225575052/10^{13}$ gives respectively $D\in(0.2078734067409,0.2078734067411)$ and $D\in(-0.0346859001410,-0.0346859001408)$. The coefficients are the exact stored binary values. These signs persist under any parameter perturbation small enough to retain the respective strict inequalities. Every continuous interpolation of these actual coefficients has an intermediate zero. At this time $\partial_t\det(W_{xy},W'_{xy})=-24a\sin4t\ne0$, so $T_{tt}\ne0$ at the critical point. With positive spherical arclength as clock the two one-sided unit tangents of $T$ are opposite. The material spine with strictly positive prescribed curvature therefore fails to have a continuous second derivative. The check uses the two realized coefficients and does not presume uniqueness of roots in any untested family.

## A continuous regular clock and its actual closed geometry

Set $b=-99h/200$. Below $a=1/9$ the horizontal determinant stays positive. In the remaining interval $3az=40\sqrt{3/10}\,a^2$. If $-81a^2+45a-5\le0$, its contribution to $D$ is nonnegative. Otherwise
\[
 D\ge (40\sqrt{3/10}+40.5)a^2-22.5a+2.5>0
\]
by its negative discriminant. Consequently $|T_t|>0$ everywhere, including both time endpoints. Let $C_h=\int_0^{2\pi}|T_t|\,dt$ and let $\ell_0(s)$ denote the initial cumulative curvature. Use $\int_0^{t(h,s)}|T_t|\,dt=(C_h/C_0)\ell_0(s)$. Its inverse is smooth and gives material arclength speed one for the integrated spine with curvature $(C_h/C_0)\kappa_0(s)$. The quarter-turn $Q$ rotates the horizontal coordinates by $\pi/2$ and flips the vertical coordinate. The integrand on each material quarter is the $Q$ image of the previous one, so $I+Q+Q^2+Q^3=0$ closes the spine at every time. Relative to $Q$, parallel transport over one quarter acts as an orientation-reversing orthogonal map on the original normal plane. Its square is the identity, giving a periodic parallel frame on the whole spine. The frame varies smoothly in time. For unit normal circles the tangent Gram in this frame is $\operatorname{diag}((1-\kappa_h N\cdot C)^2,1)$.

On the $1080$ longitudinal, $12288$ angular-integration and $81$ time layout, for $0\le h\le 0.70$ the largest finite optimal pointwise SPD error is $0.5157065761171$. The marked chord goes from $4$ to $9.97295015365$, giving a material displacement lower bound $2.98647507682$ at the sampled precision. The endpoint diameter estimate is $12.9093260193$ and the image-distance bound computed against the exact initial diameter $66/7$ is $1.74037729536$. The weakest finite focal and remote center-radius screens are $2.19452887538$ and $1.98296881759$. Spatial quadrature errors, global reach between sampled phases, and the continuous registered metric error are still open. On the coarser 384-longitudinal mesh the remote screen was $1.95209979947$ and missed the search cutoff by $0.00090020053$. The full $h=1$ row has larger marked displacement $3.69422843815$ and larger finite center error $0.67133508419$.

[Scientific source](../scripts/r940_test_the_signed_tangent_discriminant_and_build_a_continuous_regular_spine_for_a_whole_unwinding_torus.py). Native run $47969010384$, job $147150011272$, artifact $16126128510$, 16,736,258 bytes, SHA-256 `bbc875c47785a87d8215defe0563e5b524f10fbfcdecc86a76cc6e8dba2f60e9`. It contains the signed audit, both complete time tables, and selected full physical fields with six derivatives/values at each station.
