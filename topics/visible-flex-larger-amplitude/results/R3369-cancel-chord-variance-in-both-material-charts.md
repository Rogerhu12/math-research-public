# R3369. Cancel chord variance by a field in both material charts

Use the R3353 movie up to the following replacement of its left chord, retaining R3341, R3337 and R3345. The true R2698 supremum on the new chord is below .52 ppb. On the whole motion it is below 1.19 ppb, hence strictly smaller than on R3353 by more than .14384813 ppb. The marked decreases, accurate arcs and all prescribed maps and endpoint neighborhoods are retained, as are spatial $C^2$ continuity in time, R3082 amplitude and reach $>.3307$.

**Position.** Let $E_0=L(f)$, $E_1=F(h)$ on the R3301 chord and use
$$
 Y=(1-v)E_0+vE_1+v(1-v)A
$$
without dilation. [Fit](https://github.com/Rogerhu12/math-research-public/actions/runs/49220960151), artifact 16720438793. Take the stored dyadics Z in the W13 field of R3269, setting entry 276 to the exact negative sum of entries 277 to 367 inclusive with indexing from zero, then applying the usual sewing rules. This fixes the mark exactly. Use $G(T)=dT^T dT$, $D=E_1-E_0$, $u=v(1-v)$ and
$$
 C_i=G(E_i+A)-G(E_i)-G(A)-G(D).
$$
The fit uses the midpoint linearization against $G(D)$, projecting to preserve the mark. Both charts enter one system with a shared rim jet. No inference about the interpolated surface is taken from the least squares objective. ZIP, report and array SHA-256

    cb84dab6ca02f289fd58f696adc66c8c9a0e2202d889f42e12a93968630e77ec
    45e68fd099eab9d26992c7c1832536bd259fe4ab8cabdcbf2046de7027ec2a2a
    7c75f127d344858d2cec8810801a5c303162917ebd2cc2f049d7c3e9d5ed3ede

[Whole surface](https://github.com/Rogerhu12/math-research-public/actions/runs/49223695107). Exactly
$$
 G(Y)=(1-v)G(E_0)+vG(E_1)+u\left[(1-v)^2 C_0+v(1-v)(C_0+C_1+G(A))+v^2 C_1\right].
$$
Apply the R3309 integer packing on each of the 1378 shoulder and 909 disk cells to $U=g'$, $G(D),G(A),G(E_i),G(E_i+A)$ individually. For each Bernstein control $H=C_0,(C_0+C_1+G(A))/2,C_1$, test $U\pm mH$ by R3309, retaining the denominator two until final export. Use $5\cdot 10^{-5}$ reserve since the sum of absolute Gram weights is at most $8\cdot 10^9+1$, with $m\le2\cdot10^9$. Over both signs and all cells the final margins exceed $5.27\cdot10^{-5}$ at multipliers at least $2\cdot10^9$. Thus R3301 gives the bound in ppb
$$
 .52(1-v)+.01v+.5\,v(1-v)
$$
throughout. R3361, R3341, R3345 and R3349 give the exterior comparison and R3385 gives the preceding lower witness.

**Geometry.** Use R3301's regular derivative test with the three Chebyshev coefficients in $1-2v$ given by
$$
 E_0+D/2+A/8,\quad -D/2,\quad -A/8.
$$
The regular stretch and signed margins exceed $.21780,.0004876$ on the shoulder and $.81765,.42079$ on the disk. Absolute differentiated coefficient sums bound $uA$ and its regular differential by $1.282\cdot10^{-9}$ and $7.58\cdot10^{-7}$, preserving R3301's support slack via R3157. The additional normal distance is below $.000004$, and the change in position is below $.000000002$. The marked pair follows the unscaled chord exactly.

**An interpolation with the preceding field.** Use $X=(1-v)E_0+vE_1$, the R3353 field $A_0$ and the new field $A_1=A$. Write $X_j=X+uA_j$ for the two undilated positions and $q_j$ for the respective squared dilation factors, with $q_1=1$. Use $(1-s)X_0+sX_1$ with squared dilation $(1-s)q_0+s$. The marked points remain those of the undilated chord before dilation, so the speed comparison of R3353 still holds. In a $g'$-unit direction put $a=dX_0$ and $b=d(X_1-X_0)$. Then $|a|<1.000001$, $|b|\le e=\delta/.22476$ where $\delta$ bounds the regular first derivative change. The R3353 interpolation identity gives a price in ppb at most the linear interpolation of the two peak prices plus
$$
 s(1-s)\left(2(2.000002+e)e+1.000001\cdot10^9e^2\right).
$$

For curvature let $T,H$ be the undilated tangent and Hessian in the common test frame. The first derivative bound $\delta$ also holds for this frame since the disk radius multiplier in the comparison can be retained when bounding the change. Let $\eta$ bound the Hessian difference. With minimum singular value $\sigma>0$ throughout, differentiating $T^T n=0$ and $|n|=1$ for the unit normal gives $|n'|\le\delta/\sigma$ and $|n''|\le 3(\delta/\sigma)^2$. Indeed the tangential part of $n''$ is bounded by $2\delta|n'|/\sigma$ and its normal part has magnitude $|n'|^2$. Thus the signed forms $3.02378T^TT\pm n\cdot H$ lose from their linear interpolation at most
$$
 \frac{s(1-s)}2\left(2(3.02378)\delta^2+2\eta\delta/\sigma+900(\delta/\sigma)^2\right).
$$
Use $\|H\|<300$ and the endpoint singular lower bounds less $\delta$. The mass4 and price4 checks used here and in R3301 give these Hessian bounds on the new path and the old chord. R3353 changes the latter by at most $7\cdot10^{-8}$, so one may also round 900 up to 901. For the new $uA$ the Hessian bound from the same differentiated sums as for its first derivatives is $.007082$, counting the mixed term twice. Take $\delta=7.59\cdot10^{-7},\eta=.00709,\sigma=.217$. These bounds apply in the scaled disk frame as well, using $\max(1,c/a)$ to the relevant order on each noncentral radial interval $[a,b]$ with midpoint $c$. The curvature loss is below $10^{-8}$, leaving positive margins. R2694 support persists by the same first derivative and position bounds.

The length interpolation loss is below $.012s$ ppb. Let $P_0$ be the original full peak in ppb, so $P_0>1.33384813115$ by R3385. The interpolated full peak obeys
$$
 P_s\le\max\{1.19,(1-s)P_0+s(.52+.012)\}<P_0-.14384813s,\qquad 0<s\le1.
$$

Report SHA-256, shoulder then disk

    dae800ec91f1b08203913c924ab7389cfa00ad11d8f9c58476fad593379294a5
    9e041dd0efd80392d7c23a30920f80fd296a7843ac4bc85f8756bb2abd93635a
