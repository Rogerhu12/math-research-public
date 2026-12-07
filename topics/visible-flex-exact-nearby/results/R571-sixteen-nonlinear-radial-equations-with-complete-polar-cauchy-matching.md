# Sixteen nonlinear material modes, both physical phases and exact full polar Cauchy matching

For each prescribed finite $b_{\rm tar}$ there is a radial metric, an annular scalar and two actual R484 polar caps at which the sixteen material Gauss tests vanish on the whole annulus, both original gauges vanish, and **the entire angular Dirichlet and radial traces match at both caps**. Its negative-band return has $\rho=\alpha_{1693}$ and $b=b_{\rm tar}$. The two polar caps may instead contain genuine open planar grips by the R521 design. At either cut the two scalar jets may be matched through any fixed finite order allowed in the data; four orders suffice with the R497 reference. The complete remaining augmented weak Gauss source can be kept below $1.354\,10^{-8}$. The remaining body rows and the auxiliary coefficient need not vanish. The point differs from the [R568 double lock](R568-sixteen-radial-equations-with-both-physical-phases-prescribed.md).

## Radial momentum at a partially prescribed angular field

Let $P$ denote the orthogonal projection onto the physical cosines $j=0,\ldots,15$ and $P^\perp=I-P$. In the original material clock put $p=v_\tau$, $a=v_\theta$, $k=w^2K$, $u=(\log w)'$,
$$
 W(v,s)=2v-(s^2+a^2)/w^2,\quad
 C(v,s)=(v_{\theta\theta}+us)/w^2-1,\quad
 D(v,s)=-C(v,s)W(v,s)^{-3/2}.
$$
Use the full primitive $G(v,p)=\int_{p_b}^{p}D(v,s)\,ds$, with the fixed R497 reference slope $p_b(\tau,\theta)$. All formulas for the north cut here use the same increasing $\tau$ as the annulus; reverse the genuine outward polar slope at the north when expressing it in this clock. The unknowns in the radial system are the two low vectors $U=Pv$, $Y=PG(v,p)$. Given the prescribed high parts of $v,p$, the implicit derivative of $p_{\rm low}\mapsto Y$ is $PD(v,p)P$. Wherever $D>d_*>0$ this is positive definite on all sixteen modes. It recovers the low slope smoothly.

The raw density is
$$
 w^2FW^{-3/2}= C W^{-3/2}p_\tau+W^{-3/2}\{-C(up+w^2)-w^2(M^2+KW)\},
 \qquad M=(p_\theta-ua)/w^2.
$$
Differentiate $G$ with the two limits retained. Apart from $D(v,p)p_\tau$, its derivative is
$$
 -D(v,p_b)(p_b)_\tau+
 \int_{p_b}^{p}
 \{\partial_\tau D+D_v p+D_a p_\theta+D_{v_{\theta\theta}}p_{\theta\theta}\}(v,s)\,ds .
$$
Here $\partial_\tau$ differentiates the explicit metric at fixed $(v,s,a,v_{\theta\theta})$. These identities express $U_\tau=Pp$, $Y_\tau=P\mathcal L$ with the frozen auxiliary added to $\mathcal L$ with its original sign. The smooth function $\mathcal L$ contains $p_\theta,p_{\theta\theta}$ and the displayed lower-order coefficients, but contains **no derivative in time of the prescribed high slope**. This property holds away from an exact Gauss zero as well and is essential for the construction below.

## A shrinking positive collar at each old cut

Fix the compact ungripped R568 rectangle, first choosing its second-phase shell thickness $\delta>0$ and the finite parameter faces with strict sign. From each cut shoot towards the central seam with its sixteen free low Dirichlet coefficients; the high Dirichlet trace is the original $P^\perp v_b$. Include the two original scalar parameters $(\eta,\kappa)$. Thus the 34 real inputs give the two sets of sixteen seam conditions and the two gauges. Start the momentum of each shot at **the primitive of the full genuine cap slope**, $PG(v,p_c)$. When the prescribed high annular slope is $P^\perp p_b$ this is exactly the old projected primitive condition. Eliminating the two low cut slopes with $PD P$ is a smooth invertible change in the original shooting system. Its derivative in the 34 variables is therefore nonsingular along the entire R568 radial graph. Use either $p_{\rm low}$ or $Y$ to match the two shots at the common central seam; there both shots have identical high field and slope.

Write $t\ge0$ for distance from the cut into the annulus and $\sigma_c=d\tau/dt=\pm1$. Choose a sufficiently smooth one-sided extension $V_c(t,\theta)$ of the true cap jet in the *annular* direction. For matching through order $k$, its Taylor polynomial in this direction through degree $k$ suffices. The coefficients come from the smooth genuine cap; they depend smoothly on the Dirichlet parameters in a fixed finite-dimensional compact set. In the gripped design the cap is unchanged as a positive elliptic equation near the old cut; the higher fixed-order outer estimates and the bounded scalar trace coordinate of R521 give the required smooth spatial jets and their continuous first parameter differentials. Alternatively, on that collar use a finite-order linear extension of the solution restricted to its inner neighborhood. No elliptic Cauchy evolution with arbitrary rough data is used. Choose a fixed smooth cutoff $\chi$ equal to one near zero and zero near one. Set
$$
 v_{\rm high}=P^\perp v_b+
   \chi(t/\epsilon)P^\perp(V_c-v_b)
 \qquad (0\le t\le\epsilon).
