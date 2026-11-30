# Two rigid open parts of the returning wall and an exact metric identity in the bending strip

Use the [complete scale-four reference](R938-a-complete-marked-reference-sphere-with-a-large-bending-disk-and-one-frozen-metric.md) and the notation of [the lower turn in normal coordinates](R938-the-whole-lower-return-in-normal-coordinates-at-the-frozen-scale-four-metric.md). The original unbent Cartesian material coordinates are $(u,v,-1+h)$. Denote the **actual initial** unmarked position there by $X_0$. It includes the initial nonzero disk bend $\mu_0=1/512$. Let $F_\mu=(C_\mu(u),v,-1-J_\mu(u))$ and use the positively oriented orthonormal frame $Q_\mu=(T_\mu,e_y,m_\mu)$, with $T_\mu=(C'_\mu,0,-J'_\mu)/\nu_\mu$, $\nu_\mu=\sqrt{(C'_\mu)^2+(J'_\mu)^2}$ and $m_\mu=T_\mu\times e_y$. Let $\kappa_\mu$ denote the derivative of the tangent angle with respect to the material $u$. For a non-unit finite primitive this is angular speed per unit $u$. The construction only requires $\nu_\mu>0$. Write
$$
 (l,b,c)=Q_0^T(X_0-F_0),\qquad 
 X_\mu=F_\mu+Q_\mu(l,b,c)^T,                                    \tag{1}
$$
where the subscript $0$ means the original phase $\mu_0$. The lower hard portion $h=0$ has $(l,b,c)=0$ before its three fixed marks; these marks lie in the left stationary open sector. Formula (1) is used on the entire lower quarter, with a material cutoff in the upper part of the vertical wall. Thus the original upper disk and its registered pose and the complete initial tensor remain available on the same closed sphere.

## The tensor and the two physical open sectors

Set $P=Q_\mu Q_0^T$. Since $Q_\mu^T\partial_uQ_\mu(l,b,c)^T=\kappa_\mu(c,0,-l)^T$ and $F_{\mu,u}=\nu_\mu T_\mu$, differentiation in any material direction gives
$$
 dX_\mu=P\,dX_0 + V\,du,\qquad
 V=(\nu_\mu-\nu_0)T_\mu+(\kappa_\mu-\kappa_0)(cT_\mu-lm_\mu).
                                                                    \tag{2}
$$
The $v$ derivative of $F$ cancels since $P e_y=e_y$. Hence, with $w=dX_0^TP^TV$,
$$
 g_\mu-g_0=w\otimes du+du\otimes w+|V|^2\,du\otimes du.          \tag{3}
$$
In particular the relative error evaluated on a tangent to an equal-$u$ material curve is zero. Formula (3) determines the remaining mixed and transverse components from the same physical position. In each of the two open regions $u<-.1$ and $u>-.1+.34\Theta+1/256$, both generator frames and their relative rotation are constant, and both physical generator speeds are exactly one in the mathematical straight extensions. On each of these regions $X_\mu=P X_0+b_\mu$ for a single spatial translation $b_\mu$. Its three metric components and both principal curvatures agree with those of the initial patch. A pair of labels in the **same** sector also retains its initial chord and sphere tests. Mixed sectors retain separate physical conditions.

Both sectors have positive area through the whole returning quarter because $u=(R+c(y))\cos p$ and $R=1.005$. The same identity holds for the geometric finite model defined by its own stored positive-speed primitive followed by exact straight rays in the respective tangent directions. For stored binary sines and cosines used without exact normalization on the rays, their Euclidean speeds can differ. There the last term in (2) vanishes but the remaining contribution is $(\nu_\mu-\nu_0)T_\mu\,du$; the local derivative error in unit material direction $v$ is exactly $|\nu_\mu-\nu_0|\,|du(v)|$. Those stored constants do not give a strict zero numerical error by the analytic argument. Every tangent and normal in (1) must come from the derivative of the position used there.

For a spatial correction one can multiply its amplitude by $64x^3(1-x)^3$ on the bending interval, with $x=(u+.1)/(.34\Theta+1/256)$ and zero continuation to both rigid sectors. This multiplier is $C^2$ with its value and first two derivatives vanishing at either edge. In the upper part of the wall a second smooth cutoff restores the full spatial freedom, while the upper rigid-pose cutoff vanishes with two derivatives on the lower return. This preserves the two rigid open sectors at all coefficients. A correction in the intervening strip generally changes the metric and normal there.

## The four ordered radius tests for the uncorrected control field

Here the generators use their mathematical profiles. Before adding free control coefficients, (1) equals $F_\mu+h m_\mu+P E$, where $E=X_0-F_0-hm_0$ is exactly the initial correction in the cited normal-coordinate construction. Its length is unchanged under $P$. Therefore both signs with the lower disk as source persist by the squared-margin proof there. Against the translated upper disk $b_z=-t/4$ the distance remains above $.62-.0043>2(.28)$, giving both orders and signs. For the lower disk as target it suffices to check how differentiating $P E$ affects the corrected normal in the earlier estimates.

Outside the bending strip $P$ is constant and the previous derivative bounds apply. Within it $0\le J_0(u)\le(.34\Theta+1/256)\sin(\Theta/512)<.00167$. Using this in the explicit horizontal and vertical formulas for $E$ and their $h$ derivatives in the cited proof gives
$$
 |E|\le(.00311+.046h^2)h,\quad |E_h|\le.00311+.14h^2,\quad |E_u|<.014h .
$$
For example the cubic vertical coefficient is at most $27(.00167)$, its derivative coefficient at most $81(.00167)$; the horizontal cutoff contributes at most $27(.000009)$ and $81(1.012)(.000009)$ respectively. Since $|P_u|=|\kappa_\mu-\kappa_0|\le1/.34$, we obtain $|(P E)_u|<.036h$. The sine of the corrected normal angle in the strip is consequently bounded by $r=.036h+(.00311+.14h^2)W$, with $W=\sin\alpha$ the returning quarter's vertical velocity, $h\le.302$ and $W^2\le\min(1,2h/.30)$. Thus $r<.028$, $Wr/h<.100$, and $r^2/h<.005$. The inward support margin $h/15$ loses at most $|E|+.28(Wr+.501r^2)<.037h$ in this strip. Outside the strip the previous loss $<.058h$ applies.

For the outward returning source, the late-angle support $>.303$ in that proof still loses less than $.016$ in center position: the global position bound is unchanged and the global sine bound remains $.041$. For $W<.58$ use $h<.060$. Across both regions the previous error term can now be taken as $B_0=|E|+.28|n'-n_*|\le .014h+.00126W$. The square-completion loss divided by $h$ is below
$$
 {[(.432(.060)+.00126)\sqrt{2/.30}+.014\sqrt{.060}]^2\over .176}<.032.
$$
The remaining downward losses per unit $h$ are $2B_0<.0032$ and $2(.28)|E|/h<.0021$, against the strictly positive coefficient $>.198$. In particular the same $.15h$ lower squared margin holds, and the separate positive slack for the three marked targets near $h=0$ applies verbatim. The four ordered lower-disk/return tests therefore hold for (1) at $\tau=.28$. The pair estimates of this section concern the uncorrected control field; arbitrary nonzero coefficients on the moving strip and the unspecified upper shoulder require further estimates. No conclusion here bounds the complete sphere's intrinsic error or its global reach.
