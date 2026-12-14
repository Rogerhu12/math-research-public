# R4231. Cancelling the mixed differential of the two heights on the whole oscillating arc

Use R4131 on arc 36, or R4047 alone on the R3524 initial sphere. Use the same finite list convention, with the same initial difference averaging as in R3840 chosen in advance. Write $G=g_X$ on the R3524 reference, $Y$ for the pressure carrier on 36, $K_X,K_Y$ for their second forms and $N$ for the normal of $Y$. Use physical units and write $D=s+f$ for the slow and fast heights, $H$ for the common initial height (zero in the second case), $V$ for the combined material field. Put
$$
 Q=g_Y-G-\mathcal L_VG-2D K_Y+2H K_X+df\otimes df,\qquad
 m=10^9\sup\|Q\|_G .
$$
The supremum is over the entire arc and material sphere at the actual phase. The following new physical parametrization has true price $P$ in ppb satisfying
$$
 |P-m|<
 \begin{cases}
 .0093+.0000074m &\text{for R4131},\\
 .00107+.0000074m &\text{for R4047 alone}.
 \end{cases}
$$
In particular no product of the two height differentials needs to be charged in $Q$.

### Realization

On the fixed chart set $W=f\,\operatorname{grad}_G s$ and choose a sufficiently close smooth spatial approximation $W_*$ in $C^1$, continuously in time. Both factors defining $W$ vary continuously in spatial $C^1$. Convolve $W$ with a fixed small radial mollifier after reflection. Keep the exact zero neighborhoods of the material mirrors and the outer boundary by taking the radius smaller than half the support collars of $f$. This also keeps $W_*=0$ at every clock where $f$ vanishes identically. Use
$$
 T=I+V+W_*,\qquad
 F=(Y+\overline{DN})\circ T^{-1},
$$
where the bar is R3840's difference average. On the rest of the sphere take $T=I$. In the R4131 case the two ends match R3948's graph convention with the endpoint fields of R4131. In particular one may use R4131's two stationary ramps in the graph convention to attach the unmodified pressure carriers. In the R4047 case both ends are unmodified. The ramp prices are separate from $P$.

Use the following upward bounds, from R4047 (including SLOW_ENVELOPE and FAST_ENVELOPE in [49223695109](https://github.com/Rogerhu12/math-research-public/actions/runs/49223695109)) and R4131.
$$
 \begin{aligned}
 |f|&<2.121\cdot10^{-9}, &|df|&<.00005623,\\
 |D|&<3.35\cdot10^{-9}, & |dD|&<.00005641,\\
 |ds|&<2.141\cdot10^{-7}, & |D^2s|&<.0000741,\\
 |V|&<2.153\cdot10^{-10}, & |DV|&<1.605\cdot10^{-8}.
 \end{aligned}
$$
For R4047 alone take $7.264\cdot10^{-8},.000004906$ for the two slow derivatives. Write $p=|ds|$, $q=|D^2s|$ for the corresponding bounds. Since $|G^{-1}|\le1/.21^2$ and $|DG|\le48$, use
$$
 |W|\le |f|p/.21^2,\qquad
 |DW|\le (|df|p+|f|(q+48p/.21^2))/.21^2.
$$
Hence $|T-I|<b=2.18\cdot10^{-10}$, $|DT-I|<a=1.65\cdot10^{-8}$. This gives a diffeomorphism and continuous dependence in $C^2$. Before composition use the R4131 signed test with zero tangent field. Indeed setting its tangent field to zero changes the proxy differential by at most $3|DV|+8|V|<5.1\cdot10^{-8}$, costing less than $.000002$ against its $.01212$ reserve. The normal estimate and the weak second derivative argument there apply unchanged. For R4047 alone use R4051 in the same way. Thus curvature passes after difference averaging. For global geometry the graph before composition satisfies the same R4131 bounds, and composition preserves its image and reach. The stationary end ramps have only the small endpoint fields and satisfy the same geometric tests by R4187, including at every scalar attenuation. No change to the global initial or final labels of the respective motions is required.

### Price

Before smoothing, replace $W_*$ by $W$ in the linear term. Exactly
$$
 \mathcal L_W G=df\otimes ds+ds\otimes df+2f\operatorname{Hess}_G s.
$$
This follows from metric compatibility, and $|\operatorname{Hess}_G s|\le q+8p/.21$ by the tangent projection of $D^2X$. Consequently the cross term cancels in the comparison to $T^*g_{X+HN_X}$. The residual from the slow square, the initial square and the Hessian is bounded in chart norm by
$$
 \max(p^2,|dH|^2)+2|f|(q+8p/.21),
$$
using opposite signs of the two positive squares. This is below $3.96\cdot10^{-13}$ or $3.80\cdot10^{-14}$ respectively.

Use R3948's pullback estimates with these $a,b$ and the same common $H$. The remaining errors in chart norm are bounded by
$$
 .0000105 b(1+a)^2+6.41\cdot10^{-9}(2a+a^2)
 +9a^2+48b(2a+a^2)+30064 b^2(1+a)^2
 +100\big((3.35\cdot10^{-9})^2+(4\cdot10^{-10})^2(1+a)^2\big)
 <8.1\cdot10^{-15}.
$$
The relative change from $G$ to the pulled initial metric is at most
$$
 [9(2a+a^2)+(48b+6.42\cdot10^{-9})(1+a)^2]/.21^2<.0000073 .
$$
Convert the absolute errors by $10^9/.21^2$ and use both ratio bounds with this relative change. The displayed strict estimates leave room to approximate $W$ in $C^1$ and average the normal graphs, both with arbitrarily small additional price by compactness. The proof compares the proxy only to this realization, without inferring a strict whole-motion improvement from an upper bound.

### Retaining the slow second derivatives

Keep the very same parametrization. In physical units put
$$
 Q'=Q+ds\otimes ds-dH\otimes dH-2 f\operatorname{Hess}_G s,
 \qquad m'=10^9\sup\|Q'\|_G.
$$
For either of the two motions,
$$
 |P-m'|<.000185+.0000074m'.
$$
Indeed the three retained terms are exactly the ones previously charged by the bound involving $p,q$ in the price argument. Thus only $8.1\cdot10^{-15}$ in chart norm remains before smoothing. Divide by $.21^2$ and use the same ratio bounds. A single sufficiently small choice in the preceding finite construction meets both estimates. The correction uses only the constant and first harmonic in the phase. In coordinates the Hessian entry can be evaluated as $\partial_{ij}s-\langle\partial_{ij}X,dX(\operatorname{grad}_G s)\rangle$. No second derivative of the fast oscillation is used in this price.