$$
Outside the two collars use exactly the old prescribed high part. The bracket vanishes at $t=0$ as a function of angle and of the free parameters. Consequently the new high slope and any fixed number of its angular derivatives are bounded uniformly in $\epsilon$; the same is true after one derivative in the shooting parameters. Its time derivative may be large. At $t=0$ itself the high slope is exactly $P^\perp p_c$. By positivity of the low mass and its initial primitive, the full initial slope then equals $p_c$.

Here the intermediate high slopes stay in a common positive-mass chart. For example choose $\chi$ with $0\le\chi\le1$ and $|\chi'|\le4$. At a reference solution the mismatch of the entire annular and cap slopes divided by $w_c^2$ has analytic Wiener norm below $1.372\,10^{-8}$ south and $6.372\,10^{-9}$ north, by the [R567 cap estimate](../notes/2026-12-07-e68bc6c3-R567-whole-remaining-source.md) and the strict uniform transfer in R568. Hence the high change divided by $w_c^2$ is at most five times this bound plus $O(\epsilon)$. At fixed starting primitive and trace, continue the high slope linearly. On a preliminary $|\Delta p|<.001w_c^2$ ball one has $.05<D<.5$ from the R568 polar bounds, $W>4.4$ and the displayed cut formula; both inequalities have room under this change. Differentiating the compressed mass inversion gives an angular $L^2$ cost at most ten times the high-slope increment, hence a pointwise low cost at most $10\sqrt{31}$ times it. This closes the preliminary ball strictly. The same argument works on a small fixed neighborhood of the compact surface. All finite angular derivatives needed by the momentum system are bounded; no derivative of $\chi'(t/\epsilon)$ enters it. On the two collars its time evolution and first variational evolution in the new state coordinates therefore give bounded $O(\epsilon)$ changes from the respective initial $(U,Y)$, uniformly on these neighborhoods. At the inner edge the prescribed high data are again the original ones. Ordinary continuous and variational dependence over the remaining fixed meridian gives $C^1$ convergence of the entire 34-row shooting map to the older map.

The compact implicit-function argument of R568 now gives the new radial graph. On its fixed negative root collars the solved fields and their needed differentiated jets converge by the original smooth ODE, since the new layers are entirely positive and disjoint from its controls. Thus the alignment and subtraction argument for $b$ and the continuous foot comparison carry over. The opposite signs of the two phase rows on the four faces persist, and their planar degree supplies the stated common lock. The strict phase-level argument of R568 likewise persists by the variational ODE at fixed $\delta$. With grips first select a sufficiently small R521 cap design as in R568 and then take $\epsilon$ sufficiently small for that fixed compact family.

At a cut the Dirichlet data and the whole radial slope now agree. To see higher jet matching, $P^\perp$ of each chosen jet agrees by construction. Subtract the projected body equation at the cut from the projected equation of the true cap. The auxiliary is supported away from both cuts. Once the jets through first order agree, the only second-order discrepancy is a low radial acceleration multiplied by $PD P$, which is invertible. Differentiate this argument successively in time to match the remaining prescribed orders. Each step uses only the one-sided smooth germs at that cut. For example $k=4$ gives a $C^4$ scalar seam; merely modifying the first derivative by a fixed cutoff does not establish this higher-order conclusion.

## The complete raw weak source after shrinking

The cap has zero intrinsic residual and the new exterior primitive vanishes at the cuts. To compare to the older complete weak row, integrate the full, unprojected identity above against a material $H^1$ test. The boundary contribution from $-\partial_\tau G$ cancels the old primitive endpoint term leaving the correct trace of $G(v,p_c)$, with the oriented sign at each end. Values and genuine cap maps converge at the original cuts. On either shrinking collar $G$ and $\mathcal L$ stay bounded in full angular $L^2$ independently of $\epsilon$ by the preceding slope, angular-derivative and trace bounds. Their pairing against the test and its meridional derivative is $O(\sqrt\epsilon)$. Elsewhere the radial graphs converge in the original strong local norms, and the corresponding raw densities converge. The same argument applies uniformly relative to the old compact graph, also along any sequence of selected phase zeros. The old bound below the printed $1.354\,10^{-8}$ is strict, proving the complete norm claim. No bound on $\sup |v_{\tau\tau}|$ uniform in this shrinking construction follows: the actual first-jet mismatch is fixed while the transition width tends to zero. The earlier same-field high cutoff, curvature and nonlinear-radius prices do not transfer from this argument alone.

## A fixed-width comparison

At physical width $2^{-15}$ the two complete polar two-jets can instead be matched at the original double-lock input with a full weak load increment below $6.816\,10^{-15}$ and added radial Hessian below $.002435$. That particular width has an explicitly priced comparison field. [Fixed-width collar](../notes/2026-12-07-e68bc6c3-R571-fixed-width-two-jet-collar.md)
