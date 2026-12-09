# R1475 — Thick polarized endpoints with exactly matched total mean curvature

There is a new pair of smooth closed embedded spheres $F_+,F_-$ with ONE exact common metric, equal total oriented mean curvature, unequal enclosed volumes, reach at least .153, initial diameter $D_0<1.53$, and fixed-label material displacement $>.30876>.2D_0$. Their thick affine connection has varying intermediate first forms; a common-metric position movie remains open.

## The exact new input

Use the R1470 real regular degree-two bending mode, choosing once a shooting root
\[
 \alpha\in[.1317272177890,.1317272177905].
\]
The rational endpoints have strictly opposite shooting signs. This bracket lies inside R1470's original bracket; uniqueness is not assumed. $X,Y$ denote the true analytic immersion and infinitesimal bending.

For $m\in[1.0002,1.00041]$, put
\[
 M=\operatorname{diag}(1,m,1),\quad A=21/10,\quad v=(.03,.042,.025),\quad
 D=AM^{-T}Y+v\times MX,\qquad F_\pm=MX\pm D.
\]
The identity $\operatorname{sym}(dX^TdY)=0$ and skew symmetry give $I_+=I_-$ exactly. Choose ONE exact $m_*$ below and fix its endpoint metric. The exploratory floating root near1.000350973194 is a separate numerical input.

## A full signed integral, including its remainder

Write $J_\pm(m)=\int H_\pm\,dA_\pm$ using the same material orientation. The directed whole-sphere calculation gives

| Exact parameter | Enclosure of $J_--J_+$ |
|---|---:|
| $m=1.0002$ | $[-1.696317,-1.689242]\,10^{-5}$ |
| $m=1.00041$ | $[6.57953,6.65061]\,10^{-6}$ |

These signs hold for every shooting root in the narrow bracket; continuity supplies an exact $m_*$ with $J_-=J_+$.

In an oriented orthonormal round material frame, let $u,w$ be the two first jets of $MX$, $d_u,d_w$ those of $D$, and $x_{ij},d_{ij}$ their round-covariant second jets. Set
\[
 n=w\times u+d_w\times d_u,\quad b=w\times d_u+d_w\times u,\quad
 \Delta=|n|^2+|b|^2.
\]
Equal endpoint first forms give $n\cdot b=0$. With their common Gram entries $E,F,G$ and $h_{ij}=x_{ij}\cdot b+d_{ij}\cdot n$,
\[
 (H_-dA_--H_+dA_+)/dA_{\rm round}
       =-(G h_{11}-2Fh_{12}+E h_{22})/\Delta .
\]
The identity uses actual derivatives and extends regularly to the poles.

Use $k=\sqrt{1-|x|}$ on each hemisphere and the rational half-angle coordinate on each of four quadrants. The round density is $4k/(1+t^2)$. The 337 regular-mode Taylor cells supply analytic complex-disk majorants, including the original recurrence tails. On a real cell of width $h$, a disk of radius $3h/2$ about its midpoint supplies a disk of radius $h$ about every real point; Cauchy bounds the sixteenth derivative by $16!B/h^{16}$. The eight-point Gauss rule consequently has error per unit length at most
\[
 B/[17\binom{16}{8}^{\,2}].
\]
Positive weights let the two coordinate errors add. Exact integer signs enclose the $P_8$ nodes; all real/complex operations round outward. Every leaf must pass.

Pure0b6302bdd5d6ba1d9ca71d2e4ce0c2d4ef51fc5d contains the complete proof/kernel and original budgets;4756cb9a33c87ff6c5f172587f65a7485bfb953a contains every terminal scalar. All eight originals in native48255807585 completed naturally:

| Radial cells | Integral job; visits/accepted/unknown | Geometry job; visits/accepted/unknown |
|---|---|---|
| [0,85) | 148137106729;5568/5504/0 | 148137106764;32640/32640/0 |
| [85,169) | 148137106702;5376/5376/0 | 148137106855;78700/55478/0 |
| [169,253) | 148137106753;10192/7784/0 | 148137106330;569988/301122/0 |
| [253,337) | 148137106860;12040/8708/0 | 148137106800;613200/322728/0 |
| Total | 33176/27372/0 | 1294528/711968/0 |

Integral budgets use8 initial angular boxes,depth14,tolerance1e-7 per normalized analytic cell. Geometry uses12 angular boxes,4 initial affine-time cells,depth24. It covers the entire $m$ interval and $c\in[-1,1]$ in $F_c=MX+cD$, bounding the actual radius by .765. Both focal inequalities and positive support use
\[
 Q_c=\operatorname{diag}((249-141c)/200,(249+141c)/200,51/100).
\]
R1470's global outward-flow argument then gives the whole bilateral .153 tube on every affine image. The same cover proves this new family's elliptic sign compatibility and non-antipodal traceless directions on $K\le1/64$.

