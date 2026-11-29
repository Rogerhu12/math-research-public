# R897. Material charts up to both hard ends and the actual residual equations

Use the exact annulus of R897 on \([u_0,u_1]=[.477,.503]\), the true outer height \(t=.64\), and the material interval \(0\le s\le S=u_1+.25\). The circles at \(s=u_0,u_1\) use the centered-development marks from the paper, with its fixed primitive anchor. The hard entrance uses the actual arclength mark of R888. The outer cut uses its actual world angle. All three choices include their relative angle constant.

## The two complete reference maps

Write \(A+iB=\bar E(\zeta-\lambda E)\), \(L=|w|\), \(q=\Gamma/(2\pi)\), and \(r_c=s\). On the knowable overlapping parts the base height and the continuous material mark at fixed raw angle satisfy
\[
 t=t_0+m\left({\sqrt{s^2-B^2}-A\over L}-c\right),\qquad
 \Phi_c={\gamma+\arcsin(B/s)\over q}.
\]
In particular \(t_s=ms/(L\sqrt{s^2-B^2})\), \(t_{ss}=-mB^2/[L(s^2-B^2)^{3/2}]\). Here \(A,B\) refer only to the developed planar offset and not to the original fixed numbers .788 and .21. Throughout the variable admissible family \(|A+iB|<.0313\). At both edges the undeveloped progress lies strictly between .442 and .925 with a margin that permits a further \(2^{-16}\) in \(s\). Indeed \((.442+c)\max L+.0313<.476\) and \((.925+c)\min L-.0313>.504\). Thus the two formulas and positive angular derivative at fixed \(s\) apply throughout each required edge neighborhood.

On a remaining interval \([a,b]\) use the two endpoint triples \((t_a,p_a,p'_a),(t_b,p_b,p'_b)\). At a hard end the first derivative is 1 and its derivative is 0. At a cone end use the two exact expressions above. Put \(e=2^{-15}\), \(W(y)=1-S_5(y)\) on \([0,1]\), \(W=0\) beyond 1, \(S_5=10y^3-15y^4+6y^5\). Let
\[
 v=k+W((s-a)/e)\,[p_a+p'_a(s-a)-k]+W((b-s)/e)\,[p_b+p'_b(s-b)-k].
\]
Since \(\int_0^1 W=1/2,\ \int_0^1 yW=1/7\), the unique constant \(k(\theta)\) giving \(\int_a^b v=t_b-t_a\) is
\[
 k={t_b-t_a-e(p_a+p_b)/2-e^2(p'_a-p'_b)/7\over b-a-e}.
\]
All these quantities depend on the same raw \(\theta\). In the cone neighborhoods \(L>.578,\ L<1,\ .019<t_s<.036,\ |t_{ss}|<.001\). On the left the real height difference exceeds .62. On the right it exceeds \(.64-(.619995+.02\cdot.925)>.00150\). These bounds exceed the two endpoint integrals with positive margin. The two endpoint lines are positive throughout their windows, and \(k>0\). The supports of the two weights are disjoint. Consequently \(t(s,\theta)=t_a+\int_a^s v\) is strictly increasing on the full interval, with all three boundary values exact as functions of the same angle.

For each cone end \(d\), set \(s_c=d+\epsilon e\int_0^{\epsilon(s-d)/e} W(y)\,dy\), with \(\epsilon\) pointing into the remaining wing. Extend the integral as a constant after \(y=1\). At \(s=d\) this preserves both the first and the second radial derivative of the cone label. Interpolate \(\Phi_c(s_c,\theta)\) and the hard lift by the degree-seven step with zero derivatives through order three at both ends. At fixed \(s\) both lifts have degree one and positive angular derivative, hence their convex interpolation is invertible and preserves the chosen lifts. This constructs \(\theta(s,\phi)\) on the entire material annulus. The map into base coordinates has determinant \(t_s|_\theta\,\theta_\phi|_s>0\); the simultaneous \(\theta_s,t_\theta\) terms cancel. Its common endpoint values, first derivatives and second derivatives agree with the cone on both sides, and match the true hard pose at either remote end. The corrected world on each wing can use all three Cartesian directions and two independent material directions with joint \(64x^3(1-x)^3\). It therefore preserves the six physical interface traces. The two triangular map factors have sufficient positive lower bounds \(1-.035\sum |a_{ij}|(6+2i^2)\) and \(1-.035\sum |b_{ij}||j|\). These follow from \(|(64x^3(1-x)^3)'|<6\) and the Chebyshev and Fourier derivative bounds. Positivity is checked for every signed variation before it is used.

## The spatial derivative of the known sewing data

Let \(\delta V=\delta g\,n_h+\delta g' t_h\), let \(\delta v\) be the first-harmonic translation, and hold the actual material point \((s,\phi)\) fixed. The sphere frame, \(L,\gamma,\Gamma\) are independent of these variations on the plateau. For \(J\) in the paper set \(\delta R_\gamma=-k_g(\delta V\cdot n)iE\) with zero initial value, \(\delta C=\delta R(\Gamma)/(1-e^{i\Gamma})\). Differentiating the centered development gives
\[
 \delta F=\delta v+n(n\cdot\delta V)+J^{-1}(\delta C-\delta R).
\]
In fact the implicit raw-coordinate displacement lies in the tangent plane of the true surface; its planar value cancels \(J\delta V+\delta R-\delta C\). Equivalently let \(\delta w\) be the change in \(A+iB\). Then \(\delta F=\delta v+\delta V-e\operatorname{Re}(\delta w)-T\operatorname{Im}(\delta w)\). For the separate finite Hermite map let \(z=\sqrt{s^2-B^2}\) and use its actual \(F_\phi\) at the same registered point. Holding the raw angle first gives \(\delta\lambda=-\delta A-B\delta B/z,\ \delta\Phi=\delta B/(qz)\). The derivative at fixed material label for this finite map is therefore \(\delta v+\delta V-e(\delta A+B\delta B/z)-F_\phi\delta B/(qz)\). The continuous identity \(F_\phi=q(zT-Be)\) recovers the preceding formula. Both expressions, and their discrepancy, are measured separately at the finite controls. The same scalar controls act at the two different true circles and have the same displacement along each original generator. If \(w=A+iB\), its complete angular derivative has real forcing \((g+g'')b\sin\theta/L\) in addition to the imaginary forcing and \(-i\gamma' w\). The numerical primitive and its second derivative include this real contribution.

## Complete residual and material identity

The two open wings have three independent Gram entries at every physical material label, including their angular averages after freezing. The center has the prescribed tensor \(\operatorname{diag}(1,q^2s^2)\), independent of these shape amplitudes. The outer return keeps the original coaxial material metric. A choice of finite design on the wings is frozen by its complete labelled field, source identity and positive equal-weight angular rule. The intended real target uses the true primitives and implicit maps just specified. The numerical realization records its quadrature, shared periodic Hermite endpoint values and first and second derivatives, both material cut traces, independent whole grids, and the differences from the directed real port values. The same full frozen realization is used at every subsequent level and phase. Full-surface comparisons on the wings remain numerical until uniform errors of these evaluations and of the residual are bounded. The inherited R896 controls, if nonzero, give a separate warm wing by smoothly inserting their actual spatial difference from the canonical seed. Their old operator, spectrum and costs stay in the original complete archive. The reference input has the geometrical guarantees of R896/R897, while newly changed wing geometry requires its own physical checks.
