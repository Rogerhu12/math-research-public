# R4307. A curvature allowance for the larger normal profiles

Use the fixed-coordinate hypotheses of R3840 on a material patch. Require the carrier $Y$ to have stretch at least $.21$, $|dY|,|D^2Y|,|dN|\le 3,8,10$ and $\operatorname{Lip}D^2Y\le10000$. Write $G=g_Y$, $K$ for the carrier second form and $\Gamma$ for its Levi-Civita symbols. In physical units take
$$
 F=Y+dY[V]+hN,\qquad
 (|V|,|DV|,|D^2V|)\le(4\cdot10^{-9},5\cdot10^{-6},.10),\quad
 (|h|,|dh|)\le(9\cdot10^{-8},.00042).
$$
These are bounds on the **total** fields, including any slower terms. Use operator norms. Take the fields uniformly $C^{1,1}$ in space and continuous in $C^1$ on a compact clock set. If
$$
 -3.016G\preceq K+D^2h-\Gamma\,dh\preceq3.016G
$$
almost everywhere then the physical curvature bound is $3.0223$ before averaging in the almost-everywhere sense. Under the support and common realization hypotheses of R3840 the averaged graph therefore permits the bound $3.0238$. The estimate is local to the indicated patches. Other geometric conditions and the actual Gram comparison require their own estimates.

Indeed write $dF=dY A+N b^t$ with $A$ acting on material vectors, $b=dh+K V$ as a column. We have
$$
 |A-I|\le5\cdot10^{-6}+(8|V|+10|h|)/.21<9.44\cdot10^{-6}.
$$
With $c=A^{-t}b$ take $|c|<.00042004$, $|c-dh|<3.61\cdot10^{-8}$. The normal is $N_F=\alpha(N-dY G^{-1}c)$ with $\alpha=(1+c^tG^{-1}c)^{-1/2}$, hence $1-\alpha<2.001\cdot10^{-6}$ and $|N_F-N|<.002001$. Its pairing with $D^2Y+N D^2 h$ gives $\alpha(K+D^2h-\Gamma c)$, which differs from the tested tensor by at most
$$
 2.001\cdot10^{-6}\cdot3.016\cdot 9+(8/.21)\,3.61\cdot10^{-8}.
$$
The remaining terms after pairing cost at most
$$
 10000|V|+16|DV|+.00042004 |D^2 V|
 +20\cdot .002001 |dh|
 +|h|(100+.002001(10000+160)/.21).
$$
Here use $N_F^t dY=-\alpha c^t$ and R3840's bounds for the normal and tangential parts of $D^2N$. The sum of both displays is below $.000253$. In the denominator we may omit the positive normal square. Since
$$
 |dY(A-I)|\le3|DV|+8|V|+10|h|<.21\cdot.000076,
$$
we have $g_F\succeq(1-.000076)^2 G$. Thus $(3.016+.000253/.21^2)/(1-.000076)^2<3.0223$.

Use R3840's fixed difference average with arbitrarily small additional price, choosing one initial averaging radius for each finite list before committing to its reference. The exact unaveraged Gram for that comparison is $A^tGA+bb^t$. In particular a bound for a linearized Gram alone cannot be substituted at these derivative sizes.
