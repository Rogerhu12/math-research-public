# R1246. Global prescription of either full mixed curvature or relative tangential curvature on the macroscopic positive cap

**Proved.** Let $g=ds^2+r(s)^2dq^2$, $r=\sin s$, on the closed disk $0\le s\le R<\pi/2$ with its regular pole. The two spindle radii $R=23/20$ and $R=11/10$ are included. Choose the normal for which the shape $S$ is positive, and put $A=S(U,U),M=S(U,T),C=S(T,T)$ for $U=\partial_s$, $T=\partial_q/r$. Each of these separate boundary problems has a unique smooth positive, half-turn invariant Gauss–Codazzi solution on the entire disk:

* prescribe an arbitrary smooth $\pi$-periodic real function $m(q)$ of mean zero as $M(R,q)$;
* prescribe an arbitrary smooth positive $\pi$-periodic $W(q)$ and require $C(R,q)=L W(q)$ for one unknown constant $L>0$.

For the characteristic datum $P=(M+k)/C$ there is also an explicit sufficient domain. If $P$ is smooth, positive, $\pi$-periodic and $\|(\arctan P)_q\|_\infty<\cos R$, there is exactly one positive solution and one $k>0$. R1244 remains applicable near the macroscopic spindle even when this last sufficient bound fails. The metric is the same fixed $g$ in every assertion. All three problems recover a genuine isometric immersion, unique up to the choice of initial Euclidean frame. The reference spindle and its sufficiently close solutions are embeddings. Global arbitrary data here give immersions. Each problem controls one entire function. The other rim data are outputs.

## 1. Linear boundary operators and nonlinear comparison

Use the real first-order Codazzi system on positive tensors with $\det_g S=1$ as in R1244. We recall the piece of its proof that applies at an arbitrary positive solution. A linearized tensor is trace-free for the positive $S$. A finite difference $\tau=S_2-S_1$ is trace-free for $(S_1+S_2)/2$, by the quadratic determinant formula. In both cases $\tau$ satisfies the homogeneous linear Codazzi equation when the interior data agree. In an oriented disk coordinate isothermal for the positive trace metric, its two real components form a generalized analytic scalar $w=\tau_{11}-i\tau_{12}$. For $b_p(\tau)=\tau(U,T)-p\,\tau(T,T)$, the real boundary trace is $\Re[c w]$ with $c=T_{\mathbb C}(U_{\mathbb C}-p T_{\mathbb C})$ of winding $+2$ for every real $p$. For $\tau(T,T)$ use $c=T_{\mathbb C}^2$. Multiplying $c$ by any strictly positive scalar function preserves this property. The generalized analytic similarity factor and scalar holomorphic phase reduction of R1244 turn a one-signed boundary trace into one-signed boundary real part of a holomorphic function with a double zero at the center. The maximum principle forces $\tau=0$. In particular even a weak sign suffices. This finite comparison also holds on a smooth radial disk of variable $K(s)>0$ when both shapes have the same determinant $K$.

For smooth states the corresponding bulk plus unprojected real boundary trace on the half-turn sector has Fredholm index $-1$, with source $H^j$, interior output $H^{j-1}$ and trace $H^{j-1/2}$, $j\ge4$. Indeed one can deform any positive half-turn tensor through positive half-turn tensors to a scalar multiple of $g$, deform $p$ to zero, and for a tangential trace rotate the boundary phase from $UT$ to $TT$. In a positively oriented conformal disk coordinate the scalar problem at the end has boundary trace $\Re(z^2 h)$ for a holomorphic $h$, up to a constant phase and a positive factor. The only missing real half-turn mode is the constant. Ellipticity and the nonvanishing boundary symbol persist throughout this index calculation. The deformation is only used for linear symbols and index. R1244, §§2–3, gives the inhomogeneous elliptic estimate and the index computation. These arguments also apply after dividing a boundary trace by a specified smooth positive function.

