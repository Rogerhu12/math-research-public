# R819. A full negative-shoulder material chord excludes the single-axis center even at relative Gram error 10^-6

The complete central isometries of R815 and R818 and both macroscopic cap isometries remain valid. Here their *specified combination* is impossible on one real shoulder. The obstruction is independent of both core curvature clocks and all shoulder unknowns. It applies to the unpreloaded R808 and the distinct pre-bent R809 initial metric, at the actual final phase. The corresponding prepared run 72 does not test a viable closed-sphere candidate.

## The spatial projection retained by the whole central half

Use the upper transverse waist $x=0,z=.70$, from its midpoint $r=0$ to its actual right anchor $x=a=2.9999$. Retain the notation of R815. The two ramps have length $.30$; $S>3.67-10^{-7}$; $h<0$, $|h|>.226$ at $\varphi=.28$, and $|h|\le .40$. The fixed spatial core axis is the *unnormalized* vector $D=B+hT$, $|D|=\sqrt{1+h^2}<1.078$. On the outer ramp let $\bar T_R=\int_0^1 T_R(v)\,dv$ in the ramp fraction $v=A$, increasing from the fixed endpoint toward the core. The genuine frame satisfies $(B+\eta T)'=\eta'T$. Therefore
$$ D=e_y+h\bar T_R. \tag{1}$$
Throughout this outer ramp the right tangent has $|T_x|<.221,\ |T_y|<.221,\ T_z<0$: it starts with horizontal component less than $.010$ in the $xz$ plane and remains within spherical length $.210$ of that tangent. On either ramp, at any fraction $v$, using the rest of that same ramp gives the exact identity
$$D\cdot T(v)=h\left[v+\int_v^1 T(v')\cdot T(v)\,dv'\right].\tag{2}$$
All two tangents of a ramp are separated on the unit sphere by at most $.210$ (the central ramp bound is $.126$). The bracket in (2) lies between $\cos(.210)$ and one. Throughout the entire core $D\cdot T=h$ exactly. Consequently every admissible curvature or density clock on this one axis has
$$-\int_0^S D\cdot T\,dr
 \ \ge\ |h|[S-.60(1-\cos(.210))]>3.656\,|h| .\tag{3}$$
The true end position is $p_R=(a,0,f(a))$, including for the pre-bent reference, with $f(a)>0$. The sign of $h\bar T_{R,z}$ in (1) is positive. Hence $D\cdot p_R\ge-.663|h|$. Integrate $\gamma_r=T$ from the right end. The physical central position on the *negative axial edge* of this same meridian has
$$p_c^-=\gamma(0)+\chi_- B(0),\qquad \chi_-=-.24+h_0(0),$$
since $\eta(0)=0$ and the flattened angular waist label is zero. Here $h_0=0$ for R808 and $|h_0(0)|\le3(2.36)\epsilon$ for R809. Equations (1)--(3) imply
$$ D\cdot p_c^-> (3.656-.663)|h|-.259 .\tag{4}$$
Thus the otherwise exact six-dimensional end-pose and reflection constructions carry an additional longitudinal-half projection; its effect on the axial position is finite.

## The opposing endpoint of this very same original meridian

At the waist the projected inward normal is along negative $z$ with zero $x$ component. The terminal negative cap point of the true shoulder is therefore $p_b^-=(P_{-,x}(Z),P_{-,y}(Z),.70-d(T))$ with $Z=1.18$. In R808 and R809 its lower profile tangent on this first half equals $(-\cos(\varphi+B_-),\sin(\varphi+B_-))$ in $(x,y)$. Its angle $\varphi+B_-=\varphi(1-e)+b_0$ lies between $-3\epsilon$ and $.28+3\epsilon$ (set $\epsilon=0$ for the plain cap). Starting at $(Z,-Y)$ gives
$$0\le p_{b,x}^-<.047,\qquad -.446<p_{b,y}^-<-.118,\qquad 0<p_{b,z}^-<.490.$$
For the upper axial-coordinate bound use $Y\ge.445$ and $1.18\sin(.28+3\epsilon)<.327$. This is the actual physical endpoint, not just an initial metric separation. From (1) its projection satisfies
$$D\cdot p_b^-<-.118+|h|[.221(.047+.446)+.490]<-.118+.600|h| .\tag{5}$$
Combining (4) and (5) gives
$$ D\cdot(p_c^--p_b^-)>2.393|h|-.141>.399,\qquad
       |p_c^--p_b^-|>.370 .\tag{6}$$
The conservative last bound uses $|D|<1.078$. Reflection through the original $z=0$ plane gives a second physical copy on the other transverse waist.

The original R808 full signed shoulder from $u=0$ to $T$ on this label is a material curve of length $T=\pi(.205)/2+10^{-6}+.006<.329$. The R809 fixed initial metric makes its length at most $(1+3\epsilon)T<.329$, from the proven global derivative bound for $\Psi_0$. It follows immediately that no material isometry can join these two positions. More generally if relative Gram operator defect is at most $\delta$ on this whole curve, length of its image is at most $\sqrt{1+\delta}\,.329$. Thus every differentiable completion retaining the two given endpoint positions has
$$\sup_{\text{that shoulder}}\|g_*^{-1/2}(g_{\rm trial}-g_*)g_*^{-1/2}\|_{\rm op}
       \ \ge\ (.370/.329)^2-1>.264 .\tag{7}$$
In particular the contradiction is strict at $10^{-6}$. If the two imposed spatial endpoints are themselves perturbed by a total Euclidean error at most $.040$, their remaining separation is still greater than $.330>\sqrt{1+10^{-6}}(.329)$. No degree of mesh, stress, determinant, curvature, overlap or period refinement can remove this finite endpoint discrepancy. Neither a change of the time clock preserving the final phase nor another longitudinal angular density on the same $D$ alters (3).

This excludes the R815/R818 **specific single-core-axis full shoulder input**. It does not rule out the macroscopic cap pair or either initial metric with a different true central placement. A replacement has to release the extra projected position constraint (3), or otherwise directly pay all real cap-to-central chord bounds with its actual complete geometry.
