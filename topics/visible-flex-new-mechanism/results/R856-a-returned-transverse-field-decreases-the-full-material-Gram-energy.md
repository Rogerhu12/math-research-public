# R856. A closed transverse correction that decreases the complete material Gram energy

R832 translates true latitude circles to annul three moments on two separated eligible intervals. Its two rates vanish throughout the later fillet interval used here. Its separate return carries an actual residual. R839 studies transfer between boundary circles of an elliptic annulus. Here the coordinates of the R743 material are fixed and the measured objective is the squared norm of the **whole** metric defect, including its radial term. Only two components of a translation are free. A nonzero finite improvement is proved below for a nonplanar full-phase input whose transverse center was initially constant. This conclusion leaves the common metric, physical shell and uniform tolerance tests in the topic's open problem outstanding.

## 1. Return with fixed axial position and a finite decrease

Take a closed subinterval of the true source fillet with coordinates $(u,s)$, $s$ the original periodic arclength of period $P$, and source metric $du^2+h(u,s)^2ds^2$. Write a real $C^2$ annular position as $B=(X,Y)$, $Y\in\mathbb R^2$. Put $U=Y_u$, $S=Y_s$, $e=|B_u|^2-1$, $f=B_u\cdot B_s$, $g=|B_s|^2/h^2-1$. With the actual source area form the three-component objective is
$$
 \mathcal J(B)=\iint (e^2+2f^2/h^2+g^2)\,h\,ds\,du .
$$
Its normalization is the Frobenius norm in an orthonormal source frame. Replacing $h\,ds\,du$ by the fixed coordinate rule $ds\,du$ removes the leading factor $h$ in the integrals below. The stated proof works with either specified positive fixed measure.

Fix $0\le w\le1$ supported strictly inside the fillet with positive integral. Choose it smooth, with zero traces at both boundaries. Integrate over full original circles and set
$$
 D(u)=\int_0^P h(eU+ fS/h^2)\,ds,\quad
 \bar D={\int wD\,du\over\int w\,du},\quad
 v=-w(D-\bar D),\quad c(u)=\int_{-\infty}^u v(t)\,dt .
$$
Then $D$ is $C^1$, $c$ is $C^2$, and $\int v=0$ gives $c=0$ on both hard radial open bands. All six original position jets match on these bands. At every original label $B_t=(X,Y+tc)$ keeps $X$ and $|B_s|^2$ exactly. It also keeps the original mixed circulation $\int f\,ds$, since $\int S\,ds=0$ at each $u$. The changes in the unnormalized radial and mixed components are $2tU\cdot v+t^2|v|^2$ and $tS\cdot v$. The full energy difference is the following **exact polynomial** for every real $t$:
$$
 \mathcal J(B_t)-\mathcal J(B)
 =-4Gt+t^2A_2+t^3A_3+t^4A_4,\qquad
 G=\int w|D-\bar D|^2\,du ,
$$
$$
 A_2=\iint h[4(U\cdot v)^2+2e|v|^2+2(S\cdot v)^2/h^2],\quad
 A_3=4\iint h(U\cdot v)|v|^2,\quad A_4=\iint h|v|^4 .
$$
Here and below unsigned double integrals use $ds\,du$. The linear coefficient follows by replacing $D$ with $D-\bar D$ in $\int D\cdot v$. Whenever $G>0$, every
$$
 0<t\le \min\{1,\,2G/(|A_2|+|A_3|+A_4)\}
$$
decreases the objective by at least $2Gt$. At $G=0$ no transverse translation supported where $w>0$, returning to zero at both ends, has nonzero first variation of this objective. A negative quadratic direction, a different support, or a deformation of the latitude shape remains possible. This calculation does not assign a pointwise sign to the radial defect or imply descent of its maximum.

## 2. A nonplanar whole-phase input with a strict uniform test

Use the rigid image of the R743 fillet on $I=(.643,.711)$ within the R850 true-profile installation region. The reference is $(x(u),O_\lambda+\gamma(s)-v_0(u)N(s))$, with one fixed transverse rotation of $\gamma,T,N$ at each phase. In this formula the reference curve is centered at its half-turn center. Here $0<x'=\cos\theta$, $0<v_0'=\sin\theta$, $x'^2+(v_0')^2=1$, and $hT$ is the angular tangent. The transverse center $O_\lambda$ is constant in $u$. Source compactness and the positive parallel-curve margin give $\min_{\bar I,s}h>0$. Its half-period symmetry gives $T(s+P/2)=-T(s)$, $N(s+P/2)=-N(s)$ and $h(s+P/2)=h(s)$.

Choose a nonnegative, nonzero smooth angular bump on a proper open subarc of one actual curved U on which $N\cdot n_*>1/2$ for some unit vector in the rotated frame; extend it with the opposite sign to the opposing U and by zero elsewhere. Call this signed function $\chi$. Take $u_*=(.643+.711)/2$, a nonnegative smooth radial $\psi$ compactly supported in $I$ and equal to one near $u_*$, and $L_\lambda(u)=\epsilon\lambda(u-u_*)\psi(u)$. Choose a fixed positive $\epsilon$ with
$$
 \epsilon\max_I|(u-u_*)\psi|\max|\chi_s| <\tfrac12\min h .
$$
Set $X=x+L_\lambda\chi$, $j=(h^2-X_s^2)^{1/2}$ and define the actual transverse position by
$$
 Y=O_\lambda+\int_0^s j T\,dt-\tfrac12\int_0^{P/2} jT\,dt .
