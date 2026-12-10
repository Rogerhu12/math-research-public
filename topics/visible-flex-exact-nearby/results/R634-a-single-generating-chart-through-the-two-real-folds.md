# A single generating chart through the two real folds

On the [whole longitudinal graph](R634-every-material-parallel-is-a-longitude-graph-of-the-normal.md) use original time $t$ and actual longitude $\varphi$. Write $z=\widehat a\cdot N$, $r=\sqrt{1-z^2}$, $u=(\log w)'$, $k=u'$. The actual body, its symmetric small patch motions and the modified northern locks have odd sector-periodic $f,y$ with
$$
 \theta=\varphi+y,\quad D=1+y_\varphi>0,\quad
 z=u+f_\varphi,\qquad \beta=u y-f,\qquad f_t=k y .
 \tag{1}
$$
The remaining scalar equation for the parallel frame is
$$
 A=r^2\cos\beta+z_\varphi\sin\beta,\qquad
 A y_t=z_\varphi\cos\beta+(k D^2-r^2)\sin\beta .
 \tag{2}
$$
Here $A>0$ on the actual annulus. There is no division by $k$ or $u$.

Use the spherical unit directions of increasing colatitude and longitude $e_b,e_\varphi$. Write
$$
 U=-\cos\beta\,e_b-\sin\beta\,e_\varphi,\quad
 V=\sin\beta\,e_b-\cos\beta\,e_\varphi .
$$
The axial sign gives $|\beta|<\pi/2$, with zero on either mirror. Reflection and winding give the odd lifts of $\beta$ and $y$. The material connection equals the spherical one exactly when $d\beta+z\,d\varphi=u\,d\theta$. Thus $f=u y-\beta$ gives (1), including $z_t=kD$ at fixed longitude. On the original body $r>\sqrt{1-.432^2/(3/4)}>.866$ and $1/11.75<D<1/.037$.

Since $dN=-e_b\,dz/r+r e_\varphi\,d\varphi$,
$$
 -N_\theta\cdot V=\frac{A}{rD}=Q,\qquad
 N_\theta\cdot U=\frac{z_\varphi\cos\beta-r^2\sin\beta}{rD},\qquad
 N_t|_\theta\cdot V=\frac{Ay_t-kD^2\sin\beta}{rD}.
$$
Equation (2) expresses symmetry of the mixed entries. On the original body $Q>1/6.08$ gives $A>.0121$. Conversely the frame from (1) has the required connection and spherical area $-k\,dt\wedge d\theta$. The one-form $w(Udt+Vd\theta)$ has zero tangential curl, and its normal curl vanishes exactly for (2). Its only possible period $\int w V d\theta$ is axial by threefold symmetry and is negated by reflection in the first mirror plane, hence zero. Integration recovers the single-valued isometric immersion.

## Preserving both exact outer collars and large rotational cores

On the original body we can fill (1) with a genuine rotational disk up to $u=.270$ in the south and $u=-.499$ in the north. These bounds refer to the original time orientation. Write $\epsilon=1$ south and $-1$ north, $p=1-\epsilon u$, $Z=1-\epsilon z$. Both increase outward from the respective pole in the true positive collar. At the two real turns the [measured projections](R634-the-true-normal-and-parallel-tangent-frames-fill-both-entire-caps.md) give $|z|<.270,.499$ respectively by $|z|\le\sqrt{1-(a\cdot U)^2/|a|^2}$. They persist in short positive collars. At a cut $p=p_1$ there, $Z_1(\varphi)>p_0$, respectively $.730,.501$, and the mean is $p_1$. On the collar $D_b=Z_p>0$ has mean one.

Take $Z=p$ through $p_0$. Choose nonnegative disjoint end cutoffs $\chi_0,\chi_1$ on $[p_0,p_1]$ bounded by one and equal to one near the respective ends, supported sufficiently close to those ends. Put
$$
 D_*=\frac{Z_1-p_0-\int_{p_0}^{p_1}(\chi_0+\chi_1 D_b)\,dp}
              {\int_{p_0}^{p_1}(1-\chi_0-\chi_1)\,dp},
 \qquad
 Z_p=\chi_0+\chi_1D_b+(1-\chi_0-\chi_1)D_* .
$$
The numerator is positive by compact separation and the two derivatives have mean one. Integrating gives the prescribed $Z_1$ and agrees with the entire actual end germ. Strict increase gives $0<Z<2$ off the pole. Integrate $f_\varphi=z-u$, $y_\varphi=Z_p-1$ with zero value on the first axis. The odd periodic primitives agree with the actual outer ones, vanish on the inner disk and satisfy $f_t=ky$ by angular differentiation and normalization. On the inner disk (2) holds with angular and radial entries $r,-k/r$. Along all mirror radii the two mixed entries of $T=-L^{-1}dN$ vanish by reflection and $\det T=K>0$, hence both diagonal signs remain positive. On a strict positive disk any loss of positivity of the symmetric part occurs only in compact subsets of the intervening open sectors.

## The remaining equation

Off the turns use $u$ as variable so $y=f_u$. Then (2) is
$$
 (k r^2 f_{uu}-f_{\varphi\varphi})\cos\beta
 +\left(k[f_{\varphi\varphi}f_{uu}-(1+f_{u\varphi})^2]+r^2\right)\sin\beta=0.
$$
The principal matrix at a solution has entries $kA,-kD\sin\beta,k f_{uu}\sin\beta-\cos\beta$ and determinant $-kr^2$ by (2). Equation (1) in the original time coordinate is regular at both turns. These constructions impose (1) globally. A solution of the remaining equation may need to change the polar disks, since exact rotational data on an open positive core would force rotationality on the connected positive wing by elliptic uniqueness for the difference of the two Codazzi tensors.
