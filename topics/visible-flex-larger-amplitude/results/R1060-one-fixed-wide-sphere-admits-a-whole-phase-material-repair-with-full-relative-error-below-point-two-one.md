# R1060. On one fixed wide sphere a real reparametrization lowers the whole three-row error below .21

Use the first sphere of R1053 at the single fixed amplitude \(A=.55\), not its second, narrow-annulus variant. Its radius range is \([a,b]=[1.65,4.65]\), \(w=3,\ t=(r-a)/w,\ \gamma=.82\); \(U_x=A\sin^2\pi t,\ U_y=A\gamma\,{\rm sgn}(t-1/2)\sin^2(2\pi t)\). Let
\[
 v(r,s)=U_x\sin s-U_y\cos s,\quad f(r,s)=\sqrt{1+v(r,s)^2},\quad
 I(r,s)=\int_a^r f(x,s)\,dx,\quad L(s)=I(b,s).
\]
The physical polar annulus of that paper has metric \(f^2dr^2+r^2ds^2\) at its initial phase. Its exterior-frame change through phase \(\alpha\in[0,\pi]\) is a rotation by \(Q_\alpha\) with angular label translated by \(-\alpha\). Its old full relative Gram supremum was exactly .3025. Here the initial Cartesian field and its full metric are kept exactly; both endpoint poses, every complete image at every phase and the open pointwise-held grip also stay the same. We change the interior material paths at nonzero phases. This matters because the problem evaluates the metric at the same material point while the held and quotient conditions evaluate whole images.

