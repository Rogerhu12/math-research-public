# R1707. A nonrotational polar disk entering a full cone with independently bendable windows

**Proved.** We construct a regular pole, an entire disk of strictly positive curvature away from the last latitude, and the ensuing intrinsically flat cone. The first and second forms match around the complete latitude. At each of $m$ glancing points a whole tangent line on the cone admits a free cylindrical continuation. The number $m$ can be any integer at least three. For $m=3$, the width of the admissible cone in the development, divided by its initial developed radius, can be taken arbitrarily close to $.8$ from below. This is a new metric. In particular the constraints in R1629 for the earlier fixed cone are not used as attachment data.

## Choosing the metric and the extrinsic data together

Use meridian distance $s$, angular coordinate $u$ of period $2\pi$, and $dx=ds/r$, so the metric is $r^2(dx^2+du^2)$. As in R1705, put $p=r_s$, $P=p_x$, and write the second form in the orthonormal frame $E,T$ as $r^{-1}(L,M;M,Q)$, with normal $N=E\times T$. The Gauss and Codazzi equations are
$$
 P=M^2-LQ,\qquad Q_x=M_u+pL,\qquad M_x=L_u-pM .
 \tag{1}
$$
Take
$$
 Q=a+b\cos(mu),\qquad M=\rho b\sin(mu),\qquad
 L=\rho^2(a-b\cos(mu)),\qquad \rho=(1-r^2)^{-1/2}.
$$
Here $\rho$ is a shape parameter, not a tube radius. With $a=A r\rho$ and constant $A>0$, the necessary equations reduce to
$$
 r_x=pr,\qquad p_x=\rho^2(b^2-a^2),\qquad
 b_x=(m\rho-p\rho^2)b .
 \tag{2}
$$
Indeed $\rho_x=p\rho(\rho^2-1)$ and $a_x=p\rho^2 a$. These relations verify all the harmonics of (1). The shape has finite angular degree on this first disk, which is permitted by the open boundary. No such restriction will be put on the cone.

We require at the last latitude
$$
 b=a,\qquad p=m/(2\rho).
 \tag{3}
$$
These equations imply $P=P_x=0$. To obtain a true pole as well, set
$$
 z=\rho^2-1,\qquad f=b/a,\qquad Y=p^2 .
$$
Using $z_x=2p z(1+z)$ gives
$$
 Y_z=A^2(f^2-1),\qquad
 (\log f)_z=\frac{m/(2\sqrt{Y(1+z)})-1}{z}.
 \tag{4}
$$
Put $z_*=m^2/4-1>0$ and choose $z_c>z_*$ sufficiently close to it. Solve backwards from
$$
 Y(z_c)=\frac{1+z_*}{1+z_c}=Y_c,\qquad f(z_c)=1 .
$$
For all $A^2\in[0,\delta]$ with fixed sufficiently small $\delta>0$, the product $Y(1+z)$ increases strictly, $Y_c\le Y\le Y_c+\delta z_c$ and $0<f<1$ on $0<z<z_c$. Indeed while these bounds hold, the derivative of the product is at least $Y_c-\delta(1+z_c)>0$, so (4) makes $f$ strictly smaller than one going backwards. The bounds continue to zero and $f$ tends to zero there. Dependence of $Y(0)$ on the parameter and terminal data is continuous by the uniform bound on $Y_z$ and ordinary continuous dependence away from zero. When $A=0$ the initial value $Y(0)=Y_c$ is too small, while at $z_c=z_*$ and $A^2=\delta$ it exceeds one by integrating $1-f^2$. Thus for every sufficiently close $z_c>z_*$ there is a positive choice with $Y(0)=1$. The choices tend to zero as $z_c\downarrow z_*$, since no positive limit in that compact interval works at $z_c=z_*$. This gives a family of actual inputs. Once chosen, all its data remain fixed during any movie.

## The pole and exact closure of the angular circuit

With $Y(0)=1$, (4) gives
$$
 f=z^{m/2-1}g(z),\qquad 0<g(0)<\infty
$$
by integrating the bounded remainder after subtracting $(m/2-1)/z$. The functions are smooth at zero. To see this, $f^2=z^{m-2}g^2$ is continuous there, hence $Y$ is $C^1$. In the equation for $g_z/g$ the numerator $m/(2\sqrt{Y(1+z)})-m/2$ is divided by $z$, giving a continuous function. This raises $g$ to $C^1$ and repeats at every order.

Consequently $s=\int_0^r dr/\sqrt Y$ is a smooth odd function of $r$ at zero with derivative one, and the metric is regular in the Cartesian polar chart. For the immersion use the frame equations
$$
 \begin{array}{lll}
 E_x=L N,& T_x=M N,& N_x=-L E-M T,\\
 E_u=pT+M N,&T_u=-pE+Q N,&N_u=-M E-Q T .
 \end{array}
$$
Integrate in $s$ from the pole with $E=e(u)=(\cos u,\sin u,0)$, $T=e'(u)$, $N=h=(0,0,1)$ there. The meridian coefficients $L/r,M/r$ are continuous to the pole with smooth $u$ dependence. Compatibility (1) implies that the angular equation errors solve the homogeneous frame system in $s$ with zero initial values. Integrate $F_s=E$ from a common origin. The angular equations give $F_u=rT$. This proves the position and frame periods without an unverified holonomy assumption.