Write $\Pi f=f-\operatorname{avg}f$. For prescribed $M$ use the actual bulk operator with boundary row $\Pi M$. Its derivative is an isomorphism: projection raises the index by one, and a zero has $\tau(U,T)$ constant, hence $\tau=0$ by comparison. For a solution of the homogeneous bulk equations $(r^2\int M\,dq)'=r\int A_q\,dq=0$. Boundedness at the pole gives $\operatorname{avg}M=0$, so the projected equation imposes all of $M=m$. For relative $C$, the row is $\Pi\log C$. The linear kernel has $\tau(T,T)=c C$ for a constant $c$ and vanishes by the same sign test. In each case parameterizing the determinant exactly by a positive tensor exponential supplies the local nonlinear inverse at every smooth positive solution. For fixed positive $K(s)$ use $S^{1/2}\exp(E)S^{1/2}$ with $E$ self-adjoint and trace-free. Finite uniqueness follows because $M_2-M_1=0$ in the first problem and $C_2-C_1=(L_2-L_1)W$ in the second.

For characteristic data R1244 adds the unknown constant $k$ to the domain in place of projecting a row. If $(S_i,k_i)$ give profiles $P_i$, then
$$
 b_{P_1}(S_2-S_1)=C_2(P_2-P_1)-(k_2-k_1).
$$
The version with $C_1$ holds for $b_{P_2}$. Consequently $\min C_i(P_2-P_1)\le k_2-k_1\le\max C_i(P_2-P_1)$, with both inequalities strict unless the displayed comparison function is constant. In particular comparison with the round shape $S=I$ gives $\min P\le k\le\max P$. Such comparisons require no smallness. Independently, $k=\operatorname{avg}(PC)$ on the actual disk.

## 2. A curvature peak is controlled by a derivative of the actual rim datum

Write $H=A+C$ for the full trace. Codazzi and the curvature commutator give
$\Delta S=\nabla^2H+K(2S-Hg)$, with $\Delta=\nabla^i\nabla_i$. Contracting with $\operatorname{cof}_g S$ and differentiating the two-dimensional determinant gives
$$
 (\operatorname{cof}S):\nabla^2H=\Delta K+K(H^2-4K)-2\sum_i\det_g(\nabla_iS).             \tag{1}
$$
At an interior maximum of $H$ each $\nabla_i S$ has zero trace, hence nonpositive determinant. For $K=1$, either $H_{\max}=2$ or a maximum occurs on the rim. In particular a high peak cannot hide near the polar coordinate singularity. The argument uses regular coordinates there.

At a boundary maximum $H_q=0$ and the outward derivative satisfies $H_s\ge0$. Put $v=r'(R)=\cos R>0$, $D^2=(C-A)^2+4M^2=H^2-4K$. The actual polar Codazzi and the angular derivative of the determinant give
$$
 C_s=M_q/r+(v/r)(A-C),\qquad M_s=A_q/r-2(v/r)M,\qquad
 (C-A)C_q+2MM_q=0 .
$$
These imply the following identities, each used only when its denominator is nonzero:
$$
 \begin{aligned}
 H_s&=K_s/C+\frac{D^2}{rC}\left(\frac{M_q}{C-A}-v\right),\\
 H_s&=K_s/C+\frac{D^2}{rC}\left(-\frac{C_q}{2M}-v\right),\\
 H_s&=K_s/C+\frac{D^2}{rC}\left(\frac{C P_q}{d}-v\right),\qquad
 d=C-A+2MP=(1+P^2)C-(1+k^2)/C .
 \end{aligned}                                                                  \tag{2}
$$
For example the derivative numerator before eliminating $C_q$ is $(C-A)M_q-2M C_q-vD^2$. Thus even where individual traces have a critical point, (2) uses the derivative at the maximum of the full trace.

For $K=1$ the $M$ problem has the global bound
$$
 H\le [\,4+4\|m\|_\infty^2+\|m_q\|_\infty^2/v^2\,]^{1/2}.                     \tag{3}
$$
If $C-A=0$ at the maximum, (3) follows directly from $D^2=4M^2$. Otherwise the first row of (2) bounds $|C-A|$. For the $C$ problem the finite comparison with $I$ gives $\min C\le1\le\max C$, hence
$$
 \frac1{\max W}\le L\le\frac1{\min W}.
$$
The second row of (2) gives $|M|\le\|C_q\|_\infty/(2v)$ at the maximum, also true when $M=0$ there. Consequently
$$
 H\le\max\left\{2,\ C_{\max}+
            \frac{1+\|C_q\|_\infty^2/(4v^2)}{C_{\min}}\right\},                 \tag{4}
$$
where on the right $C=L W$ is the rim profile.

For $P$ put $\eta=\|(\arctan P)_q\|_\infty/v<1$. At a nonumbilic maximum,
$$
  1-\eta\le\frac{1+k^2}{(1+P^2)C^2}\le1+\eta .