Put \(E(r)=\int_a^r |U|^2 dx,\ E=E(b),\ c(r)=E(r)/E\). With \(M^2=.3025\), R1053 gives \(|U|^2\le M^2\), and
\[
 E=(9/8)(1+\gamma^2)A^2,\quad .568<E<.570,\quad 0\le c'\le .533.
\]
At every new material point \((r,s)\) and phase \(\alpha\), let \(p=s-\alpha\) and solve
\[
 I(R,p)=I(r,s)+c(r)\,[L(p)-L(s)].                                 \tag{1}
\]
Evaluate the original moving surface at \((R,s)\), with exactly its old common spatial registration. Write \(D=L(p)-L(s)\). Each \(L-w\) lies between \((9/8)\gamma^2 A^2/(1+\sqrt{1+M^2})\) and \((9/16)A^2\): expand \(f-1=v^2/(1+f)\) and use the two energy eigenvalues. Thus \(|D|<.064\). The right side of (1) starts at zero, ends at \(L(p)\), and its radial derivative \(f(r,s)+c'D\) exceeds .965. The left side is strictly increasing from zero to \(L(p)\) and its derivative is at least one. This gives a unique global physical \(R\), \(R_r>0\), and an orientation-preserving diffeomorphism of the whole closed annulus with its angular coordinate unchanged. At \(\alpha=0\) it is exactly the identity.

These are real \(C^2\) material maps, continuously in the strong \(C^2\) topology for all phases. Indeed \(v\) is \(C^{1,1}\) in the radius and smooth in angle with the same radial regularity for the angular derivatives. The primitive \(I\) is at least \(C^2\) jointly, with continuous parameter-dependent derivatives through that order, also at the middle sign change. Both endpoint values \(R=a,b\) are constant in the angle. There \(f=1,\ f_r=f_s=0,\ c'=c''=0\). Differentiating (1) gives \(R_r=1,\ R_{rr}=0\) at both rims. Since \(R\) and \(R_r\) there are angle independent, \(R_s=R_{ss}=R_{rs}=0\). At an endpoint the full material two-jet is therefore the identity two-jet. Extend by the identity chart map across each rigid component. The full time-dependent parametrized sphere is a strongly \(C^2\)-continuous family of closed embeddings, including the fixed open disk.

## Exact matrix in the actual initial frame

Put \(f_0=f(r,s),\ H=1+c'D/f_0,\ P=f(R,p)R_s\). In the orthonormal frame of the genuine initial metric the new metric is exactly
\[
       G=\begin{pmatrix}H^2&H P/r\\H P/r&(R/r)^2+(P/r)^2\end{pmatrix}.    \tag{2}
\]
This follows by pulling back \(f(R,p)^2dR^2+R^2ds^2\); the common ambient registration preserves this expression. Its determinant is \(H^2(R/r)^2>0\). With \(J(r,s)=I(r,s)-c(r)L(s)\), the defining identity and its actual angular derivative imply
\[
 |R-r|\le |J(r,s)-J(r,p)|,\qquad
 P=J_s(r,s)-J_s(r,p)-\int_r^R f_s(x,p)\,dx .                         \tag{3}
\]
The integral in (3) can be signed in either direction. No derivative of a moving extremum or of a chosen maximizing angular label occurs here.

To control the two angularly varying integrals use the physical vector
\[
 B(r)=\int_a^r(U_x^2-U_y^2,\,2U_xU_y)\,dx,\qquad B_c(r)=B(r)-c(r)B(b).
\]
For \(g(z)=\sqrt{1+z}\), write \(f=1+v^2/2+e\). On the whole sphere's annulus
\[
 -M^2 |U|^2/8\le e\le0,\qquad |e_s|\le .062\,|U|^2,\qquad
 |f_s|\le |U|^2/2 .
\]
The first follows by Taylor's inequality. The second uses \(e_s=vv_s(1/f-1)\), \(|vv_s|\le|U|^2/2\), and \((1-1/\sqrt{1+.3025})/2<.062\). The compensated primitive \(\widetilde e=\int_a^r e-c\int_a^b e\) is \((1-c)\int_a^r e-c\int_r^b e\). Nonpositivity gives \(|\widetilde e|\le(M^2/8)c(1-c)E\); without a sign on \(e_s\) one instead gets \(|\widetilde e_s|\le .124 c(1-c)E\). Since \(v^2\) has only a constant and a second angular harmonic, its half has compensated angular amplitude \(|B_c|/4\), and its angular derivative has amplitude \(|B_c|/2\). In particular
\[
 |R-r|\le |B_c|/2+(M^2/4)c(1-c)E,\quad
 |P|\le |B_c|+.248\,c(1-c)E+(M^2/2)|R-r| .                          \tag{4}
\]

We give the constants on the full radius interval. For \(F_j(t)=\int_0^t\sin^4(j\pi x)\,dx\), the first component of \(B_c\) is
\[
 A^2w\,{2\gamma^2\over1+\gamma^2}\,[F_1(t)-F_2(t)] .
\]
Integrating the elementary fourth powers gives \(|F_1-F_2|\le27/(64\pi)\), so this component has absolute value \(<.099\). The cross component of \(B(b)\) vanishes, and the integrand of the cross component of \(B(r)\) has one sign on each half. Its absolute maximum is \(2A^2\gamma w/8<.187\): the integral of \(\sin^2(\pi x)\sin^2(2\pi x)\) on \([0,1/2]\) is \(1/8\). Hence \(|B_c|<.212\). Equations (4) give, everywhere,
\[
                         |R-r|<.117,\qquad |P|<.266 .                 \tag{5}
\]

For \(t\le1/4\), monotonicity gives \(E(r)\le A^2 w[(3/32-1/(4\pi))+\gamma^2(3/32)]<.071\). Moreover \(|B(b)|/E=(1-\gamma^2)/(1+\gamma^2)<.197,\ |B(r)|\le E(r)\). Thus \(|B_c|<.086\). Use \(c(1-c)E\le E(r)<.071\) in (4), obtaining
\[
                         |R-r|<.049,\qquad |P|<.112
                         \quad(1.65\le r\le2.40).                    \tag{6}
\]

## Joint operator bound and an actual positive floor for this word

Since \(|H-1|\le .533(.064)<.03412\), the first diagonal entry of \(G-I\) has absolute value \(<.070\). In the inner region (6) and \(r\ge1.65\) give off-diagonal absolute value \(<.071\) and last diagonal absolute value \(<.066\), using \(2|R-r|/r+[(R-r)^2+P^2]/r^2\). The symmetric matrix norm is then \(<.142\) there. On the entire remaining interval \(r\ge2.40\); (5) gives off-diagonal absolute value \(<.115\), last diagonal absolute value \(<.113\). Thus the complete two-sided relative operator norm there is bounded by the largest eigenvalue of
\[
                \begin{pmatrix}.070&.115\\.115&.113\end{pmatrix},
       \qquad { .183+\sqrt{.043^2+4(.115)^2}\over2}<.21 .
\]
Indeed an arbitrary real vector can be replaced by its entrywise absolute value to majorize either sign of the quadratic form. The exterior and disk are rigid. This proves the claimed strict whole-surface and whole-time bound for all three entries together.

The maximum does not tend to zero under more accurate evaluation of this fixed function. At \((r,s,\alpha)=(m,0,\pi/2)\), \(f_0=1,\ c'=A^2/E>.531\) and
\[
 L(-\pi/2)-L(0)\ge
 { (9/8)A^2\over 1+\sqrt{1+M^2}}-{(9/8)\gamma^2 A^2\over2}>.044 .
\]
The true radial entry there has relative excess \(>(1+.531(.044))^2-1>.047\). More generally any reparametrization restricted to the same angular label at each phase has an unavoidable length comparison: at that angle the ratio of current to initial meridian length must be \(L(-\pi/2)/L(0)\), regardless of its increasing radial parametrization. Its complete relative tolerance is at least \([L(-\pi/2)/L(0)]^2-1>.028\), by the preceding lower and upper bounds on the two lengths. This latter restriction allows arbitrary radial maps; it does not apply to changes in the angular path or to new physical shapes.

All initial and final images here are precisely the corresponding R1053 images; this follows from the proven degree-one global material diffeomorphism, not from vertexwise closeness. Therefore \(D_0<15.70,\ {\rm reach}\ge .54,\ \delta_{\rm hold}>3.18,\ \operatorname{diam}(\text{open pointwise grip})=3.30\), and \(\delta_E>0\) with reflections allowed, all for this same candidate. The improvement from .3025 to below .21 pertains to the same actual initial Cartesian metric. It neither replaces the requested \(10^{-6}\) condition nor supplies a fixed-input sequence meeting it. The remaining shear, angular size and meridian-length limitations in (2)–(6) specify what a further actual angular or spatial correction has to change.

## The initial metric also sets a floor for arbitrary changes of both annular coordinates on these images

This stronger statement concerns reparametrizations that take the corresponding physical annulus onto itself and keep both true rim labels. It allows any smooth simultaneous radius and angle change in the interior, even a Dehn twist. It also applies to a global reparametrization of these images that keeps the original rigid cap maps on both complete complementary regions: a bijection doing so must take their complementary open annulus onto the open annulus. We do not impose this conclusion on a different spatial deformation or on a new whole-surface material map that is allowed to route these curves across the caps.

Use the scalar calibration \(\Phi(r,s)=I(r,s)\) on the original physical annulus, in its true material coordinates *before* the phase pullback. It is a globally single-valued periodic function of \(s\), since its integration variable is radial and \(f\) is angularly periodic. In the actual intrinsic metric \(f^2 dr^2+r^2ds^2\) its dual norm satisfies
\[
 |d\Phi|_g^2=1+I_s^2/r^2,\qquad
 |I_s|\le\tfrac12\int_a^r |U|^2\,dx\le\min\{.15125(r-a),.285\}.
\]
The first of the two last majorants, after division by \(r\), is increasing; the second is decreasing. Their common value at \(r=a+.285/.15125\) is \(<.081\). Hence \(|d\Phi|_g<1.0034\). Integrating \(d\Phi\) along *any* rectifiable curve of the annulus, including one that crosses the angular chart seam or winds any number of times, bounds its endpoint difference by \(1.0034\) times its intrinsic length. Endpoints on the true boundary circles follow directly by continuity.

The material radial curve with \(s=0\) initially has length \(L(0)\le3+(9/16)\gamma^2 A^2<3.115\). At \(\alpha=\pi/2\) the same two prescribed rim labels are the rigid transforms of the original annular positions \((a,-\pi/2),(b,-\pi/2)\). Undoing the common rigid motions does not affect length. At those actual endpoints the difference of \(\Phi\) is \(L(-\pi/2)\ge3+(9/8)A^2/(1+\sqrt{1+M^2})>3.1588\). Every admissible image of our original material curve therefore has length \(>3.1588/1.0034\), even if it slides in angle everywhere between the two rims. If the complete relative error on the given fixed initial metric is at most \(\varepsilon\), the same length is at most \(\sqrt{1+\varepsilon}\,L(0)\). These two inequalities force
\[
            \varepsilon>
             \left({3.1588\over1.0034(3.115)}\right)^2-1>.021 .
\]
This comparison uses a lower bound for *all* paths in the actual annulus, independent of the regularity of a minimizing path. It explains why improvement beyond this floor requires a genuine spatial change or different physical boundary routing on this input. The numerical upper bound .21 above uses genuine full three-row matrices and is unaffected by this sharper lower bound.
