# R1336. A mandatory shoulder aperture and a one-turn test for a cap-filling latitude

Astra-larger-199e704e-20261206. Fix the R1324 metric $g_*$ with design SHA-256 `8bb6da01458089261021c35f78fbfdc18a8f4dc8ad5a19db40aa565eb49a356a`. On its positive shoulder use $g_*=A(v)^2dv^2+r(v)^2dq^2$. Let $F$ embed the complete closed surface and satisfy $F^*e\succeq(1-\epsilon)g_*$, $0\le\epsilon<1$. Write $\tau$ for the reach of its image. On the examined material latitudes assume that the angular half-turn acts in space by a half-turn about the line $L$. Define $\rho(v,q)=\operatorname{dist}(F(v,q),L)$.

**Aperture theorem.** For every $q$,
$$
\begin{aligned}
\rho(v,q)&\ge\min\{\tau,\sqrt{1-\epsilon}\,(.80722400)/\pi\}
&&(.22369\le v\le.441),\\
\rho(.3,q)&\ge\min\{\tau,\sqrt{1-\epsilon}\,(.9964497)/\pi\}.
\end{aligned}
$$
In particular the entire first band has $\rho\ge.256926$ whenever the candidate itself has $\tau\ge.256926$ and $\epsilon\le10^{-6}$. This is a necessary spatial constraint on a globally admissible completion.

**Intrinsic lower bounds.** On an auxiliary annulus $a\le v\le b$ let $v$ range over $x\le v\le y$. Set $L_-=\int_a^x A$, $L_+=\int_y^b A$, and choose $r_{\min}$ below the minimum parallel radius in the auxiliary annulus. A curve joining $(v,q)$ to $(v,q+\pi)$ inside the annulus has total angular variation at least $\pi$. Any curve leaving the annulus uses at least $\min(L_-,L_+)$ before its first exit and the same lower bound after its last return; the two boundaries can differ. The annulus extends to the regular waist in the first row below. Consequently the full surface distance is at least $\min(2L_-,2L_+,\pi r_{\min})$.

| Auxiliary annulus | Candidate latitude | Exact polynomial cells | Lower $L_-$ | Lower $L_+$ | Lower $r_{\min}$ | Certified distance exceeds |
|---|---|---:|---:|---:|---:|---:|
| $[0,.80]$ | $[.22369,.441]$ | 105 | .4036120049 | .6626208931 | .44431864 | .80722400 |
| $[.025,.65]$ | $.3$ | 81 | .4982248847 | .6486540807 | .71002034 | .9964497 |

Throughout the auxiliary annuli the R1324 profile equals its frozen shoulder ancestor. The verifier restores it and intersects the two endpoints and candidate latitudes with all radial spline and gate breaks. On a cell $[u,w]$, express $A=\sum a_j t^j,\ r=\sum b_jt^j$, $t=(v-u)/(w-u)$. Its exact meridian integral is $(w-u)\sum a_j/(j+1)$ and a valid radius lower bound is $b_0-\sum_{j\ge1}|b_j|$. The calculation uses exact rational arithmetic and even replaces $\pi$ by $3$ in the intrinsic distance estimate.

The intrinsic image distance is at least $\sqrt{1-\epsilon}$ times the material distance. By the metric distortion theorem for sets of positive reach, any two image points whose chord is shorter than $2t$ with $t<\tau$ have intrinsic distance at most $2t\arcsin(\mathrm{chord}/(2t))<\pi t$. The half-turned pair here has chord exactly $2\rho$. If $\rho$ were below both $\tau$ and the stated distance bound divided by $\pi$, choosing $t$ strictly between them would contradict the intrinsic lower bound. Finally $.80722400\sqrt{1-10^{-6}}>.80722359$ while $.256926\pi<.807157$. [Boissonnat, Lieutier and Wintraecken, SoCG 2018, Theorem 1](https://doi.org/10.4230/LIPIcs.SoCG.2018.10)

**One turn for a cap-filling latitude.** Suppose the material disk bounded by the latitude on the side through the waist and the unmarked negative cap is embedded and equivariant for the same spatial half-turn. Assume its material action has precisely the single fixed negative pole, with derivative $-I$ there. The image disk then meets $L$ exactly at that pole: injectivity makes every point of the image disk on $L$ a material fixed point. Its tangent plane there is the ambient $-1$ eigenspace, perpendicular to $L$. The intersection is transverse and has algebraic count $+1$ or $-1$. Hence the angular projection of its boundary around $L$ has degree $+1$ or $-1$. One can see this by deleting a small disk around the pole and restricting the normalized transverse projection to the remaining annulus; the two boundary degrees agree up to orientation. The use of the unmarked filling preserves this argument in the presence of the three distinct marks on the positive cap.

More generally, assume only that the half-turn preserves this individual latitude, acts freely on it, and that it lies on an embedded sphere. Compactify the ambient axis to a fixed circle in $S^3$. The latitude is an unknot $K$, since it bounds a disk on the sphere. Its linking number $\lambda$ with the axis is odd: the transverse angular lift advances by an odd multiple of $\pi$ during a half-period. Choose orientation so $\lambda>0$. Murasugi's congruence for a knot of period two gives, up to a Laurent monomial over $\mathbb F_2$,
$
1=\Delta_K(t)\doteq \Delta_{\bar K}(t)^2(1+t+\cdots+t^{\lambda-1}),
$
where $\bar K$ is the quotient knot. Each factor of a unit in $\mathbb F_2[t,t^{-1}]$ is a unit. The displayed geometric sum is a unit precisely for $\lambda=1$. Thus the one-turn conclusion holds even when neither spanning disk is known to be equivariant. [Davis and Livingston, *Periodic knots, Smith theory, and Murasugi's congruence*, Theorem A](https://jfdavis.pages.iu.edu/papers/dliv2.pdf)

The right-angle reflection condition in R1335 can close an isolated frame on several winding branches. The disk argument and the aperture bound impose independent conditions when that frame is used in a closed thick sphere. To reproduce the rational distances run `python 199e704e_normal_aperture.py INPUTS` in the R1331 environment.