$$
The primitive closes exactly because $j$ is half-periodic. Its angular Gram is precisely $h^2$. Outside the support it is exactly the reference, including its two radial jets. On these material subarcs the source labels have the regularity needed for these integrals; the compact modifications meet identical genuine material on both sides. A nonzero wave has an untouched curved U subarc at constant axial value and a wave point at a different axial value. The former gives three noncollinear points, since its transverse derivative there is the original $hT$. Hence each such ring is nonplanar. The input carries no preinstalled transverse center displacement. It joins the genuine unchanged parent off the R850 profile installation with the latter's actual full-metric transition costs.

At $u_*$, $L_\lambda=0$, $L_\lambda'=\epsilon\lambda$, $j=h$ and $j_u=h_u$. Therefore $U=-v_0'N$, $f=0$ and $e=2x'\epsilon\lambda\chi+\epsilon^2\lambda^2\chi^2$. Its even term integrates against $hN$ to zero. The actual full-gradient reading is
$$
 D(u_*)=-2x'\epsilon\lambda v_0'\int h\chi N\,ds\ne0\quad(0<\lambda\le1).
$$
The two signed supports contribute with the same sign in the $n_*$ projection. On a reference interval outside the wave support $D=0$. Choose $w$ positive on both these sets, supported in $I$. Then $G>0$ at every nonzero phase. The quantities $D/\lambda$ extend continuously in $(u,\lambda)$ to $\lambda=0$ by the positive square-root margin and the smooth formulas. After removing the common transverse rotation, the same nonzero contrast holds at zero for this extension. Its weighted variance has a positive minimum $g_0$ on the compact phase interval. Thus $G\ge g_0\lambda^2$. The ratio $(|A_2|+|A_3|+A_4)/\lambda^2$ is bounded there, since $v/\lambda$ is bounded and $Y_u,Y_s,e,h,1/h$ are bounded. A single strictly positive $t$ in §1 consequently gives a genuine finite decrease at all $0<\lambda\le1$, with the identity at zero. Transverse translations preserve the nonplanarity of each ring and its complete material angular metric.

The two R832 translation columns have zero derivative throughout $I$. The family of returned rates above also admits more independent directions than any prescribed finite-dimensional parent has columns: $D$ is nonconstant on an interval, so a component of $D'$ has fixed nonzero sign on an open subinterval. Pick arbitrarily many disjoint smaller intervals therein and choose a positive compact window on each. Every resulting displacement is nonzero, returns to zero, and has disjoint radial support. They are linearly independent. This statement is about admissible complete material fields. A particular sampled correction can lie in the span of the actual retained parent matrix. Its measured rank contribution must then be counted accordingly. The guaranteed new capability is selection of a real closed correction with finite decrease of the full integrated objective, including all angular labels and the return cost.

## 3. Two mixed projections with an exact global return

A separate velocity minimizes a weighted problem involving only the two mixed tangent moments. Use the unweighted $ds$ of R832 and put $M=\int SS^Tds$, $b=\int fS\,ds$. Suppose the transverse curve is regular with perimeter $H$ and nonzero oriented area $A$. For any unit vector $n$, projection variation over a closed period is at least twice its width $d_n$. The area integral, with $n\cdot Y$ centered at its midrange, gives $|A|\le d_n H/2$. Cauchy–Schwarz then gives $n^TMn\ge4d_n^2/P\ge16A^2/(PH^2)$. Define
$$
 \Lambda=-\left(\int w M^{-1}du\right)^{-1}\int wM^{-1}b\,du,\qquad
 v_M=-wM^{-1}(b+\Lambda).
$$
The vector inverse exists on the stated compact regular band and $\int v_M=0$. For the resulting returned translation at amplitude $t$ the change of $\iint f^2$ equals
$$
 -t\int_{w>0}(2/w-t)\,v_M^TMv_M\,du.
$$
On the plateau $w=1$ the two remaining moments are exactly $-\Lambda$ at $t=1$. Simultaneously setting them both to zero everywhere on that plateau requires the actual compatibility $\Lambda=0$. The translation leaves the full mixed circulation invariant for any $\Lambda$. Its radial cost is given by the same true jets as §1. If both rates are used, insert $a v+b_0 v_M$ in the two physical components of §1 before squaring; its complete bivariate polynomial includes every coupled coefficient.

## 4. Finite material and qualification

The same two rates can be constructed from an actual full parent at each original $(u,s)$, using each finite representation's two genuine halves in the same world frame. A reproducible finite implementation can interpolate $D$ by piecewise cubic Hermite data in $u$ (the derivative uses at most the parent's six jets); multiply by the prescribed smooth polynomial window on each panel and integrate the literal represented product. Remove the integral times the same window divided by its total integral. This yields one $C^2$ primitive with exact return in its polynomial representation. Its finite $G$, each rate, and the four coefficients of the actual energy along that represented displacement must be read on each original grid. When needed all four independent positive-descent intervals are intersected. A failed interval, an already stationary work-grid field, or a rank-dependent column is recorded without a new qualification. Evaluating the exact polynomial on a fixed finite grid uses the actual old row values and actual displacement derivatives; using a fitted projected gradient as a certificate for different grid weights is unwarranted.

At zero amplitude all original position jets and their original parameter columns are identical. With an active layer, a parent variation changes $D$ through the product rule in all of $e,f,U,S$ and changes the true radial average and its denominator if the window itself varies. The former recipe uses a window independent of controls. The displacement uses the derivative of that same primitive. The original two meridian poses, reach, held diameter, full-image support and all four error grids remain separate gates on the assembled shell; the descent theorem supplies none of the outstanding uniform $10^{-6}$ or continuous embeddedness assertions. No scientific work or natural parent charge is reported here.
