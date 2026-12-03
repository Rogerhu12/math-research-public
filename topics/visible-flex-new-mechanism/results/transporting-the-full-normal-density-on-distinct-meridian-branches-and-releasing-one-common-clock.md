# Transporting the normal density separately on every monotone meridian branch

**Proved for the stated ordered end data and positive clocks. The full embedding and metric problem remains open.**

Use the registered normal longitude of the [positive receiver](R938-a-positive-latitude-density-for-every-slope-of-a-fixed-meridian-with-both-noncircular-end-jets.md). The free Dirichlet-cap run [located the main defect](../notes/R938-actual-free-Dirichlet-caps-on-the-returned-meridian-and-the-negative-slope-recrossing.md) at an interior return to zero slope. The following new interpolation allows two visits to have entirely different material densities and normal heights. A simple positive transport controls an angular derivative divided by the density even when the initial density is sharply concentrated.

## A half-branch joining an arbitrary density to the uniform one

The angular period below is $\pi$. All angular functions extend by the two material mirror symmetries. Let $f>0$ be an even, smooth periodic density of mean one and $U'=f$, $U(0)=0$. Then $U(\alpha)-\alpha$ is odd and periodic. Take any $\gamma>0$, for example $1/8$. Let $b(c)$ be the probability density of $\gamma$ plus four independent uniforms on $[0,\pi]$. With $m=\int c b(c)\,dc$, put $d\mu=c b(c)dc/m$. The speeds lie in $[\gamma,C]$, $C=\gamma+4\pi$. Write $E$ for integration against this one probability measure. For $0\le t\le1$ define
$$
 W(t,\alpha)=E\frac{U(\alpha+ct)+U(\alpha-ct)}2,\qquad
 J=W_\alpha,\qquad
 Q(t,\alpha)=E\frac{U(\alpha+ct)-U(\alpha-ct)}{2c}.
$$
The functions $W-\alpha$ and $Q-t$ are respectively odd and even with zero angular mean. $Q_t=J>0$. Moreover
$$
 |Q_\alpha|\le J/\gamma,\qquad |W_t|\le C J,\qquad
 |W-\alpha|\le\|U-\operatorname{id}\|_\infty .
 \tag{1}
$$
Both inequalities follow directly by replacing the difference of the two positive shifted densities by their sum. Thus the derivative of the inverse angular label, $-W_t/J$, stays bounded independently of the maximum or minimum of $f$. At $t=0$ one has $J=f,J_t=0,Q=0$. At $t=1$ one has **pointwise**
$$
 W=\alpha,\quad J=1,\quad J_t=J_{tt}=0,\quad Q=1 .
 \tag{2}
$$
Indeed the Fourier transform of $b$ has a zero of order four at each nonzero frequency $2k$, by the four identical uniform factors. The endpoint formula for $J$ uses $cb(c)$, for $J_t,J_{tt}$ it uses $c^2b(c),c^3b(c)$, and for $Q$ it uses $b(c)$. The zero mode gives the displayed means. The computation first holds for trigonometric polynomials and then by convergence in $C^2$ for smooth $f$. In particular $0<Q<1$ in the open interval. The same formulas can be integrated against the original material variable instead of truncating the high Fourier modes of $f$. On an angular integration interval $y=\alpha\pm ct$, $f(y)dy=dU(y)$ and the weight is a piecewise polynomial in $(y-\alpha)/t$. Split at its fixed knots, use the increasing primitive $U$ at the endpoints, and revert to the point evaluation at $t=0$. No inverse curvature bound enters (1).

## Full branches and both physical end jets

Take ordered radial breakpoints with slope values $v_i$ strictly monotone on each open piece; repeated nonconsecutive slope values are allowed. At each endpoint prescribe even $Y_i(\alpha)$, $\langle Y_i\rangle=v_i$, with $|Y_i|<1$, and a positive mean-one density $j_i$. Assume
$$
 q(\alpha)=(Y_{i+1}-Y_i)/(v_{i+1}-v_i)>0
$$
on the whole circle of that branch. One explicit choice is $Y_i=v_i,j_i=1$ at intermediate turning points, $Y_0=0,j_0$ the true marked waist, and $Y_B$ the actual positive disk height. The last branch then needs the strict pointwise ordering with $Y_B$. This condition is checkable and must be imposed when choosing the last turn; for example a last negative turn and positive $Y_B$ suffice. Use $\xi=\int_0^\alpha q(a)da$, an odd increasing lift of degree one. With $w=(v-v_i)/(v_{i+1}-v_i)$, apply the half-branch to $f_L(\xi)=j_i(\alpha)/q(\alpha)$ and $f_R(\xi)=j_{i+1}(\alpha)/q(\alpha)$. Both have mean one in $\xi$. Define
$$
 (j,Y)=\begin{cases}
 (qJ_L(2w,\xi),Y_i+\frac12\Delta v\,qQ_L(2w,\xi)),&0\le w\le\tfrac12,\\
 (qJ_R(2-2w,\xi),Y_{i+1}-\frac12\Delta v\,qQ_R(2-2w,\xi)),&\tfrac12\le w\le1 .
 \end{cases}
