# The lowest point of the contracted widening disk is on a material mirror, and a center bridge can fail at its two physical joints

**Status.** Proved for the complete hard disks below. The first two material worlds measured by run 47497536613 fail the normal-ball and focal tests.

Use the disks of [the horizontal joining-circle construction](R939-a-whole-family-of-widening-spherical-disks-reaches-horizontal-joining-circles-before-the-spindle-tips-and-keeps-its-hard-tube.md), with $S=1.10$, $q=.83$, $H=1.30$, $r=.2997$ and $.69\le h\le1$. Write $v$ for spherical latitude about the spindle axis, $\ell$ for longitude from the material pole, and $w=\ell/h$. At fixed $v$ the disk occupies $|\ell|\le\ell(v)=\arccos(\cos q/\cos v)$. Its true inward parallel $C=X-rN$ has one axial coordinate $S E(v,h^2)-rh\sin v$ and transverse cylindrical radius
$$
D(v)=Sh\cos v-rd(v),\qquad d(v)=\sqrt{1-h^2\sin^2v}.
$$
Its world height is $H-Sh+D(v)\cos w$. Here $D>0$, and $|\ell|/h<\pi/2$ on the original disk.

**Height of the entire contracted disk.** The minimum is $H-Sh+(Sh-r)\cos(q/h)$. It occurs at $v=0,\ |\ell|=q$ (for $h=1$ the whole material rim gives the same minimum). Indeed at fixed $v$ the smallest height occurs at the material boundary. On that boundary $\ell'=-\tan v\cot\ell$ for $0<v<q$. Direct differentiation gives
$$
 {1\over \tan v}{d\over dv}\log[D(v)\cos(\ell(v)/h)]
 ={\tan(\ell/h)\over h\tan\ell}-1-{r(1-h^2)\over d(v)D(v)}.
$$
Convexity of $\tan$ on this interval bounds the first term below by $h^{-2}$. The remaining inequality $dD\ge rh^2$ is equivalent to $Sh\cos v\,d(v)/(1+h^2\cos^2v)\ge r$. On setting $s=\cos v$, the factor $s/(1+h^2s^2)$ and the positive factor $d(v)$ both increase with $s$ on $[\cos q,1]$. At $s=\cos q$ the squared expression divided by $S^2\cos^2q$ becomes $x[1-(1-\cos^2q)x]/(1+\cos^2q\,x)^2$ with $x=h^2$. Its derivative has the sign of $1-(2-\cos^2q)x$. The minimum is therefore at one of the two endpoints. Arb gave the respective strict lower bounds $.3622970$ and $.3442237$, both above $r$. The resulting strictly lower level
$$
 Z_1=H-Sh+(Sh-r)\cos(q/h+.012)
$$
allows the whole material disk to remain on an unchanged open side of a center-surface joint. At the initial augmented cut the directed bounds on $|X|$, $|C|+r$ and $|C_y|+r$ were respectively $1.471527$, $1.487771$ and $.734530$.

**What the center calculation tested.** The lower boundary was the physical inward parallel of the saved wide shoulder through ring 23. Its original material rim had center heights $.11151840$ to $.18170159$ on 2,048 samples. The lower plane was $Z_0=.192701580008455$. The central support used 13 fifth-degree radial spline coefficients by 17 symmetric cubic angular coefficients. Its positive horizontal radius and one-sided acceleration bound were imposed on spline controls. For a center support $c$, the outward offset has physical height $z-r c_z/\sqrt{1+c_z^2}$. The available complete two-sided tube criterion requires the height derivative through distance $2r$ to be positive everywhere. In each physical joint a quintic joined the actual donor support and the finite net over width $.048$, with an open donor subinterval. Differentiating this actual mixture contributes $2w'(c_z-h_z)+w''(c-h)$ in addition to the mixture of second derivatives. These terms matter even when the two boundary positions differ by less than $.001$.

| Time | Central acceleration control bound | Minimum measured $1-2r(c_z/\sqrt{1+c_z^2})_z$, two grids | Peak $|\kappa|$, two grids | Maximum outward penetration, two grids |
|---|---:|---:|---:|---:|
| 0 | 1.04844 | −4.82133 / −4.80088 | 2150.08 / 538.49 | .01335 / .01385 |
| .25 | 1.07110 | −8.50279 / −8.94141 | 1100.60 / 1520.61 | .04159 / .04496 |

The principal curvatures above use the actual outer point $C+rN$ and its differentiated tangents and normal. Both grids gave positive inward penetrations as well. The material references were the actual initial first forms on their respective grids. At the quarter time the measured upper relative eigenvalues were $2.69\cdot10^6$ and $1.67\cdot10^5$, a consequence of severe distortion near the outer parallel's folds. These failures concern this concrete reattachment. The central net alone only controls the middle portion, and the three scalar displacement screens on the fitted ports left positive finite margins where their upper bounds were finite.

[Official run 47497536613, job 145603917064](https://github.com/Rogerhu12/math-research-public/actions/runs/47497536613/job/145603917064) saved three complete sets of fitted center controls, four outer material fields, and two actual initial first forms. The third-time physical inverse reached a residual of $.00137911$ in height and $.00009774$ in angle and stopped. Later times were unevaluated. The preserved archive is artifact 15922903250 with SHA-256 <code>64eb85b4f1fa902d9c92503ade0ecb3856b65d56764fb56c5dbcb3614e47dbbc</code>. Continuous reach of any completed widening bridge and a common metric at the required tolerance remain open.
