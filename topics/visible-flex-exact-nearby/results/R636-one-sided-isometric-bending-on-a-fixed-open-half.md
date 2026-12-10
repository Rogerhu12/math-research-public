# An exact one-sided continuous bending attached to a stationary nonplanar seam

**R636, proved on an annulus.** Use [the fixed-curve construction and its slope equations](R635-exact-continuous-isometric-annuli-with-a-pinned-nonplanar-circle.md). Let $\gamma(s)$, $T,N,B$, $k$ and $z=\tfrac12\int k$ be the embedded closed curve and signed torsion-one frame of the preceding seam construction, with arclength period $L$. For every integer $m\ge2$ there is one fixed smooth embedded reference annulus about $\gamma$ and a one-parameter family of exact isometric embeddings of a common smaller annulus. One entire half of the annulus, including its open set and the seam, is stationary. The full frame and second fundamental form on the seam are unchanged. On the other side the first freely varying term in an asymptotic direction has order $v^m$. The family is continuous in $C^2$ and can be made $C^{m+1}$ across the seam. No joining of its other boundary to a closed surface is claimed.

## Design of a single actual reference

Fix $a$ with $|a|>\max|z|$, and put $H=1/(a+z)$, $H_0=H(0)$. This time the reference itself has transverse normal curvature $H$ on the seam. The value $P(s)$ of the first normal derivative of this curvature can be any prescribed smooth periodic function. For a realization begin with $\gamma+vN+v^2HB/2$, take its Fermi coordinates and measure that derivative. Add a cubic normal term $v^3 b(s)B/6$ with the difference as $b$. Through order two the two positions coincide, their third difference is purely normal, their metric jets through order two agree, and the induced third position difference in Fermi coordinates has the same normal component $b$. This supplies $P$ without changing $H$. Such a realized reference is embedded and negatively curved on a sufficiently narrow collar of the compact curve.

Write $l,M,n$ for its second-form coefficients in $g=dv^2+A^2ds^2$ and $G=KA^2$. They take the values $0,1,H$ on the seam. Since $H'=-kH^2/2$, the first derivative of Gauss gives $G_v=-2k$, precisely as in the ruled calculation. Thus $A(0)=1,A_v=-k,A_{vv}=1,A_{vvv}=3k$, and $K_v=-4k$ there. Define the periodic function $U(s)$ by
$$
 U=P'+\tfrac32 kHP-k'H+\tfrac14 k'H^3-\tfrac12(5k^2+1)H^2 .
$$
Twice differentiating Gauss as in the preceding calculation gives $G_{vv}=2-6k^2-2U$. This definition imposes no zero-mean condition on $U$.

For the two true slopes of this reference use $x_*=-l/(M+A\sqrt{-K})$, $y_*=-(M+A\sqrt{-K})/n$. If $x_*=w_1v+w_2v^2+O(v^3)$, the same first two Codazzi derivatives give $w_1=-H'/H$ and
$$
 4c/H_0=\overline{-(3k^2+1)+k^2H^2/4+kP/H},\qquad
 c=\overline{w_2 H_0/H}.
$$
Here the bar is the average over one period. This is the second return coefficient divided by the period. Since $k/H$ is not identically zero, adding any constant multiple of $k/H$ to $P$ moves $c$ through all real values. Make the single fixed choice
$$
                c=-H_0/[2(m+2)(m+3)] .
$$
The adapted coordinate $r=vH/H_0+\beta(s)(vH/H_0)^2$, with $\beta'=c-w_2H_0/H$, again gives true reference speeds $cr^2+O(r^3)$ and $b_0+O(r)$, $b_0=-2/H_0$.

## Two averages for an arbitrary cubic normal correction

