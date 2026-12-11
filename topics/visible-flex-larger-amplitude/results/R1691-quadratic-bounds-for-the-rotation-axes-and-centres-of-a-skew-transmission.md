# R1691. Quadratic bounds for the rotation axes and centres of a skew transmission

**Proved.** Consider the actual transmission of [R1689](R1689-local-degree-at-a-flat-circular-end-and-the-curvature-cost-of-skew-axes.md), with two freely placed circular ends. Small departures from a rotational frame cannot produce a first-order change of axis through this mechanism, under the weighted hypotheses below. We also control the lateral movement of the centre across a meridian with vanishing radial derivative. There is no hypothesis on the terminal height, coaxiality, or position of the second circle. The calculation uses the complete angular fields.

## Frames from the first harmonics

Take a $C^2$ isometric annulus $F(v,u)$ with metric $dv^2+r(v)^2du^2$, $0\le v\le V$, $r>0$ of class $C^2$, and $u$ modulo $2\pi$. Put $p=r_v$, and assume $p(0)=-1,\ p(V)=1,\ |p|<1$ inside. At each end require a circle parametrized at constant angular speed and the two-jet of its flat continuation. In particular the unit meridian tangent is the negative radial unit vector at the first end and the positive one at the second. Write
$$
 \nu=\sqrt{1-p^2},\quad dx=dv/r,\quad
 E=F_v,\quad T=F_u/r,\quad N=E\times T,\qquad
 L=r l,\quad M=r m,\quad L_0=p_x/\nu ,
$$
where $l,m$ are the meridian and mixed coefficients in the orthonormal frame $E,T$. Use $x=0$ at the start and $x=X_*$ at the end. The reference meridian tangent points from one planar circle toward the other with vertical component $-\nu$.

Use $e=(\cos u,\sin u,0)$, $t=e_u$, $h=e\times t$, and identify the plane perpendicular to $h$ with two coordinates by $\Pi$. Angle brackets denote normalized full-period averages at fixed $v$. Define
$$
 C=\langle F\rangle,\qquad
 G=\frac2r\langle F\otimes e\rangle=2\langle T\otimes t\rangle .
$$
Here $G$ has two columns and the second equality is by integration by parts. Assume $G$ has rank two. Its polar decomposition has the form $G=B|_{h^\perp} S$, where $S$ is a positive definite two by two matrix and $B\in SO(3)$ is uniquely determined. Write $H=B h$ and $\sigma$ for the least eigenvalue of $S$. At the ends $H$ is exactly the **directed** rotation axis, and $C$ the centre. Use the errors in this moving frame
$$
 X=B^TE-(p e-\nu h),\qquad Y=B^TT-t,\qquad Z=B^TN-(\nu e+p h).
$$
Let $\lambda$ be defined by $B^TB_x a=\lambda\times a$ and put $g=\langle|M||Z|\rangle$.

## Two cancellations

In the open interval,
$$
 |H_x|\le\frac{2g}{\sigma\nu},\qquad
 |\lambda\cdot h|\le\frac{2g}{\mathrm{tr}\, S},\qquad
 |\lambda|\le\frac{3\langle|M|\rangle}{\sigma}.
 \tag{1}
$$
Indeed $T_x=M N$ and $\langle T\rangle=0$, so
$$
 G_x=2\langle M N\otimes t\rangle,\qquad
 \langle M N\rangle=0,\qquad
 \nu\langle M e\rangle=-\langle M\Pi Z\rangle .
$$
Use $A=\langle M t\rangle$, the positive quarter rotation of $\langle M e\rangle$. Then
$$
 |G_x^T H|=2|p A+\langle M(Z\cdot h)t\rangle|
 \le 2g/\nu
$$
by $|p||\Pi Z|+\nu|Z\cdot h|\le |Z|$. Differentiate $G^T H=0$ to get the first bound. Codazzi gives $M_x=L_u-pM$, hence $(r\langle M\rangle)_x=0$ and $\langle M\rangle=0$ by the planar end. The lower left minus upper right entry of $\Pi B^T G_x$ is
$$
 (\lambda\cdot h)\,\mathrm{tr}\,S
  =-2\langle M(\nu+Z\cdot e)\rangle ,
$$
giving the second bound. Without the cancellations $|G_x^TH|$ and the same entry difference are each at most $2\langle |M|\rangle$, proving the third. At $C^2$ regularity the Codazzi equation can be taken in distributions by smoothing the immersion in regular coordinates. Testing against the constant or the first angular harmonics gives classical differential identities since the resulting right sides are continuous.

There is an equivalent description of the non-diagonal entries on a negative band $p_x>0$. Relative to the reference unit sphere point $\nu e+p h$, use the orthonormal sphere frame $(p e-\nu h,t)$, and use $(E,T)$ at $N$. The correspondence between these spheres along the band has matrix
$$
 \begin{pmatrix}
 \nu L/p_x&-M/\nu\\
 \nu M/p_x&-rn/\nu
 \end{pmatrix}
$$
with determinant one, by Gauss, where $n$ is the other normal curvature. This follows by differentiating $N$ along $-\nu\partial_p$ and $\partial_u/\nu$. In particular the upper right entry is $-p_x/\nu^2$ times the lower left. Formula (1) uses the extra information that this matrix comes from a **closed** angular curve.