$$
At the midpoint (2) gives identical $j=q,j_w=j_{ww}=0$ and identical $Y=(Y_i+Y_{i+1})/2$. Every full latitude has $\langle j\rangle=1$, $Y_v=j$ and $\langle Y\rangle=v$. Each $Y$ lies between the two *actual pointwise* end heights. The true $j_0$ can be arbitrarily large and does not force a common tiny slope layer anywhere along another branch. In the first branch with $q=1$, (1) bounds $|Y_\alpha|/j\le|\Delta v|/(2\gamma)$ and $|A_w|/j\le 2C$, where $A=\partial_\alpha^{-1}(j-1)$ is fixed by odd symmetry. These are upper bounds for the indicated ratios and do not assert a small shape operator. In particular $v_s j/r$ still matters.

At the terminal actual disk the required slope derivative is $j_v=\sigma_\alpha/v'_B$. Here $\sigma$ is the odd inverse normal longitude velocity at fixed Gauss angle, and the splice assumes $v'_B\ne0$. The disk has a strict margin $\min j_B>0$. On the last normalized branch add to $j$ the field
$$
 -\eta\Delta v\,(\sigma_\alpha/v'_B)h((1-w)/\eta),\qquad
 h(z)=z(1-z)^3(1-3z)\quad(0\le z\le1),
$$
zero for $w<1-\eta$. It is $C^2$ at the cut, $h(0)=0,h'(0)=1$ and $\int_0^1h=1/20-3/60=0$. Thus $j_v$ at the disk has the required value, all angular means and the full $Y_B$ are unchanged, and $Y$ is always recovered by the true branch integral. Choose $\eta>0$ once, small enough that the increment is below half the positive minimum of the unperturbed $j$ in a fixed terminal neighborhood. The choice depends on local disk data. At a simple interior turn, $v_s=0$ and $j_v=0$ on both sides; $j,j_s,j_{ss}$ and $Y,Y_s,Y_{ss}$ match for $v\in C^2$. A nonsimple turn with the same jets needs no change. The first waist endpoint has $j_v=0$ as required. More general intermediate data need strictly positive $q$ on each adjacent branch. Put $P=\partial_\alpha^{-1}(Y-v)$ with the same odd gauge. These formulas give the original terminal $A,P,A_s$ and retained input $j_0$, including at an interior visit to $v=0$ distinct from the initial waist.

## Releasing one clock shared by all phases

For any such fixed three-phase field in parameter $x$, use the positive unknown $d(x)=(ds/dx)/p$, common to all phases. One then has
$$
 p=R\exp\!\left(-\int_0^x v d\,dx\right),\quad s=\int_0^x p d\,dx,
 \quad\int_0^1 v d\,dx=\log(R/P_B).
$$
The true spherical two-jet fixes $d(1)=v_x(1)/(P_B v'_B)>0$. At the waist require $v(0)=v_x(0)=0$ and a positive finite $d(0)$. If a whole prescribed open collar is retained, use its original $d$ there. These are exact requirements on the newly selected common metric. Merely changing the speed in the old material coordinates would change the coefficient of $dx^2$.

Write $r=\sqrt{1-Y^2}$, $\phi=vA-P$, $L=r\cos\phi+Y_\alpha\sin\phi/r$, $M=-r\sin\phi+Y_\alpha\cos\phi/r$ and $G=L A_x-j^2v_x\sin\phi/r$. In the notation of the earlier [torsion and polar-rim result](R938-one-Dirichlet-to-Neumann-mismatch-measures-both-complete-polar-rim-shape-traces-and-the-registered-spatial-seam.md), $u=\alpha+A$, $X_u=p e$ and $X_s|_u=f$ for an isometric immersion. Here $e=\cos\phi\,e_\alpha+\sin\phi\,b$ and $f=-\sin\phi\,e_\alpha+\cos\phi\,b$, with $b=-Y e_r+r e_z$. The original torsion is $T=pL A_s|_\alpha-pj^2 v_s\sin\phi/r+M$. Since $s_x=pd$, one has $dT=G+dM$. Also $u_x|_\alpha=A_x$, whence $X_x|_\alpha=pd f+pA_xe$ and $X_x|_u=pd f$ when the field really integrates. With $T\ne0$, only the former right hand side is used to define a trial by integration; equality of $X_u$ to $p e$ must be measured. The whole torsion condition is $G+dM=0$. With a positive angular measure and positive weights for the three phases, project at fixed $x$ in their direct sum. If $\langle M,M\rangle>0$ the unique unconstrained least-squares value is $-\langle G,M\rangle/\langle M,M\rangle$. The orthogonal residual is a pointwise necessary test for *every* common clock with these angular data. If $M$ vanishes, $G$ must vanish as well. A nonpositive projected clock excludes the exact cancellation unless both fields vanish. No pointwise minimizer alone imposes the endpoint integral or positive physical height and length budgets.

In a spherical orthonormal frame, the two columns of $p\,dN$ on unit material directions are
$$
 E=(r/j,Y_\alpha/(rj)),\qquad F/d=(-A_x r/j,v_xj/r-A_xY_\alpha/(rj))/d .
$$
For a prescribed shape budget $B$, if $|E|<Bp$, positive semidefiniteness of the two-dimensional Gram complement is equivalent to
$$
 d^2\ge\frac{|F|^2+(E\cdot F)^2/(B^2p^2-|E|^2)}{B^2p^2}.
$$
At equality $|E|=Bp$ one needs $E\cdot F=0$ and $|F|\le dBp$. If $|E|>Bp$ no clock at that radius can work. This test, the angular projection, and the two terminal jets precede real integration of $X_x=p d f+p A_x e$ at fixed $\alpha$, and of the actual three spatial moments. A nonzero torsion, a failed disk position or second form, and a reach or diameter failure in the resulting closed position all remain independent obstructions. The transport alone asserts neither immersion with the prescribed metric nor a closed motion.