Use the same exact slope system and the errors $\eta=y-y_*$, $\chi=(x-x_*)/r$ as in R635. Its three first coefficients now are
$$
 A_1=-H_0k^2-2H_0U/H^2,\quad
 B_1=(6k+H')/H-2P/H^2,\quad D_1=kHH_0/4 .
$$
Indeed $\partial_v\lambda_v=-1+k^2+U/2$, where $\lambda_i=\tfrac12\partial_i\log\sqrt{-K}$, and the calculation of the other two coefficients does not involve $G_{vv}$. For direct verification set $\alpha=r_v|_0=H/H_0,\ w_1=x_{*,v}|_0=kH/2,\ y_0=-2/H$. In the geometric source from the exact slope equations,
$$
 F_y=D+\lambda_s+x(B-\lambda_v)+2y(B+\lambda_v).
$$
The identity $(KA^2)_{vv}|_0=2-6k^2-2U$ gives $\partial_v\lambda_v|_0=-1+k^2+U/2$. Together with $\partial_vD=-k'$, $\partial_v\lambda_s=k'$, and $\partial_vB=1-k^2$ on the seam, this gives $A_1=(-2kw_1+y_0 U)/\alpha$. Subtracting the fast equation of the actual slopes gives $B_1=F_x(0,y_0)-y_{*,v}|_0=-2ky_0-y_{*,v}|_0$. Differentiate $y_*=-(M+A\sqrt{-K})/n$ to get the displayed expression. For the slow equation $F_x(y_0,0)=0$; the change of its transport speed gives $D_1=-w_1/b_0$.


Integration by parts, using $(1/H)'=k/2$ and $H'=-kH^2/2$, gives
$$
 \overline{U/H^2}
  =\tfrac12\overline{kP/H}-2\overline{k^2}
    -\tfrac12+\tfrac18\overline{k^2H^2}.
$$
Substitution of the chosen real $c$ or, in fact, its value for any $P$, yields
$$
                 \overline{A_1}=-4c,\qquad
                 \overline{B_1D_1}=-2c-H_0/2 .
$$
Thus changing the station-independent term of $\eta_j$ by $d$ and that of $\chi_j$ by $D_1d/(j+1)$ changes the fast station average one order later by $d I(j)$, with
$$
 I(j)=cj-\overline{A_1}-{\overline{B_1D_1}\over j+1}
 = {c(j+2)(j+3)+H_0/2\over j+1}
 = c\,{(j-m)(j+m+5)\over j+1}.
$$
The calculation uses exactly the same reference ray for both averaged couplings.

## A free mode that preserves the complete seam data

Work on $r>0$. The reference solves the full slope equations identically. Set all correction coefficients below order $m$ to zero. In degree $m$ the fast equation says $\partial_s\eta_m=0$, and the slow equation gives $(m+1)\chi_m=D_1\eta_m$. Choose $\eta_m=d$, with $d$ any parameter in a small fixed interval containing zero. The average compatibility one order later holds for every $d$ since $I(m)=0$. No quadratic term depending on $d$ enters that average: in the fast equation each occurrence of two order-$m$ corrections costs at least $r^{2m}$, and $2m>m+1$. The fast speed change is $r_v r\chi=O(r^{m+1})$ and multiplies an error derivative $O(r^{m-1})$.

For $j>m$, integrate the known mean-zero station derivative of $\eta_j$, eliminate $\chi_j$ from the slow equation, and choose the additive constant by the nonzero scalar $I(j)$ to kill the next fast average. Indeed use the fast equation before division by the speed and the slow equation multiplied by $r$ after division by $b$, with the unknowns $(\eta,\chi)$ of R635. At order $j$ the derivative $\partial_s\eta_j$ is determined by lower orders only, since the fast transport speed has order two and the fast linear source has order one. In the slow equation $r\partial_s\chi$ has no coefficient from $\chi_j$; thus this equation is algebraic at the new order, with coefficient $j+1$. At fast order $j+1$ the change in $r_vr\chi$ multiplies the derivative of the error and contributes no new coefficient, since all errors start at order at least two. These facts give exactly the displayed scalar compatibility for the free constant. Every coefficient is smooth in $d$. For $d=0$ all corrections are zero. A Borel extension with common cutoffs on the parameter interval leaves smooth profiles with flat residuals. The estimates for the two real characteristics in the last three sections of R635 apply with the actual fixed $c$ above. Their only required lower bounds are those on $|c|,|b_0|,r_v$ and the nonzero separation of the two slopes. Those hold uniformly after reducing the width. They give the exact nonlinear correction flat at the seam and continuous in $d$ in all spatial norms. In applying those estimates the starred profiles are now the Borel-corrected profiles: their fast speed changes by $O(r^{m+1})$, so its entire quadratic term is still $cr^2$. The reference therefore remains precisely the $d=0$ member.

Use Gauss–Weingarten and the common seam frame to integrate the exact second forms as before. The two slope errors are $O(r^m)$ and $O(r^{m+1})$, with their leading coefficients unchanged by the flat correction. Distinct $d$ change the far slope to this stated order, so they genuinely change the second fundamental form in the moving half. Along the seam the difference of second forms and all its derivatives of orders below $m$ vanish. With the common metric, position and frame there, the position jets then agree through order $m+1$; this follows directly by differentiating the two frame equations and the position equations. Take the original reference identically on $r\le0$. The joined embeddings have the stated $C^{m+1}$ regularity, jointly continuous in $d$ in the $C^2$ topology. The common fixed negative side may be enlarged by any fixed smooth extension of the reference that remains separated from the moving positive side. Uniform embeddedness on a small common collar follows from the compact embedded seam, the uniform transversality, and shrinking the parameter interval if needed. An ambient rigid motion fixing the negative open patch pointwise and preserving its entire oriented frame cannot change the varying second form. The unclosed positive-side boundary remains an explicit outstanding interface.
