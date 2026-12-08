# R1431. A complete mixed-curvature flexible graph and its actual normal tube

**Scope.** This is an exact common-metric family of entire embedded graphs and macroscopic material hard strips. A closed surface with the same complete metric is still required.

Consider material variables \(x,y\), a fixed \(\kappa\ne0\), and solutions \(f''=\kappa f,\ g''=\kappa g\). Write \(P=f'^2-\kappa f^2,\ Q=g'^2-\kappa g^2\), both constant. For \(a>0\) and fixed \(L\) put
\[
 T=(a f,a^{-1}g),\quad \theta=a f'+a^{-1}g',\quad
 \lambda=L-2f'g'/\kappa,\quad W=\lambda-|T|^2=L+(a^2P+a^{-2}Q-\theta^2)/\kappa .
\]
Where \(\lambda,W>0\), define
\[
\begin{split}
 X&=Lx-2fg'/\kappa-2a^2\int^x f^2,\\
 Y&=Ly-2gf'/\kappa-2a^{-2}\int^y g^2,\\
 Z&=-{2\over\kappa}\int^\theta \sqrt{L+(a^2P+a^{-2}Q-u^2)/\kappa}\,du .
\end{split}
\]
The primitives use fixed material base values and any smooth choice of height zero. Differentiation gives the two horizontal rows \(\lambda I-2TT^T\) and the vertical row \(-2\sqrt W\,T^T\). Therefore the exact metric for every state is \(\lambda^2(dx^2+dy^2)\) across the whole patch. The normal fixed by the material orientation is \(N=(2\sqrt W\,T/\lambda,1-2|T|^2/\lambda)\); on a subchart its vertical component may have either sign. Differentiating these actual spatial columns and using \(W_j=-2\theta T_j\) gives the shape \(S=dN\) in the common orthonormal frame,
\[
 S={2\over\lambda^2\sqrt W}
 \left[W\,\operatorname{diag}(a f',a^{-1}g')+\theta T T^T\right].
\]
In particular \(-N\cdot F_{ij}=2\sqrt W\,\partial_jT_i-2T_i\partial_j\sqrt W\). The intrinsic curvature from \(-\lambda^{-2}\Delta\log\lambda\) equals
\[
 K={4\over\lambda^4}\left[Lf'g'-(P g'^2+Q f'^2)/\kappa\right].
\]
All formulas are regular at zero curvature. By construction they describe a spatial common-metric family, including its full two jets, with no Cauchy time propagation or angular truncation.

**A complete mixed example.** Take \(\kappa=-1,\ f(x)=\sin x,\ g(y)=\sin y,\ A=10,\ A^{-1}\le a\le A,\ L=220\). Write \(c=\cos x,\ d=\cos y\); then \(\lambda=L+2cd,\ W=L-a^2-a^{-2}+(a c+a^{-1}d)^2\). The minimum eigenvalue of the horizontal spatial Jacobian is at least
\[
 L-2(a^2+a^{-2})+2(a^2c^2+a^{-2}d^2+cd)>19.9 .
\]
Thus the horizontal projection is uniformly strongly monotone. It is locally invertible, proper and onto \(\mathbb R^2\), and globally injective. Every state is a complete embedded graph. Its metric is bounded above and below by fixed multiples of the complete Euclidean metric. The physical principal curvatures at \((0,0)\) are \(2a/(L+2)^{3/2}\), \(2a^{-1}/(L+2)^{3/2}\). The sign of \(K\) is the sign of \(Lcd+c^2+d^2\), hence the patch reaches both signs even on \(y=0, |x|\le3\pi/4\).

**Uniform curvature and normal radius.** Put \(D_1=\operatorname{diag}(a c,a^{-1}d)\). Write the numerator in the shape formula as \(\lambda D_1+E\). The two diagonal errors are \(a[d\sin^2x-c\sin^2y]\) and \(a^{-1}[c\sin^2y-d\sin^2x]\), and the off-diagonal error is \(\theta\sin x\sin y\). Thus \(\|E\|\le3A+1\) by the maximum row sum. For \(a\ge1\),
\[
 W\ge L-3-a^2+a^2 c^2,\quad
 |ac|/\sqrt W\le A/\sqrt{L-3},\qquad |a^{-1}d|/\sqrt W\le 1/\sqrt{L-3-A^2}.
\]
Exchange the two coordinates for \(a\le1\). For the specified parameters the second upper bound is below \(A/\sqrt{L-3}\), giving
\[
 C_*={2\over L-2}\left({A\over\sqrt{L-3}}+
 {3A+1\over (L-2)\sqrt{L-3-A^2}}\right)<.006349.
\]
To see why this controls the two-point normal tube of the entire noncompact spatial graph, fix a state and \(|t|<1/C_*\). The parallel map \(F+tN\) has nonsingular tangent map and the same tangent plane as \(F\). The horizontal projection of the parallel map is a proper local diffeomorphism (it differs from the proper original projection by a bounded vector) and hence a diffeomorphism onto the plane. Differentiating its graph height with respect to \(t\) at fixed horizontal point and taking scalar product with \(N\) gives \(1/N_z>0\). The parallels are pairwise disjoint and the full normal map is one-to-one. Every point within this distance of the original closed graph has a minimizing foot, which is normal. Hence the entire graph has reach at least \(1/C_*>157.5\). The two-point tangent-ball inequalities transfer to any prescribed compact material subpatch of that same graph; new closing patches and mixed pairs must be tested independently.