$$
This follows from the last row of (2) when $d\ne0$, and follows exactly when $d=0$. With $\min P\le k\le\max P$, it bounds $C$ from above and away from zero at this maximum. Using $H=(1+P^2)C-2kP+(1+k^2)/C$ bounds the global maximum. The case of an umbilic maximum is immediate. The presence of $1-\eta$ matters. These estimates do not assert that all positive characteristic functions are attained.

## 3. Boundary compactness, including the unknown scalar

Here are details of the closedness step. Fix a compact smooth homotopy of the data. For the first problem take $t m$, for the second take $\exp(t\log W)$, and for the third take the tangent of the affine interpolation between a positive constant angle and $\arctan P$. The bounds (3), (4) or the strict $\eta<1$ hold uniformly. Scalar $L$ or $k$ ranges in a compact subinterval of $(0,\infty)$ when present. Constants for finitely many derivatives below may depend on the corresponding finitely many norms of this full homotopy, its positive lower bounds when used, $R$ and the curvature bound. They are independent of which smooth solution on the homotopy is considered. In particular this is not an estimate uniform over smooth profiles having only a bounded supremum.

Choose oriented intrinsic isothermal coordinates with a regular orthonormal frame. In that frame write
$$
 S=\begin{pmatrix}h+\Re w&-\Im w\\-\Im w&h-\Re w\end{pmatrix},\qquad
 h=(1+|w|^2)^{1/2}.
$$
Frame and conformal-factor derivatives in Codazzi contribute smooth terms bounded for bounded $S$. The principal equation is exactly $\bar\partial w=\partial h$: its two real rows are $(\Re w)_x-(\Im w)_y=h_x$, $(\Im w)_x+(\Re w)_y=-h_y$. Since $2h\,\partial h=\bar w w_z+w\overline{w_{\bar z}}$,
$$
 |w_{\bar z}|\le \frac{\rho}{2-\rho}|w_z|+c,\qquad
 \rho=\sup |w|/h<1 .                                                            \tag{5}
$$
The uniform trace bound provides one $\rho<1$ on the whole family. The argument also holds for a fixed strictly positive $K$ with $h=\sqrt{K+|w|^2}$, accounting for the bounded term $\partial K/(2h)$. Its uniform ellipticity then depends on $\min K$.

Work in finitely many smaller rim charts. Rotate $w$ by the smooth frame phase to obtain $z=X+iY$ with $C=h-X$, $M=-Y$ on the boundary. For $M=m$ translate $Y$ by the given $m$. For $C=c(q)=L W(q)$ use the real graph
$$
 X=(1+Y^2-c(q)^2)/(2c(q)).
$$
For $P>0$ use $c=(k-Y)/P$ in the same formula, since $Y=k-PC$. Along every solution there is a uniform positive lower bound for $c=C$ on the whole rim, as follows also from the trace bound and $\det S=1$. Extend this last graph smoothly in $(q,Y)$ by replacing $c$ outside the attained range by a smooth positive saturation. In the above formulas for other strictly positive fixed $K$ the numerator $1$ becomes its boundary value $K(R)$. Subtract the graph from $X$ and rotate by a quarter turn; the resulting second component vanishes at the boundary. Extend the given boundary functions/frame phases smoothly through the chart. All target changes here are translations, rotations or real shears $(X,Y)\mapsto(X-b(q,Y),Y)$ with uniformly bounded derivatives and inverses on the attained range. Circular boundary charts can be made straight by a conformal domain map. Denote the resulting map by $V$. It is uniformly bounded.

For completeness (5) implies the orientation-sensitive energy estimate
$$
 |DV|^2\le K_1\det DV+K_2 .                                                      \tag{6}
$$
Indeed a strictly smaller than one coefficient bounds the ratio of the two complex derivatives up to a bounded additive term. At sufficiently large derivative the ratio is bounded by a strictly smaller than one constant, giving (6) from $|DV|^2=2(|V_z|^2+|V_{\bar z}|^2)$ and $\det DV=|V_z|^2-|V_{\bar z}|^2$. Bounded derivatives are absorbed into $K_2$. A uniformly nonsingular orientation-preserving linear change in either variable changes the distortion by at most its condition number. Bounded derivatives of the position-dependent target changes add only a bounded matrix. This proves (6) in all charts with uniform constants. Across the real axis extend $V$ by $V(x,-y)=\overline{V(x,y)}$. The two traces coincide because the imaginary trace is zero. The extension is $W^{1,2}$, with (6) on both sides since two reflections preserve the determinant. No coefficient continuity across this reflection is assumed.