For the centre let $D=\Pi B^T\langle E\rangle-\nu A$. Then $D=0$ at both ends and
$$
 \begin{split}
 |D_x| &\le J,\\
 J&=(|p|+|L_0|+2/\sigma)g
 +|L_0|\langle |X||Y|\rangle+\langle |L-L_0||Z|\rangle
 +3\langle |M|\rangle\,|\langle X\rangle|/\sigma .
 \end{split}
 \tag{2}
$$
To see the cancellation, $\langle Y\rangle=0$ and $\langle (Y\cdot h)t\rangle=0$ by the choice of $H$. Differentiating the position formula for $G$ gives $\langle(X\cdot h)e\rangle=G_x^TH/2$. Expand $N=E\times T$ to find
$$
 \Pi B^T\langle N\rangle
 =-G_x^TH/2+\Pi\langle X\times Y\rangle .
$$
By Codazzi, $\langle L e\rangle=A_x+pA$. In $\Pi B^T\langle E_x\rangle=\Pi B^T\langle L N\rangle$ split $L=L_0+(L-L_0)$ and use these two formulas. On differentiating $D$ the term $\nu A_x$ cancels, as does $-L_0pA$ since $\nu_x=-pL_0$. What remains is
$$
 \begin{split}
 D_x={}&p\nu A-L_0\langle M(Z\cdot h)t\rangle+
 L_0\Pi\langle X\times Y\rangle\\
 &+\langle (L-L_0)\Pi Z\rangle
 -\Pi\big(\lambda\times(-\nu h+\langle X\rangle)\big).
 \end{split}
$$
Use $\nu|A|\le g$ and (1) to obtain (2). No division by $p$ has occurred.

## The actual motion

The following bounds apply when the indicated integrals are finite. At each $v$, with corresponding $x$, set
$$
 \alpha(v)=\int_0^x \frac{2g}{\sigma\nu}\,dx,\qquad
 d(v)=\int_0^v\left[
  \alpha(s)+g(s)+\min\left(\int_0^{x(s)}J\,dx,\int_{x(s)}^{X_*}J\,dx\right)
 \right]ds .
$$
Then $|H(v)-H(0)|\le\alpha(v)$ and $C(v)$ is within $d(v)$ of the initial axis line. Indeed the horizontal component relative to $H$ of $\langle E\rangle$ has norm bounded by $|D|+g$. Projecting instead perpendicular to $H(0)$ costs at most $|H(v)-H(0)|$ since $|\langle E\rangle|\le1$. Integrate $C_v=\langle E\rangle$.

Write $D_0$ for the initial whole diameter. Use the two rigid attachments and compensated rotation through $\theta$ of R1689. The following upper bounds for the identity registration hold on the second rigid piece and the annulus, respectively:
$$
 \begin{split}
 &2|\sin(\theta/2)|\,[d(V)+D_0\alpha(V)],\\
 &2|\sin(\theta/2)|\,[d(v)+r(v)\alpha(v)]
   +2(\pi/\sqrt3)\,r(v)\sqrt{\langle |Y|^2\rangle} .
 \end{split}
 \tag{3}
$$
The first piece stays still. Rotations of the same angle about unit directions $a,b$ through the origin differ in operator norm by at most $2|\sin(\theta/2)|\,|a-b|$. For example the two unit quaternions differ by $|\sin(\theta/2)|\,|a-b|$, and their actions by conjugation have the stated bound by the triangle inequality. The extra translation comes from the distance to the first axis. Every point of the second rigid piece is within $D_0$ of its boundary centre, which is an average of points on the body. On the annulus write $F=C+r B e+W$. The remainder has zero mean, $W_u=r B Y$, and
$$
 \|W\|_\infty\le(\pi/\sqrt3)r\sqrt{\langle|Y|^2\rangle}
$$
by Fourier Cauchy-Schwarz with $\sum_{j\ne0} j^{-2}=\pi^2/3$. The circular part rotates exactly about $H(v)$ when the angular parameter shifts. The two remainder values contribute the last term of (3).

For instance suppose $p$ is increasing, $X_*\le4$, $V\le1.5D_0$, and
$$
 |X|,\ |Y|,\ |Z|/\nu,\ |M|,\ |L-L_0|\ \le\delta=.036 .
$$
Then **$\delta_{\rm mat}<.191D_0$**. Indeed $\sigma\ge1-2\delta=.928$ from the expression for $G$, and $\int L_0\,dx=\pi$. We get
$$
 \alpha\le 8\delta^2/.928<.01118,\quad
 \int J\,dx\le[(2+5/.928)4+2\pi]\delta^2<.04646,\quad
 d<.0536 D_0 .
$$
Here $\alpha$ and $d$ denote the bounds uniform in $v$. The opposite angular positions and the remainder estimate give $r/D_0\le [2(1-\pi\delta/\sqrt3)]^{-1}<.536$. Substitution in (3) proves the claim at every time. Large departures from the rotational frames, especially near a degenerate harmonic plane, remain outside this estimate.