## Material displacement and distinct images

At the two opposite y-axis waist labels put $a=.47m$, $d=A(.47)^2/(3m)$ and $e=a\sqrt{v_x^2+v_z^2}$. The difference between their endpoint half-chord lengths is
\[
 \sqrt{(a+d)^2+e^2}-\sqrt{(a-d)^2+e^2}>.30876
\]
throughout the exact parameter bracket. This opposite labelled pair bounds the full orthogonal-plus-translation quotient below. Since $D_0<1.53$, the .2 ratio follows.

The exact R1470 volume calculation gives a fixed nonzero mode integral times
\[
 2A\det M\left[(1+v_x^2)-(1+v_y^2)/m^2\right].
\]
The bracket lies strictly below $\sqrt{(1+v_y^2)/(1+v_x^2)}$, so the factor never vanishes. The certified embedded endpoints have different enclosed volumes, hence noncongruent images under the full Euclidean group and positive image distance.

## Both scalar equations can be preserved at EVERY time

This is a tensor statement for the new exact $g$, not a development of positions. Write $H_i=\operatorname{tr}S_i/2$, $Z_i=S_i-H_iI$, $|Z|^2=\operatorname{tr}(Z^2)/2$, $h=(1-t)H_0+tH_1$, $Z=(1-t)Z_0+tZ_1$, and $D=h^2-K$. Let $\delta=1/64$ and choose a smooth cutoff $\chi(K)$ which is0 on $K\le\delta/3$ and1 on $K\ge2\delta/3$. For a positive $\epsilon$ set
\[
 Z_\epsilon=\sqrt{\frac{D+\epsilon\chi}{|Z|^2+\epsilon\chi}}Z.
\]
On $K\le\delta/3$ put $H_\epsilon=h$; on $K>\delta/3$ put $H_\epsilon=\operatorname{sgn}(h)\sqrt{K+|Z_\epsilon|^2}$. The certified sign/angle hypotheses make the denominators and relevant square roots strictly positive. These definitions glue smoothly, have exact determinant $K$, and reproduce both endpoint tensors. If $C_0$ is their strict endpoint curvature ceiling, the new norm is at most $C_0+2\sqrt\epsilon$.

On each open hemisphere the true tensors are spatially analytic. The interval kernel proves a negative-K point next to each side of the waist, so the non-antipodal condition prevents $Z(t)$ from being identically zero there for ANY fixed time. Its zero set therefore has area zero. For every $t_j\to t,\epsilon_j\downarrow0$, dominated convergence gives
$\int H_{\epsilon_j}(t_j)\to\int h(t)=J$, where $J=J_+=J_-$. Compactness of time makes this convergence uniform.

Choose one smooth bump $\beta\ge0$ of integral1 inside $K<-\kappa<0$. Set $\lambda(t)=J-\int H_\epsilon(t)$ and $H'=H_\epsilon+\lambda\beta$. On that support rescale $Z_\epsilon$ by
\[
 \sqrt{(H'^2-K)/(H_\epsilon^2-K)};
\]
elsewhere leave it unchanged. The denominator is at least $\kappa$, and the modification tends uniformly to zero with $\lambda$. Fix ONE sufficiently small positive $\epsilon$. The resulting smooth tensor path has the true endpoint operators,
\[
 \det S_t=K,\qquad \int\tfrac12\operatorname{tr}S_t\,dA_g=J,\qquad
 \|S_t\|_{\rm op}<1/.153 .
\]
These scalar equations hold exactly; Codazzi and actual intermediate positions remain unsolved. Full proof c6eff30e2947fb40fbfa23daa4822421d954a43c also retains all three original sampled negative-region corrections (32×64×13,56×112×25,86×172×49);their7.24/8.17/8.34-percent sampled capacity use does not replace this argument.

## Scope of the old total-curvature obstruction

A separate whole ORIGINAL mode-bracket calculation, using c6eff30e2947fb40fbfa23daa4822421d954a43c, proves for $m=1$
\[
 J_--J_+\in[-4.300544,-3.573718]\,10^{-5}.
\]
Native48257389577/jobs148142381960,148142381611,148142382045,148142382190 cover the same four radial blocks;all33148 visits/27358 accepted/zero unknown returned. It does not require uniqueness of the original shooting root.

For a spatially smooth isometric path differentiable in time, write its velocity as $W+vN$. The metric equation gives $\operatorname{sym}\nabla W=v\,II$. Codazzi gives $\operatorname{div}(\operatorname{cof}S)=0$, so contraction and integration give $\int Kv=0$. The first variation of $\int H\,dA$ is $-\int Kv$, hence zero. Thus the old registered pair cannot be connected in that class. This does NOT exclude every strongly spatial-C² continuous movie required by the topic, and supplies no universal ppm threshold. The new $m_*$ pair removes this endpoint obstruction; the full movie remains open.