**Finite strip and material bounds.** Take \(|y|\le.6\). The material points \((\pm u,0)\) give opposite horizontal coordinates \(\pm[(L-a^2)u+2\sin u+a^2\sin u\cos u]\) and equal heights in each state. At \(u=\pi\) the difference of their two-state distances divided by two is exactly \(\pi(A^2-A^{-2})\). Any Euclidean rigid transformation including a reflection, with any translation, gives a sup displacement at least this number on the two material marks. The actual spatial diameter of \(|x|\le\pi\) is at most \((L+2)\sqrt{4\pi^2+1.2^2}<1420.1\) using intrinsic straight paths. The two-mark amplitude exceeds \(.2212\) times this hard-patch diameter, and the product of this upper diameter with \(C_*\) is below \(9.016\). If used as a surface disk its corners can be rounded farther out than the marked segment and inside the same rectangle, keeping the marks by a locally flat short edge at \(x=\pm\pi\).

These hard-patch numbers alone do not determine the closed-body diameter. In particular the weak-bend state \(a=1/A\) has horizontal normal component zero at both long chord ends \(u=\pi\). If a closed embedded body at this state must have reach at least \(D/10\) with \(D\) its own diameter, the two interior \(D/10\)-balls already require \(D\ge2\pi(L-A^{-2})/.8\). One alternative input is the shorter strip \(|x|\le3\pi/4\), which retains a negative-curvature zone and the two-mark lower bound \((A^2-A^{-2})(3\pi/4+1/2)>285.58\). At any \(u\) including this value, the fixed pole additionally gives the exact *three-mark* quotient: let \(\delta\ge0\) be the absolute change in the signed positive horizontal radius at \(u\), and \(v\ge0\) the absolute change in height relative to the pole. It equals \(\delta\) if \(v\le\delta\), and \((\delta^2+v^2)/(2v)\) otherwise. Indeed averaging the squared errors at the two endpoints costs at least \(\delta^2\) plus the squared error of their midpoint. The difference between the two midpoint-to-pole vectors has norm at least \(v\), independently of the orthogonal transformation. If the pole error has size \(t\), minimize \(\max(t,\sqrt{\delta^2+(\max(v-t,0))^2})\). Matching the two coordinate frames and translating vertically realizes its minimum. Thus any completed body can compare its own measured diameter directly to these bounds.

The physical images also genuinely change: at \(a=1\) the entire graph has \(\|S\|\le2[(L+2)^{1/2}+4/(L-2)^{1/2}]/(L-2)^2<.00065\), while at \(a=A\) the origin has a principal curvature above \(.0060\). For any proposed closed common-metric extension over the whole time family the origin still furnishes an image-change test. In the open smooth material graph patch \(K\) has a strict isolated local maximum at the origin: the derivatives in \(c,d\) of \(4(Lcd+c^2+d^2)/(L+2cd)^4\) at \(c=d=1\) are both \(4(L-6)/(L+2)^4>0\). The compact intrinsic isometry group of the closed length space has a finite orbit there, since the point is isolated in the orbit by smooth local invariance of \(K\); use the R1421 compact length-space argument. If all spatial images were congruent to one fixed closed image, the principal curvatures at this marked point would lie in a fixed finite set modulo reversal of normal. Their computed continuous variation rules this out. This argument still requires an actual common-metric closed extension.

**Recovering the model.** `mixed_flexible_period_graph.js` implements the actual position, spatial 2-jets, and full-graph estimates. The height primitive for the chosen sine family is explicit: with \(D=L-a^2-a^{-2}>0\), set \(J(t)=t\sqrt{D+t^2}+D\operatorname{asinh}(t/\sqrt D)\), and \(Z=J(\theta)-J(a+a^{-1})\). The spatial period translations across \(2\pi\) in \(x,y\) are \(2\pi(L-a^2)e_x\), \(2\pi(L-a^{-2})e_y\), respectively. Quotienting the material plane by these periods does not produce a closed immersion in Euclidean space. Numerical audits evaluate all three Gram entries, \(K-\det S\), and independent centered position differences. At 9 parameter stations and \(33^2,65^2\) spatial grids, \(\max|\Delta I|_\mathrm{rel}\) was \(3.34\times10^{-16},4.45\times10^{-16}\), maximum Gauss residual \(3.18\times10^{-22}\), and maximum relative first-jet difference \(1.26\times10^{-10}\) at the chosen finite-difference step. The exact identities and global bounds come from the analytic argument. The literature on exact flexible translation surfaces and periodically deforming shells supplies related classes; this construction only claims the displayed explicit material input and its quantitative properties.

## Independent root execution

The root reran both original grids, n=32 and n=64, with all nine a-stations, all spatial nodes and the original centered first-jet difference step 0.00002. The relative Gram maxima were 3.3306690738754696e-16 and 4.440892098500626e-16; both full Gauss audits returned at most 3.1763735522036263e-22 and the relative first-jet check 1.258608467192437e-10. These are finite checks of the displayed exact formulas.

For the fixed short strip u=3π/4 the actual two-state horizontal change is 285.59088707433256 and the pole-relative height change is 406.91055729371556. The exact three-mark formula therefore yields 303.67651070625493 in its numerical display. This stronger mark bound does not itself certify any closing region. At the weak state a=.1 the true positive-end horizontal normal is .009565310482155975; the two inward D/10-balls would require D≥2X/(.8+.2N_x), approximately1296.271289311625. This last value is a necessary closed-body size, not an upper bound.

The cold command is `node mixed_flexible_period_graph.js 32` and, separately, `node mixed_flexible_period_graph.js 64` in `computations/reverse_6b811939/circle_front/`. No fitted or sampled output is a reproduction input.
