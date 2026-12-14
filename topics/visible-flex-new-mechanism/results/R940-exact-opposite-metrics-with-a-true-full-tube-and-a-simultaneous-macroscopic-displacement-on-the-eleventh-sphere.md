# Exact opposite metrics with a true full tube and a simultaneous macroscopic displacement on the eleventh sphere

**Proved.** There is a smooth path $Y_q$, $-.369\le q\le .369$, of smooth embedded spheres such that, starting at $q=.369$ and moving downwards,
$$
 \begin{gathered}
      D_0<2.124,\qquad \operatorname{reach}(Y_q)\ge .2125>.1D_0
                                      \quad\text{at every time},\\
      \delta_{\rm mat}>.637454>.30011D_0,\qquad \delta_{\rm E}>0
                                      \quad\text{at }q=-.368 .                \tag{1}
 \end{gathered}
$$
At **every pair of opposite times** the pullback metrics are exactly equal. The same simultaneous displacements as in (1) hold at each $-.369<q\le-.368$. Two whole end intervals $|q|\ge.369-10^{-7}$ of this motion have one common metric within one ppm. The estimates use the true initial diameter and the actual nonlinear curvature and two-sided normal map. In contrast to the [linear estimate on reference ten](R940-the-tenth-reference-meets-both-linear-thresholds-on-the-entire-sphere.md), there is no use of the middle diameter to normalize an endpoint test.

The closed path of metrics here retraces itself. It varies substantially in the middle. The two opposite endpoint images are congruent, and a neighboring terminal time gives the changing image in (1). The missing condition is a common static first form across the entire time interval.

## Actual positions and marks

Use the meridian definition of the [ninth reference](R940-an-exact-second-mode-and-separated-higher-returns-in-the-ninth-rolling-window.md) with $24$ sine terms. For reproducibility, $10^9p_j$ for $j=2,\ldots,24$ are
$$
 \begin{array}{rrrrr}
 490295726&-375171822&-60945177&-66190138&12811262\\
 37033701&-25656526&2712898&-837687&7023323\\
 15258895&-1051320&2197108&-1313145&577146\\
 5193393&-1960491&541795&-1457898&74021\\
 1283683&-533323&716037
 \end{array}
$$
and there is an exact frequency-two zero $u(\pi/2)=0$ in
$$
                  .119545566272<p_1<.119545566278.                           \tag{2}
$$
Write $\alpha=t+\sum_j p_j\sin(2jt)$, $s=\sin\alpha$, $c=\cos\alpha$, $k=\alpha'$, $r(t)=\int_0^t c$, $H(t)=\int_0^t s$ and $z(t)=H(\pi/2)-H(t)$. In the cylindrical orthonormal frame set
$$
  X=(r,0,z),\qquad V=(u\cos2\theta,-u\sin2\theta/2,w\cos2\theta),
                \qquad Y_q=X+qV .
$$
Use the regular equations $u'=sf$, $f'=3ku/(rs^2)$, $w=(rf+3uc/s)/4$ with $w/t^2\to1$ at the north pole. The proof of regularity on both poles, odd reflection of $u$ and even reflection of $w$ through the equator, and the infinitesimal isometry equations are as in reference nine. Hence the exact identity
$$
                g_q=g_X+q^2\langle dV,dV\rangle                            \tag{3}
$$
guarantees immersion and the equality at opposite times. Changing the sign of $q$ interchanges the axes, via a quarter turn and angular relabeling. The south half is obtained by a quarter turn combined with reflection in the horizontal plane. Two vertical mirror planes also hold for every $q$.

Use the four quarter-turn labels starting at $\theta=0$ on $t=.942$ and their four antipodes. Here
$$
            u>.7527453,\qquad w>.4260045,\qquad r>.60,\qquad z>.43.
