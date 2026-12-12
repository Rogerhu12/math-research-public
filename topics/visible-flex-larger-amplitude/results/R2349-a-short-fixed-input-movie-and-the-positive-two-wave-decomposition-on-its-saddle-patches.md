# R2349. A short fixed-input movie and the positive two-wave decomposition on its saddle patches

**Proved.** The original R2151 movie can be made strictly short wherever its frozen-metric strain is nonzero, by an explicit continuous similarity that fixes its physical initial surface. Its reach still exceeds one tenth of its original diameter. On a regular saddle patch every positive definite metric deficit has a unique decomposition into a slow normal displacement to first order and two strictly positive characteristic wave coefficients. The slow displacement and the two R2238 waves can be added to the same physical position. The identity below gives the extra finite-scale error to charge to R2242. It does not supply a correction on the elliptic or parabolic regions.

### The fixed global short representative

Write $g_t=F_t^*e$ for the R2151 representative, $g_*=g_0$ and $d(t)=\|g_t-g_*\|_{L^\infty(g_*)}$, using the spectral norm. This is continuous by compactness and the time continuity of the spatial first jets. Fix a material point $m$ and take
$$
 X_t=F_t(m)+(1-d(t))(F_t-F_t(m)),\qquad G=X_t^*e.
$$
The same material sphere, initial map, metric and full time interval are used. The eigenvalues of $g_t$ in a $g_*$-orthonormal frame belong to $[1-d,1+d]$. Thus
$$
 (d+d^2-d^3)g_*\ \le E=g_*-G\ \le (3d-3d^2+d^3)g_*.
$$
When $d=0$ the position already realizes the metric. Otherwise $E$ is positive definite. By [R2259](R2259-a-whole-surface-parts-per-billion-metric-bound-on-the-fixed-fine-sphere.md) the upper bound is below $22.202547$ ppb throughout the original movie. Similarities scale reach by their positive linear factor. In view of [R2245](R2245-full-time-curvature-and-reach-of-the-fixed-fine-sphere.md), the new reach is at least $.3308(1-7.400849\,10^{-9})>.330795>.1D_0$. The factor varies continuously, so the original spatial $C^2$ time continuity and embeddedness are preserved.

### The normal displacement and both coefficients

At a saddle point take a $G$-orthonormal principal frame and choose a normal. Put $B=\mathrm{diag}(-a,b)$ for the second form, $a,b>0$, and let $C=\operatorname{cof} B$. The two unit covectors
$$
 v_\pm=(\sqrt a,\ \pm\sqrt b)/\sqrt{a+b}
$$
annihilate the two asymptotic tangent lines, in opposite order. Their unit-trace squares span $C^\perp$. In fact
$$
 \{p\,v_+^{\otimes2}+q\,v_-^{\otimes2}:p,q\ge0\}
 =\{P\succeq0:C:P=0\}.
$$
To see this, a matrix in the indicated plane has diagonal $(as,bs)/(a+b)$, where $s$ is its trace. Positivity is equivalent to $s\ge0$ and $|P_{12}|\le s\sqrt{ab}/(a+b)$. This gives the unique coefficients by $p+q=s$, $p-q=(a+b)P_{12}/\sqrt{ab}$.

To realize a target increment $E$, set
$$
 f=-\frac{C:E}{4\det B},\qquad P=E+2fB.
$$
Then $C:P=0$ because $C:B=2\det B$. For $E=\left(\begin{smallmatrix}x&z\\ z&y\end{smallmatrix}\right)$ one has
$$
 P_{11}=(x+ay/b)/2,\qquad P_{22}=(bx/a+y)/2,\qquad P_{12}=z,
$$
$$
 \det P=\det E+\tfrac14(\sqrt{b/a}\,x-\sqrt{a/b}\,y)^2 .
$$
Thus $E>0$ gives $P>0$ and $p,q>0$. Positive semidefinite $E$ still gives $p,q\ge0$. The normal variation $f n$ contributes $-2fB$ to the derivative of the induced metric, so the sum is exactly $E$ to first order. The formulas are smooth on a regular saddle chart with positive definite deficit. Reversing the unit normal reverses $f$ and leaves the physical normal displacement unchanged. The coefficient size of this operation depends on the separation of the principal curvatures from zero.

### Actual positions and the residual at finite scale

On a smooth saddle chart prescribe $h^2 E_0$ with $E_0=\chi^2 E_1$, where $\chi$ is a smooth compactly supported cutoff and $E_1$ is smooth positive definite near its support. Apply the formulas to $E_1$. In local characteristic coordinates $(u,v)$ the resulting positive tensor is diagonal, so after multiplication by $\chi^2$ its amplitudes can be chosen smoothly as $\chi$ times positive square roots. Write $f_0,P_0$ for the corresponding slow coefficient and positive tensor for $E_0$. Thus $P_0-2f_0B=E_0$. Whenever the two amplitudes obey the cell inequality of [R2238](R2238-two-interacting-asymptotic-waves-with-a-pointwise-gram-identity.md), let $X_h=X+V_h$ be its explicit two-wave position on the original chart, so $g(X_h)=G+h^2P_0+O(h^3)$. Set
$$
 N=h^2f_0 n,\qquad Y=X_h+N.
$$
Writing $f=h^2 f_0$ and $\mathrm{III}(u,v)=\langle dn(u),dn(v)\rangle$, direct differentiation gives the exact identity
$$
 g(Y)-G-h^2 E_0
 =g(X_h)-G-h^2P_0 + df\otimes df+f^2\mathrm{III}
 +2\operatorname{sym}\langle dN,dV_h\rangle.
$$
Indeed $dX\cdot n=0$, $\operatorname{sym}\langle dX,dN\rangle=-fB$, and the two terms in $\langle dN,dN\rangle$ are orthogonal. For fixed smooth slow data the normal-graph square is $O(h^4)$ and the mixed term is $O(h^3)$ since $dV_h=O(h)$. The leading oscillatory curvature is the one from R2238, with an additional $O(h^2)$ change on the compact patch: the first two jets of $N$ are $O(h^2)$, the wave second jets are uniformly bounded and tangent rank is bounded below. All corrections vanish off the cutoff.

For the actual finite $h$ of [R2242](R2242-a-finite-scale-metric-and-curvature-test-for-double-waves.md), with its hypotheses on $X$ and the two waves, the extra metric cost in the $G$ norm is at most
$$
 \|dN\|^2+2\|dN\|\,(10h^2+1.001h).
$$
This follows from its decomposition of $dV_h$ into a tangent map of norm at most $10h^2$ and a normal one-form of norm at most $1.001h$. This cost, the actual new curvature margin, and the conversion to the common $g_*$ norm must be verified on the chosen patches. R2151 is only required to be $C^2$ globally, so the differentiations above apply inside its smooth pieces or on a separately controlled smooth representative. The pointwise positive decomposition by itself gives neither a cover across the parabolic set nor the required whole-movie tolerance.
