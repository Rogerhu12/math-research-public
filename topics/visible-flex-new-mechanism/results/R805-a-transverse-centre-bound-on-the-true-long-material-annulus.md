# R805. The mixed Gram entry bounds a common transverse centre on the actual long annulus

This is a restriction on the five added physical columns in R802 on the R743/R750 source. It holds in the presence of arbitrarily many half-turn-equivariant position columns, including the three R802 registered columns. It gives an obstruction to paying the R798 energy requirement with a common moving centre alone. The original annulus problem permits additional moving angular shapes.

## Actual source paths

Write \(\sigma\) for clockwise material arclength, \(P=4+2L_U\) for the material perimeter, and \(J=\operatorname{diag}(1,-1,-1)\) for the half turn. Work on the right annulus. At every phase \(\lambda\) the two hard sheets have transverse coordinates \(C_\lambda(v)\pm .20e_Z\). Their tangent on \(|v|\le .20\) is \(e_Y\): the earliest basal angle begins at \(|v|=.205\), the incremental one at .206. The basal cutoff \(w\) vanishes on the same interval, since its earliest support begins at .2055. At the original material labels \(v=\pm .20\) on both sheets, the four prescribed positions at \(\ell_0=.050\), the start of the long S, therefore project to the vertices of a square of side .40 about \(C_\lambda(0)\). This statement uses the actual given \(w=0\) cylindrical sleeve up to \(\ell_0\). In the finite family the masked Cartesian controls, Darboux lift, registration and centre all vanish there. If only the outer collar is prescribed, the same four positions are available at \(\ell_0=0\).

Take \(\ell_* = .150\). From \(\ell_0\) to \(\ell_*\) follow each of the four original constant-\(\sigma\) material lines. For these labels the extra basal normal offset vanishes at every \(\ell\), and the meridian has unit speed, so the length in the source metric of each path is exactly \(\ell_*-\ell_0\). Suppose the pointwise metric defect of the entire intervening annulus obeys
\[
 \left\|g_0^{-1/2}(dF^{T}dF-g_0)g_0^{-1/2}\right\|_{\mathrm{op}}\le\eta .
\]
Every projected endpoint moves by at most \((\ell_*-\ell_0)\sqrt{1+\eta}\) along every fixed unit direction. Taking the two square vertices attaining the original maximum and minimum yields, for every unit vector \(a=(0,a_Y,a_Z)\), the full material circle width
\[
 W_a(\ell_*)\ \ge\ .40(|a_Y|+|a_Z|)-2(\ell_*-\ell_0)\sqrt{1+\eta}.
 \tag{1}
\]
At \(0\le\eta\le10^{-6}\) this exceeds .19999 for the actual sleeve and .09999 if only the outer collar is used. The bound follows the same four material paths in each phase and does not assume any sign, planarity, convexity or curvature of the observed intermediate circle.

At \(\ell_*\) the basal normal offset vanishes for all labels. The exact source chart is
\[
 X_0=(x(\ell),\gamma_0(\sigma)-u(\ell)N_0(\sigma)),\qquad
 g_0=d\ell^2+h^2d\sigma^2,\qquad h=1+k_0u>0 .
\]
Here \(T_\sigma=k_0N_0\) and \(N_{0,\sigma}=-k_0T\). The two main sheets have zero net signed turn and each U turns exactly \(-\pi\), so the true circle length is \(H=P-2\pi u(\ell_*)\). Since \(u(.050)=0\) and \(|u'|\le1\), \(|u(\ell_*)|\le.100\). To bound the actual U length, let \(S\) be the symmetric normalized turn used in its definition. It satisfies \(S(1/2)=1/2\) and \(0\le S'\le1/.998\). On \([.25,.75]\), \(S\in[.5-.25/.998,.5+.25/.998]\), so \(\sin(\pi S)>.70\). Thus \(L_U=.4/\int_0^1\sin(\pi S)\,dt<.4/.35\), and
\[
 H/2=2+L_U-\pi u(\ell_*)<3.46 .
 \tag{2}
\]

## Common-centre obstruction