In the Cartesian chart $s e(u)$ the first derivatives tend to the horizontal coordinate vectors since $E,T$ approach the radial and angular frame and $r/s\to1$. The second form tends to $A$ times the Euclidean form because $m\ge3$, $\rho\to1$ and $b/r\to0$. With the continuous metric connection this gives continuous limits of the Cartesian second derivatives and a $C^2$ regular pole. The determinant is positive up to the last latitude since $b<a$. As $z_c\downarrow z_*$ the disk tends to a plane disk in $C^2$ after rescaling its parameter interval to fixed length. Indeed $A\to0$, $\rho$ stays bounded and all normalized shape entries tend uniformly to zero. Also $1-p=O(A^2 r^2)$ and $r_{ss}=O(A^2r)$ by (2), so the Cartesian metric connections tend uniformly to zero. The frame integration and the second derivative formula prove the asserted convergence. In particular these disks are embedded for sufficiently close choices.

## The developed cone and its ruling lines

Use $p,\rho,r$ for their terminal values from now on. Continue with constant $r_s=p$ so that in the development the initial circle has radius $R=r/p$ and polar angle $\theta=p u$, with total angle $2\pi p$. At the seam the second form is positive of rank one. In each sector $|\theta|<\pi/(2\rho)$ about a maximum of $Q$, choose the kernel vector pointing outwards,
$$
 V=E\cos\omega-T\sin\omega,\qquad
 \omega=\arctan(\rho\tan(\rho\theta)).
$$
Here $|\omega|<\pi/2$ and the notation refers to the sector centred at $u=0$. Use identical formulas in the other sectors by subtracting the centre angle. In plane development the absolute direction of this vector is $\alpha=\theta-\omega$. Its derivative is
$$
 \alpha_\theta=-\frac{(\rho^2-1)\cos^2(\rho\theta)}
                         {\cos^2(\rho\theta)+\rho^2\sin^2(\rho\theta)}
                =-(\rho^2-1)\cos^2\omega .
 \tag{5}
$$
Let $W=E\sin\omega+T\cos\omega$ and $C(\theta)$ be the seam. Because $V$ is in the kernel, $V_\theta=\alpha_\theta W$ in space as well. Continue by
$$
 F=C(\theta)+t V(\theta),\qquad t\ge0 .
$$
The two tangent vectors are $V$ and $R\sin\omega\,V+J W$, $J=R\cos\omega+t\alpha_\theta$, exactly as in the plane development. In particular this is a true isometry wherever $J>0$. Its normal remains $N(\theta)$. Its only nonzero normal curvature in the $V,W$ frame is the initial one in direction $W$ multiplied by
$$
 \frac{R\cos\omega}{J}=
 \left(1-\frac{(\rho^2-1)t\cos\omega}{R}\right)^{-1}.
 \tag{6}
$$
This follows by differentiating $N$ in the two coordinates. Thus the entire two-jet agrees at the seam.

On a circle of developed radius $R+v$ we have
$(R+v)^2=R^2+2Rt\cos\omega+t^2$, so $t\cos\omega\le v$. Equations (5) and (6) apply on every fixed closed strip
$$
 0\le v\le h_*<R/(\rho^2-1).
 \tag{7}
$$
At fixed $v>0$ the developed output angle increases strictly with $\theta$, by $J>0$ and the positive radial derivative along a ray. At the two sector ends it limits to $\pm(\pi/(2\rho)-\arccos(R/(R+v)))$. Thus these ruled parts are disjoint in the material cone. The remaining region about each common endpoint is precisely the portion beyond the tangent line to the inner circle at that endpoint. This also proves that these open regions are disjoint. At equality in (7) the middle ruling reaches its first zero of $J$.

## Independent cylinders with matching two-jets

At a contact of the inner circle with its tangent line, use plane coordinates $w,y$ outward perpendicular to the line and along the line, respectively. Let $C_0,E_0,T_0,N_0$ be the spatial seam data there. At either edge of the ruled construction the limiting spatial placement along the line is $C_0+yT_0$ and the whole frame is constant along it, since the two limiting rulings point along $\pm T_0$. As the contact is approached, $\cos\omega\to0$ and the multiplier in (6) tends to one uniformly for bounded $t$. The limiting second form on the line thus has only the $ww$ coefficient
$$
 k_0=L/r=2 A\rho^3 .
$$
Fill the rest of each window $w\ge0$ by
$$
 F=C_0+yT_0+
 E_0\int_0^w\cos\beta(a)\,da+
 N_0\int_0^w\sin\beta(a)\,da,
 \qquad \beta(0)=0,\quad\beta'(0)=k_0 .
 \tag{8}
$$
Every $C^1$ choice of $\beta$ is allowed and the choices are independent at different windows. This is a flat isometry with exactly the same first and second forms and frame on the joining line. The two limiting derivatives in the regular plane chart agree even at the contact point by (6) and continuity of the seam tensors. Together with the polar construction this gives one spatially $C^2$ immersion, including around all angular periods. Continuous changes of the angle functions in $C^1$ give strong spatial $C^2$ continuity.

For $m=3$, $\rho\to3/2$ and the right side of (7) divided by $R$ tends to $.8$. In units $R=1$, on any fixed smaller strip the ruled parts converge in $C^2$ to their plane developments as $A\to0$. The frame convergence follows from the seam frames and the ruled formula. The second derivatives follow from the bounded multiplier (6) and the vanishing seam curvature. At the tangent lines the joining bounds hold uniformly. Thus (8) allows a nonzero limiting cylindrical bend while keeping the physical pole and the exact metric in every member. Taking merely $\beta=k_0w$ everywhere gives a full disk arbitrarily close to a plane disk, hence embedded. Larger motions require their own normal and registration estimates. No second attachment or closed surface is claimed here.
