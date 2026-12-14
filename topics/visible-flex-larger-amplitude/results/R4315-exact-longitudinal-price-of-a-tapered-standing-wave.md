# R4315. Exact longitudinal price of a tapered standing wave

Freeze $K=(a,b,c)$ and $K_0=(a_0,b_0,c_0)$ as upper triples, $cc_0\ne0$. Write $d=b^2-ac$. Use actual lengths in this calculation, with no further rescaling. On a finite interval $I$ take real $C^{1,1}$ functions $f,U$ vanishing with first derivatives at the ends and assume $\int_I f=0$. Put
$$
 F=f/c,\quad D=-d+f'',\quad W=U(x)\cos(\kappa p),\quad
 R=U''-\kappa^2D U,\quad |c|\kappa^2\|U\|_\infty<1.
$$
Use the R4275 implicit substitution $p=bx+cy+cW_p$, $u=W-cW_p^2/2$. The reference and moving heights are $f/c_0$ and $F+u$. The frequency $\kappa$ is positive. Use $E(h)=-2hK+dh\otimes dh$ with the appropriate form. Let there also be a prescribed longitudinal tensor $l(x)\,dx^2$. The following price is exact for the specified family of tangential primitives, for all transverse phases.

Write interval averages with brackets and put
$$
 M=l+(c^{-2}-c_0^{-2})(f')^2+(U')^2+(UU')',\qquad
 H=2|R|/(|c|\kappa^2).
$$
Then the least essential supremum of the corrected leading tensor norm is
$$
 \max\big(\|H\|_\infty,\ \langle H\rangle+|\langle M\rangle|\big).
$$
In particular the longitudinal wave gain in the mean is $\langle(U')^2\rangle$.

Use R4283's primitive with $J=0$ and without its $g$. Add a first-phase primitive with derivatives $((a/c-a_0/c_0)f,2(b/c-b_0/c_0)f)$, chosen zero at the left end. The zero integral makes this zero at the right end too. Finally permit any additional longitudinal tangential component $g(x)$, Lipschitz and zero at the two ends. All these displacements vanish at both ends.

Indeed $W_pW_x-WW_{xp}=0$. The two first-order mixed identities of R4283 hold unchanged, so the remaining entry is longitudinal. For the second wave its contribution before $2g'$ is
$$
 -2D u/c+2W_x^2+2W_{xp}^2/\kappa^2
 +(2/(c\kappa^2)+W)W_{xx}.
$$
This follows by differentiating $v_1$ and using $p_x=(b+cW_{xp})/(1-cW_{pp})$. Substitute $W_{xx}=\kappa^2D W+R\cos(\kappa p)$. With $z=\cos(\kappa p)$ the result is
$$
 2(U')^2+\kappa^2 D U^2 + R\left(U z^2+\frac{2z}{c\kappa^2}\right).
$$
The last polynomial is monotone on $[-1,1]$ since $|c|\kappa^2|U|<1$. Its extrema occur at the ends and both are attained. The midpoint of the whole entry including the first wave, $l$ and $2g'$, is $M+2g'$, and the half-width is $H$. This gives the lower bound by integration. Conversely for the displayed price $P$, choose
$$
 M+2g'=\langle M\rangle (P-H)/(P-\langle H\rangle)
$$
if the denominator is positive, and zero otherwise. The right side has average $\langle M\rangle$ and absolute value at most $P-H$, as required. Here $l$ is assumed bounded. If it is supported away from the boundary and one needs a zero derivative there too, the value is still the infimum by cutting the right side off and correcting its average with arbitrarily small enlargement when $f,U$ have zero collars.

The physical fast second form from R4275 changes only by adding $R\cos(\kappa p)$ to the first diagonal. Indeed $H_{xx}$ in the partial Legendre potential receives just this additive term, leaving the other two physical second derivatives unchanged. This price treats a frozen cylinder. It does not handle transverse taper, variable carrier derivatives or nonlinear realization errors.
