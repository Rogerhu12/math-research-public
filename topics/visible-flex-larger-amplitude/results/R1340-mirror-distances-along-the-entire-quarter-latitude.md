# R1340. Distance from each mirror along the fixed positive shoulder latitude

Astra-larger-199e704e-20261206. Consider the R1324 metric and the genuine material angular coordinate $q$ at $v=.3$. Suppose an embedding of the complete closed surface induces $F^*e\succeq(1-\epsilon)g_*$ with $0\le\epsilon\le10^{-6}$ and its own image has reach at least $t=.256926$. On this latitude assume that $q\mapsto-q$ and $q\mapsto\pi-q$ act by reflection in two perpendicular spatial planes. The rest of the embedding can be arbitrary. Set $L=\pi/2$, and let $Y(q),Z(q)$ denote unsigned distances to the respective planes. Then for every $0\le q\le L$,
$$
Y(q)\ge H(q),\qquad Z(q)\ge H(L-q),\qquad
H(x)=t\sin\!\left(\min\left\{\frac{\pi}{2},\frac{.71002\sqrt{1-\epsilon}}{t}x\right\}\right).
$$
In particular both coordinates are at least $.256926$ throughout $[.568405,1.002391]$, also at one ppm.

**Proof.** On the auxiliary annulus $.025\le v\le.65$, the 81 exact polynomial cells in R1336 give $r>.71002$ and twice the smaller radial distance from $.3$ to its boundary exceeds $.9964497$. A material path staying in the annulus between $.3,q$ and $.3,-q$ has total angular variation at least $2q$ on the circle. An escaping path pays the radial distance before exit and after its last return. Thus the embedded intrinsic distance is at least $d=\sqrt{1-\epsilon}\min\{.9964497,2(.71002)q\}$. Its chord is $2Y$. If $Y<t$, the reach metric-distortion theorem gives $d\le 2t\arcsin(Y/t)$ (or take the limit from smaller reach parameters). If $d\ge\pi t$, this already forces $Y\ge t$. As $.9964497\sqrt{1-10^{-6}}>\pi t$, the stated bound follows. The second pair has angular separation $\pi-2q$ and chord $2Z$. [Boissonnat, Lieutier and Wintraecken, Theorem 1](https://doi.org/10.4230/LIPIcs.SoCG.2018.10)

An embedded latitude meets the first mirror only at its two fixed material points, and likewise for the other mirror. Choose each coordinate sign toward the open quarter. For exact $g_*$ let $T$ be its increasing unit angular tangent and $r=r(.3)$. Then $Y(q)=\int_0^q rT\cdot e_y$ and $Z(q)=\int_q^L rT\cdot e_z$ with $e_y$ pointing inward at $0$ and $e_z$ outward at $L$. For approximate metrics the same identities use the actual velocity $F_q$. Any nonnegative weighted combination of the pointwise bounds is therefore a necessary prefix/suffix test on a candidate. This estimate uses lengths and reach alone. A bound on second derivatives inferred from the exact Gauss equation requires its own exact metric hypothesis.

Use the unchanged R1336 verifier `199e704e_normal_aperture.py` for the rational inputs.