For a cutoff $\chi$ supported in the reflected chart, integration of $\chi^2\,dV_1\wedge dV_2$ by parts and the uniform bound for $V$ give
$\int\chi^2 |DV|^2\le C\int(|D\chi|^2+\chi^2)$ by absorption. The same argument works in interior charts. On a disk of radius $\ell$ inside such a chart, Green's formula and the circular Wirtinger inequality give, for almost every $\ell$,
$$
 \int_{B_\ell}\det DV
 =\tfrac12\oint (V-\bar V)\wedge \partial_\tau V
 \le \tfrac\ell2\oint |\partial_\tau V|^2 .
$$
Thus $E(\ell)=\int_{B_\ell}|DV|^2\le c\ell E'(\ell)+C\ell^2$. Integrating this one-dimensional inequality from $\ell$ to a fixed chart radius yields $E(\ell)\le C_\alpha \ell^\alpha$ for any fixed $0<\alpha<\min(2,1/c)$. The cutoff bound supplies the initial radius estimate uniformly in the centers of the smaller chart. Disk Poincaré and the Campanato characterization now imply uniform $C^{\alpha/2}$ for $V$, and for $w,S$, up to the true boundary.

Return to the original side of each rim chart. Its transformed first-order system for $V=X_1+iY_1$ is real-linear in derivatives, with coefficients smooth in the chart, $V$, and the smooth input functions. At each value its homogeneous symbol is a real two-dimensional graph in derivative space with bounded distortion and positive determinant for any nonzero derivative matrix. It is a graph over $\nabla Y_1$: a matrix with $\nabla Y_1=0$ has zero determinant, so must be zero. For $J$ the positive right-angle rotation this gives
$$
 J\nabla X_1=B(x,V)\nabla Y_1+d(x,V).