Let \(G\) be any position which is half-turn-equivariant about the actual fixed transverse phase centre \(O_\lambda\), and set \(F=G+c(\ell)\), \(c\) transverse, with the given hard positions above. Translate the angular origin to \(O_\lambda\). In common coordinates after pulling the second half back by \(J\), the radial tangents are \(A+c'\) and \(A-c'\), where \(A=G_\ell\); both angular tangents are \(B=G_\sigma\). At \(\ell_*\) the mixed entries of the source in both halves vanish. The operator-norm hypothesis gives
\[
 |(A+c')\cdot B|\le \eta h,\qquad
 |(A-c')\cdot B|\le \eta h,\qquad |c'\cdot B|\le\eta h.
\]
If \(c'\ne0\), use \(a=c'/|c'|\). The absolute projection of the world angular tangent onto \(a\) is the same in the two pulled-back frames, since \(Ja=-a\). Join projection maximum to minimum by the shorter of the two arcs in the **source** length \(h\,d\sigma\). Integrating, using (1) and (2), gives
\[
 |c'(\ell_*)|\,W_a(\ell_*)\le\eta H/2,\qquad
 |c'(\ell_*)|<17.31\,\eta\quad(\eta>0).
 \tag{3}
\]
For \(\eta=0\), positive width forces \(c'(\ell_*)=0\).

For R802 specifically \(c(\ell)=\sqrt\lambda\,d(\ell)C\), with \(C\) a constant transverse coefficient vector. The first acceleration interval begins at .056; the next switch is at .191. The kernel has mass one, mean zero and support \([-.002,.002]\). Its convolution with the linear first velocity at .150 equals \(d'(.150)=11(.150-.056)=1.034\) exactly. Hence
\[
 \sqrt\lambda\,|C|<17\eta\quad(0<\eta\le10^{-6}),\qquad
 C=0\quad(\eta=0,\ \lambda>0).
 \tag{4}
\]
Using only the outer collar gives the weaker constant 34 in (4). This estimate is a necessary condition on a continuous metric bound. A finite mesh need not observe the maximum. For the paired radial energy term in R798, the cross terms linear in \(c'\) cancel between the two angular halves and the centre has zero angular derivative. Its added energy is bounded by a fixed multiple of \(\lambda|C|^2\), since \(d'\) is bounded on the fixed long S, \(1/\cos\theta_0\) is bounded there and the original total absolute turning is finite. Thus the independent centre can add at most \(O(\eta^2)\) at a genuine near-isometry. R802's unconditional computation of the energy of its trial remains a trial computation.

## Angular displacement that the obstruction leaves free

In the same two pulled-back frames write two independent halves \(F^\pm=G\pm D\), where \(G\) is half-turn-even and \(D\) is half-turn-odd in world coordinates. Equality of the two physical Gram matrices gives, in the original material coordinates,
\[
 A\cdot D_\ell=0,\quad B\cdot D_\sigma=0,\quad A\cdot D_\sigma+B\cdot D_\ell=0.
 \tag{5}
\]
The even portions of the three equations remain \(|A|^2+|D_\ell|^2=g_{\ell\ell}\), \(|B|^2+|D_\sigma|^2=g_{\sigma\sigma}\), and \(A\cdot B+D_\ell\cdot D_\sigma=g_{\ell\sigma}\). In (5) a true angular derivative can cancel the mixed product which forced (4).

For an explicit check on the true source S, put \(Y=\gamma_0-uN_0-O_0\) in the transverse plane and choose a smooth transverse \(c\) compactly supported in the S with \(x'\ne0\). The paired displacement
\[
 D=(-w\cdot Y,c),\qquad w=c'/x',
\]
has \(D_\sigma=(-h\,w\cdot T,0)\), \(B\cdot D_\sigma=0\), and \(A\cdot D_\sigma+B\cdot D_\ell=0\) identically. Its remaining radial odd product is \(A\cdot D_\ell=-x'w'\cdot Y\). All three quadratic even products are still present. This is a genuine change of material position; its radial residual and its angular squared-slope cost require the full solve. At a different finite background the products must use its actual \(A,B\).

If the position remains affine in its finite controls, the two-half Gram functional also explains why a new search initialized only at \(D=0\) could miss motion. In the original source-orthonormal frame let \(r\) collect the three native Gram residuals for the even background and its linear forced-position rows. Along \(G\pm tD\) those rows on each half are exactly \(r\pm tL+t^2Q\), with zero quadratic part on the forced-position rows. The average squared objective equals
\[
 \|r\|^2+t^2\{\|L\|^2+2\langle r,Q\rangle\}+t^4\|Q\|^2 .
 \tag{6}
\]
Every odd column has zero first derivative of this objective at the symmetric point. A genuinely descending mixed direction must have negative quadratic coefficient; when this holds its finite minimizer has \(t^2=-(\|L\|^2+2\langle r,Q\rangle)/(2\|Q\|^2)\). This test retains all three true Gram entries and every marked positional row. Its sign on a new physical candidate, the actual finite trials, all new Jacobian columns, both physical qualifications and continuous control remain distinct costs. No new scientific run or whole-shell fit is claimed here.