$$
The upper bounds $u<.7527455,w<.4260046$ ensure $r>.369u$, $z>.369w$. In particular the matrix average $E(XX^\top)-e e' E(VV^\top)$ is positive semidefinite for $0\le e'\le e=.369$, since these two second moments are respectively $\operatorname{diag}(r^2/2,r^2/2,z^2)$ and $\operatorname{diag}(u^2/2,u^2/2,w^2)$. Antipodal pairing negates $X$ and fixes $V$, and both means vanish. For any orthogonal $Q$ and translation $b$,
$$
 E|QY_e+b-Y_{-e'}|^2
 =|b|^2+(e+e')^2(u^2+w^2)+E|(Q-I)X|^2-ee'E|(Q-I)V|^2 .
$$
Taking $e'\ge.368$ proves the marked part of (1). The area from (3) strictly increases with $|q|$ since $dV$ is nonzero on an open set. Thus $Y_e$ and $Y_{-e'}$ have distinct areas whenever $e'<e$. For compact embedded images the infimum Hausdorff distance under rigid motions is then positive, by compactness of rotations and boundedness of relevant translations.

## The exact nonlinear normal and focal test

Write $E=X_t$, $F=X_\theta/r$, $\nu=E\times F$. Put
$$
    b=(3us/2+2wc)/r,\quad d=sf/2,\quad
    x=q\cos2\theta,\quad y=q\sin2\theta,\quad Y=y^2 .
$$
Here $b$ is a scalar independent of the translation above. The two derivatives of $Y_q$ in the reference orthonormal coordinates have components in $(E,F,\nu)$
$$
                      (1,-dy,fx),\qquad(dy,1,-by).                         \tag{4}
$$
These are the restrictions of $T=I+q[\Omega]_\times$, where $[\Omega]_\times$ is cross product by $\Omega$ and
$$
                  \Omega=(-b\sin2\theta,-f\cos2\theta,-d\sin2\theta).
$$
The metric entries and determinant in these coordinates are
$$
 \begin{gathered}
 W=1+d^2Y,\quad T_1=W+f^2 x^2,\quad T_2=W+b^2Y,\quad L=T_2+f^2 x^2,\\
   g_{11}=T_1,\qquad g_{22}=T_2,\qquad g_{12}=-fbxy,\qquad D=\det g=WL .
 \end{gathered}
$$
Let $a=s/r$, $A=3u/(r^2s)$, $M=3(uc/s-rf)/(2r^2)$, $N=-Ark/s$ be the reference angular curvature and the three first variation amplitudes. In the present frame $E=X_t$ the mixed variation has the opposite sign to the northward frame in reference nine. For $\zeta=\sqrt{L/W}$ the exact lower-index second form is
$$
               B_q=\zeta\begin{pmatrix} k&0\\0&a\end{pmatrix}
                   +\zeta^{-1}\begin{pmatrix}Nx&-My\\-My&Ax\end{pmatrix}.   \tag{5}
$$
To verify this, differentiate $dV=[\Omega]_\times dX$. Equality of mixed partials gives
$\Omega_t\times X_\theta=\Omega_\theta\times X_t$. In the frame $(E,F,\nu)$ it forces both derivatives of $\Omega$ to be tangent. Thus the correction $q\,\partial_i\Omega\times X_j$ in the second derivative of $Y_q$ is along $\nu$. Its negative normal component gives exactly the linear shape variation at zero. The unit normal $\nu_q=(TE\times TF)/\sqrt D$ satisfies $\nu_q\cdot T\nu=\det T/\sqrt D=\zeta$ and $\nu_q\cdot\nu=W/\sqrt D=1/\zeta$, giving (5).

For $\lambda=4.7$ it suffices to test positivity of both $\lambda g_q\pm B_q$. The determinants multiplied by $D$ are exactly
$$
 \begin{aligned}
   P\pm R,\qquad
   P&=\lambda^2D^2+L^2ka+W^2(ANx^2-M^2Y),\\
   R&=\lambda\sqrt D\,\big[L(kT_2+aT_1)+
                    Wx(NT_2+AT_1-2MbfY)\big].
 \end{aligned}                                                            \tag{6}
$$
This uses $kA+aN=0$. Both matrices start positive at $q=0$ and are continuous, so positive determinants on the full domain suffice. The check below covers the entire disk by
$$
                   -e\le x\le e,\qquad Y=(e^2-x^2)p,\quad 0\le p\le1 .
$$
This proves an actual uniform operator bound $4.7<1/.2125$ for the moving surface.

## Why an opposite-normal check suffices for the entire path

For every $q$ the computation verifies
$$
    |Y_q(P)-Y_q(Q)|\le .425
                       \quad\Longrightarrow\quad \nu_q(P)+\nu_q(Q)\ne0 .     \tag{7}
$$
This includes points with either sign of $z$. Consider all offsets $Y_q+h\nu_q$ with $|h|\le.2125$. The focal bound makes each an immersion with the same oriented normal. At $(q,h)=(0,0)$ we have an embedding. Follow the straight segment in this rectangle to any other pair of parameters. A first failure of injectivity would have two distinct preimages, by uniform local charts on the compact immersion family. At such a contact the two tangent planes coincide, since a transverse intersection persists for nearby parameters. The normals must be opposite. Indeed the earlier embedded spheres have coherent outward normals. In a common small cylinder around the contact the finitely many local sheets at the contact are graphs over the common plane. There are no further sheets after shrinking the cylinder, by compactness and local injectivity. For all nearby earlier parameters their ordered intersections with a transverse line alternate entrance and exit through the embedded sphere. Thus among the coincident sheets are two oppositely oriented ones. Their original positions differ by at most $2|h|$, contradicting (7).

All the offsets are consequently embeddings, including $Y_q$ itself. If a point at distance less than $.2125$ had two distinct nearest feet, they would lie on the same signed offset. Indeed both open normal segments lie on the same side of the embedded surface and have the same length. This would violate injectivity of that offset. This proves the full reach claim.

## Details of the finite verification

The [standalone program](https://github.com/Rogerhu12/math-research-public/blob/af9cedb1a7d9da9b34a61ecb4489cbcf274633d9/topics/visible-flex-new-mechanism/scripts/r940_the_eleventh_affine_sphere_full_tube_marks_and_exact_opposite_forms.js) uses the following enclosures.

**Meridian and regular zero.** The geometric block is the 8192-step rolling proof of reference ten at central $10^9p_1=119545566$ with the same $10^{-6}$ allowance. The output bounds are $.218$ for the reference reach, $2.046$ for its diameter and $4.487$ for $|k|$. The quarter-node distance test reports minimum squared separation $249180672400$ in truncated microunits. In particular $X$ starts the contact argument as an embedding. The order 22 Taylor integrations at scale $10^{118}$ use the same integer proof as there, including the $5h$ trigonometric enlargement, and add $H'=s$. The sum $\sum(2j)^3|p_j|<1540$ validates the same relative startup allowances at $t_0=10^{-11}$, with $0\le H(t_0)\le t_0^2$. The first two runs use steps at most $\min(t/80,1/350)$ and prove the radial returns at the ends of (2) respectively $>2.6\cdot10^{-12}$ and $<-2.6\cdot10^{-12}$. The third integrates the whole interval (2) with maximum step $\min(t/80,1/500)$, shortening also at all needed radial sample levels. This gives positive $r,s$ from initialization to the equator and the mark bounds above. In particular $1.010253<H(\pi/2)<1.010255$.

The whole-step enclosures give
$$
   |k|,|a|<4.69,\quad |N|<17,\quad
   \max(|f|,\sqrt{b^2+d^2})<3.55,\quad
   \sqrt{u^2+w^2}<.88,\quad r<1.05.                                       \tag{8}
$$
The initial segment before $t_0$ follows from the same startup estimates, including $|A|,|M|,|N|<2.01$ there. The actual focal inequality there follows immediately from (4) and (5) with $k,a$ within $.001$ of $.765$, and $|f|,|b|,|d|<10^{-8}$. The ratio in (3) relative to $g_{.369}$ is bounded in absolute error by $(.369^2-q^2)(3.55)^2$, since $\|dV\|\le|\Omega|\le3.55$ in the reference metric. This proves the stated end-interval estimate. Use the meridian tangent at the equator on $\theta=0$, where $|f|>1.59$ and $g_{11}=1+q^2 f^2$. This exhibits the large metric drift directly.

**Actual diameter.** At fixed $t$, the squared norm of the position is a convex quadratic in $\cos2\theta$, since its leading coefficient is $q^2(3u^2/4+w^2)$. It suffices to check the two meridians, and by convexity in $q$ only $|q|=.369$. The integer tests bound the radius at the start of each step and the equator by $1.061$, using the height enclosure above. On either meridian the acceleration norm is at most $|k|+e(|N|+|kf|)<18$ by (8), as $f'=-N$. The cost between endpoints is at most $18h^2/8\le.000009$. This proves diameter below $2.124$ everywhere.

**Curvature on entire boxes.** There are 2836 radial intervals. On each, represent each of $k,a,A,M,N,f,b,d$ by its first two Taylor terms and an interval for the quadratic coefficient with the base ranging over the full interval. These coefficient enclosures are obtained from the same scaled Taylor recurrences as in the meridian proof. Thus at normalized radial parameter $v$ each value has the form $a_0+a_1v+a_2 v^2$ with $a_i$ in those intervals. For a subinterval $v=m+\rho u$, $|u|\le1$, use midpoints in the constant and linear terms in $u$. Pay the sum of all three coefficient radii plus $|\operatorname{mid}a_2|\rho^2$ for the remainder.

The calculation then uses affine enclosures in three independent unit variables, one each for the radial coordinate, $x$ and $p$. If the enclosure of a scalar is $c+\sum c_i u_i$ with absolute remainder $E$, write $B=\sum|c_i|+E$. On multiplication the constant and linear parts are multiplied through degree one and the new error is bounded by
$|c|E'+|c'|E+BB'$.
For the square root of $D$ put $s_0=\sqrt{c}$. Keep linear coefficients divided by $2s_0$, with error at most
$$
              \frac{E}{2s_0}+\frac{B^2}{2s_0(1+s_0)^2}.
$$
This follows by rationalizing twice, since $D\ge1$ for all the actual inputs. The verifier evaluates (6) and subdivides until both lower bounds are positive. It used 52524 calls with maximum depth 11.

For clarity on the floating arithmetic after the integer step, all coefficient intervals are converted by division of binary64 conversions of integers. For the displayed-scale input sizes the absolute errors in the initial affine data are below the $10^{-10}$ enlargement. In fact the entries of the three scaled coefficient arrays have magnitude below 100, which can also be checked on their integer endpoints. For ordinary affine additions and products the program enlarges the result by $10^{-11}$ times one plus the sum or product, respectively, of the operand absolute bounds $|c|+B$. With binary64 nearest rounding, each of the fewer than 100 operations for a single such enclosure costs at most $2^{-52}$ times its absolute operation scale plus $10^{-300}$. The absolute scales summed through this fixed addition or product formula are bounded by 1000 times the indicated sum or product plus 1000, directly by the triangle inequality. Thus the enlargement covers conversion of constants, all center and slope rounding, and rounding of the radius itself. The square-root routine also checks $s_0>.5$ and $|s_0^2-c|<10^{-12}(1+c)$ up to rounding, and adds $10^{-10}(1+(|c|+B)^2)$ for its remaining arithmetic. Final tests keep more than $10^{-7}$ slack in the affine comparisons.

**All pairs.** By symmetry take $0\le q\le e$. Both material feet are parametrized in the northern first quadrant. Keep the first there and apply one of eight symmetries to the second, namely independent signs of the first two world coordinates and the possible exchange of those two with reversal of the third coordinate. The same orthogonal maps act on the normals. These operations account for every pair.

At level $n$ divide $t,\theta\in[0,\pi/2]$ into $n$ equal intervals each and $q\in[0,e]$ into $n/4$ equal intervals. Use the same time for both feet. The linear speed bound from (3) and (8) in reference units is below $1.68$, so the spatial variation of the position from the cell center is at most $2.45\pi/(4n)$ using $1.68\sqrt{1+1.05^2}<2.45$. The spatial variation of its unit normal is at most $4.7$ times this by the curvature test. For the time changes the bounds are $.88$ and $3.55$ per unit of $q$. The latter follows by differentiating normality and using $\|dV\|\le3.55$ and the least singular value of $dY_q$ at least one. The time half-width is $.738/n$. Thus a single cell contributes less than $2.60/n$ of position variation and less than $11.8/n$ of normal variation.

The radial center values $r,H,u,w,s,c,f,b,d$ are each certified within $10^{-6}$, including the initial short cells. The angular table comes from the integer trigonometric routine. The center uses $1.010254$ for the total height. Formula (4) gives each column within $10^{-5}$ in Euclidean norm from these bounds, by direct substitution with $|s|,|c|\le1$. Their norms are below $1.68$, the exact cross product has length at least one and the numerical normalization checks length above $.99$ and its squared residual below $10^{-11}$. Hence the normalized normal and position have errors below $.0001$ each, including ordinary binary64 evaluation of these short bounded formulas. Each pair is discarded when either
$$
              |\Delta Y_{\rm center}|>.4253+5.2/n,\qquad
              |\nu_{\rm center,1}+\nu_{\rm center,2}|>.0004+23.6/n .
$$
These two strict buffers include the final squared-distance comparisons. Otherwise bisect all five coordinate intervals. The respective numbers of visits at $n=16,32,64,128$ were $2097152,1946144,485248,184256$, with $60817,15164,5758,0$ boxes requiring subdivision. Thus (7) holds over the continuous domain.

The [native verification](https://github.com/Rogerhu12/math-research-public/actions/runs/49225020329) at revision af9cedb1a7d9da9b34a61ecb4489cbcf274633d9 completed in job 151435221197. The program SHA-256 was dc5638add3c0692489e38ecb80e64fdc290ba517d220b559d7cba8eca61fa58e.