$$
The symmetric part of $B$ is uniformly positive because $(J\nabla X_1)\cdot\nabla Y_1=\det DV$ for the homogeneous matrices; their bounded distortion also bounds the coefficients of $B$. This linear algebra gives smooth $B,d$ on the compact allowed state ranges. Hence $\operatorname{div}(B\nabla Y_1)=-\operatorname{div}d$. Here $B,d$ are uniformly Hölder on the **original** closed half-chart, and $Y_1$ has zero Dirichlet value there. The up-to-flat-boundary divergence Schauder estimate gives $Y_1\in C^{1,\alpha/2}$ on smaller half-charts, with the same bound for $X_1$ from the first-order formula. Only original-side coefficients are used in this step. In interior charts use the interior estimate. To iterate at the boundary, tangentially differentiate the divergence equation, using a smaller chart and the zero trace for each tangential derivative of $Y_1$. The expanded equation recovers $Y_{1,yy}$ from the other second derivatives and known terms, since $B_{22}$ is bounded away from zero. Repeating tangential differentiation and normal recovery gives bounds to every fixed order, with the corresponding derivatives of the data. Equivalently this is the smooth higher-order Dirichlet Schauder induction starting from the first divergence estimate. The first derivatives of $X_1$ come at each order from the same first-order formula. A standard reference for the up-to-boundary divergence estimate is D. Gilbarg and N. S. Trudinger, *Elliptic Partial Differential Equations of Second Order*, second edition, Theorem 8.33 ([publisher record for the reprint](https://link.springer.com/book/10.1007/978-3-642-61798-0)).

These estimates give compactness in each fixed $H^j$ over the entire closed disk, by using sufficiently many higher estimates. Passing to a subsequence fixes the unknown scalar as well. Determinant, Codazzi, boundary data, and positive definiteness pass to the limit; the trace bound prevents either principal curvature from tending to zero. The isomorphisms in §1 and elliptic regularity give openness. All paths start at the round shape (and at the given positive constant for $k$ for the third path). Open and closed continuation proves existence. Finite comparison gives uniqueness, so the entire solution along any of the paths varies continuously, and locally smoothly, in the indicated smooth topologies. The fundamental theorem of surfaces on the simply connected disk gives the actual single-valued position and frame with their polar regularity. Uniqueness and a fixed initial frame give continuous dependence of the Cartesian immersion.

## 4. From a finite cap profile to the first point of zero curvature

The estimates yield a further bounded-curvature statement for a genuinely varying metric. It is useful to separate the compactness available at $K=0$ from the smooth positive theorem above. Extend the same spindle metric outside its positive disk by $r''=-K(s)r$, choosing one smooth nonnegative $K$ equal to $1$ on the original disk, decreasing to a simple zero at $b$, with $r>0,r'>0$ off the pole through $b$ and $\Delta_g K\ge-BK$ on the positive side for a finite $B$. Such profiles exist. For example prescribe a smooth cutoff $\chi(s)$ rising from $0$ to $1$ across a short positive collar and set $(rK')=-d\chi(s)$, $d>0$, together with the radial $r$ equation. Take $\chi$ flat at the inner edge and identically one from the middle to the outer zero. One can achieve a short collar by scaling its width $\epsilon$ and $d=c/\epsilon$: in the scaled variable $r=r(R)+O(\epsilon)$ until $K$ first reaches zero. Choose the fixed rise integral small enough that $K>1/2$ at the end of the rise and the following constant segment long enough in scaled units to reach the zero. The initial $r'(R)>0$ then persists, since $r'$ changes by $O(\epsilon)$. On the final segment $\Delta_g K=(rK')'/r=0$ even at the simple zero. On the rise $K\ge1/2$, giving a finite $B$ once this one metric has been fixed.

For each cut $c<b$, use the **same** metric truncated at $s=c$. It has a positive rotational solution: $F=(r(s)\cos q,r(s)\sin q,\int_0^s\sqrt{1-r'^2}\,ds)$, with the smooth polar value and normal giving $C_{\rm rev}=\sqrt{1-r'^2}/r$, $A_{\rm rev}=K/C_{\rm rev}$. Apply the first or second continuation above to this positive disk. Equation (1) bounds any interior peak by $H^2\le4\max K+B$. At an outer peak, $K_s\le0$ in (2) improves the inequalities used in (3) and (4); replace $1$ by $\max K$ in the determinant bounds. For relative $C$, comparison with this actual rotational solution gives $C_{\rm rev}(c)/\max W\le L_c\le C_{\rm rev}(c)/\min W$. For $c$ in the final collar these bounds are positive and uniform. The Fredholm index argument is unchanged, and $\operatorname{avg}M=0$ still follows from polar Codazzi. For each cut the Hölder argument applies with its strictly positive minimum of $K$. This proves existence on the cuts, with a trace bound uniform as $c\uparrow b$ for a fixed smooth $m$ or fixed positive smooth $W$. An analogous homotopy for $W$ starts at $W=1$, the shape $S_{\rm rev}$, and for $m$ at $m=0$. Its local inverse does not assume that the original interior spindle is kept pointwise fixed; it is the prescribed **metric** that is unchanged.

After fixing a polar frame the cut immersions have uniform material $C^{1,1}$ estimates in regular coordinates, by the exact Gauss formula and the uniform bound on $S$. Rescaling $s$ linearly to compare the moving outer radii is harmless (use Cartesian polar coordinates across the pole). Subsequence compactness gives a $C^{1,1}$ immersion on the whole disk through $s=b$ with exactly the limiting fixed first fundamental form; the first derivatives and frames converge uniformly. For relative $C$, take $L_c\to L>0$. In the following world formulas we use $S_{ij}=\langle F_{ij}-\Gamma^k_{ij}F_k,N\rangle$, so $N$ points inward on the reference convex cap. R1245 uses the opposite outward normal with $S=dN$; the same positive tensor and its entries are obtained after translating this convention. At the terminal circle
$$
 F_{qq}=-r(c)r'(c) F_s+r(c)^2 L_c W(q)\,N .
$$
Thus the rims have a genuinely convergent second tangential derivative and the limiting rim is $C^2$ with $C=L W$. In the $M$ problem $N_q\cdot U=-r M$ holds on every cut and gives the corresponding component of the weak tangential derivative of the limiting rim normal. In neither case is a uniform Schauder constant asserted as $\min K\downarrow0$. The argument does not give a continuous whole second jet across this zero, an embedding or normal tube for arbitrary global data, or the independent full trace on the negative side. A comparison near the actual positive spindle has the geometric stability proved in R1244. A closed smooth movie still needs the joint shoulder, portal, and whole geometry on one field.
