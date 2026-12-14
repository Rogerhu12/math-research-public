# A longitude primitive gives closed positions, true strain and both curvatures through two polar disks

**Proved.** The [generating function for the sphere of normals](R940-a-branchwise-generating-function-for-the-sphere-of-normals-reduces-an-entire-rotational-metric-to-one-scalar-closure-equation.md) can be integrated around the orbits. This gives actual positions on the closed material sphere even when the generating differential is not closed. Only one scalar primitive along the pole-to-pole direction is needed, with a freely selectable scalar correction. No integral of a residual divided by the shrinking orbit radius is required. We give the exact normalized first form and the true shape operator of the resulting map. These apply to two independent ends and to a marking parallel of arbitrary intrinsic slope.

## Data and conventions

Use $g=ds^2+P(s)^2du^2$ on the regular cylinder $0<s<L$, $u$ of period $2\pi$. The smooth polar metric has $P>0$ inside, $P(0)=P(L)=0$, $p=P'$, $p(0)=1$, $p(L)=-1$, $K=-P''/P$. The coordinate $s$ increases from the north pole toward the south pole. Write $v$ for an auxiliary longitude. Choose smooth real functions $b,h$ odd and $\pi$-periodic in $v$, with
$$
 u=v+b(s,v),\qquad J=1+b_v>0,\qquad h_s=p'b,\qquad
 j=p+h_v,\quad |j|<1,\qquad \gamma=pb-h,\quad w=\sqrt{1-j^2}.
$$
The conditions at the poles are as follows. On a neighborhood of each pole take these data from a regular isometric polar disk with the given radial metric, both vertical mirrors, and normal longitude a good coordinate on each punctured circle. The frame below is to be the actual oriented frame on each of those disks, up to vertical translation of their centers. We explain possible choices below. There is no reflection assumption exchanging the two hemispheres.

Write
$$
 N=(w\cos v,w\sin v,j),\quad A=(j\cos v,j\sin v,-w),\quad
 B=(-\sin v,\cos v,0),\quad
 E_1=A\cos\gamma+B\sin\gamma,\quad E_2=N\times E_1 .
$$
These are data on the regular cylinder. The frame for the actual map will in general be different. Set
$$
 U=E_1+P b_s E_2,\qquad W=P J E_2 .
$$
Subscripts $s,v$ here and on $h,b,U,W$ hold the other generating coordinate fixed. Later subscripts $s|u$ and $u$ use the material coordinates.

## The whole map and exact metric test

Write $\langle\cdot\rangle$ for the full mean in $v$, and $\mathcal I$ for the unique periodic primitive of mean zero of a function of mean zero. The horizontal components of $W$ change sign under a half turn. Its vertical component $P J w\sin\gamma$ is odd. Thus $\langle W\rangle=0$. Also $\langle U\rangle$ is vertical. For any smooth scalar $\lambda$ vanishing on the chosen polar collars, put
$$
 X(s,v)=\mathcal I W(s,v)+e_z\int_0^s\big(\langle U_z\rangle+\lambda\big)\,dt .                  \tag{1}
$$
Add a constant vertical translation if desired. For the field
$$
 F=\partial_v U-\partial_s W
$$
we have $\langle F\rangle=0$. Define
$$
 Z=-\mathcal I F+\lambda e_z,\qquad z_1=Z\cdot E_1,\quad z_2=Z\cdot E_2,\quad z_3=Z\cdot N.
$$
Then at **material** angle $u$, using the inverse of $v\mapsto v+b$,
$$
       X_{s|u}=E_1+Z,\qquad X_u=P E_2.                                    \tag{2}
$$
Indeed $X_v=W$, and differentiation of (1) gives $X_s=U+Z$. The change of angle subtracts $P b_s E_2$ from this last derivative. On a polar collar $F=0$ by exactness of its prescribed disk, and $Z=0$. Therefore $X$ equals that disk up to translation on its entire collar and extends smoothly over the pole. This proves global closure for (1), with no need to join separately integrated meridian endpoints. Formula (1) respects the mirrors by parity. Immersion holds exactly when $(1+z_1)^2+z_3^2>0$.

In the $g$-orthonormal frame the error of its Gram matrix has diagonal $(d,0)$ and mixed entry $z_2$, where $d=2z_1+|Z|^2$. Its operator norm is
$$
                    \frac{|d|+\sqrt{d^2+4z_2^2}}{2}.                     \tag{3}
$$
A prescribed tolerance $\eta>0$ is equivalent at every longitude to the two *scalar* inequalities
$$
             z_2^2+\eta d\le\eta^2,\qquad z_2^2-\eta d\le\eta^2.
$$
For each latitude these are quadratic inequalities in the one number $\lambda(s)$, with all longitudes sharing it. A pointwise feasible set alone does not guarantee a smooth selection.

## Computing the primitive from one scalar

The identities $d\gamma=p\,du-j\,dv$ and $\langle B,dA\rangle=j\,dv$ imply $E_2\cdot dE_1=p\,du$. Hence
$$
 \partial_u E_1-\partial_{s|u}(P E_2)
      =(P N_{s|u}\cdot E_2-N_u\cdot E_1)N,\qquad
 F=J(P N_{s|u}\cdot E_2-N_u\cdot E_1)N.
$$
Use $q=h_v/P^2$, $\xi=w/P$ and set
$$
 \begin{aligned}
 \mathcal A&=\xi^2\cos\gamma+q_v\sin\gamma,\qquad
 \mathcal B=q_v\cos\gamma-\xi^2\sin\gamma,\\
 D&=\mathcal B-KJ^2\sin\gamma-P b_s\mathcal A .
 \end{aligned}
$$
Direct substitution using $j_s=p'J$ and $v_{s|u}=-b_s/J$ gives
$$
                  F=(P^2D\cos v,\ P^2D\sin v,\ Pj D/\xi).                \tag{4}
$$
In particular no division by $p'$ enters at a parabolic latitude. The only required longitude primitives are of the three multiples in (4). For example the contributions to $Z_x,Z_y$ of a term $D_m\sin(mv)$, $m$ even and positive, are
$$
 \frac{P^2D_m}{2}\left(
 \frac{\cos((m+1)v)}{m+1}+\frac{\cos((m-1)v)}{m-1},\
 \frac{\sin((m+1)v)}{m+1}-\frac{\sin((m-1)v)}{m-1}
 \right).
$$
A term $d_m\sin(mv)$ of $jD/\xi$ contributes $P d_m\cos(mv)/m$ to $Z_z$. The full primitive preserves the factor from inverse angular frequency when passing to the physical strain. The unintegrated scalar error alone is not the Gram error.

## Actual principal curvatures

Put $M=\sqrt{(1+z_1)^2+z_3^2}$ and work where $M>0$. Define the angle $\omega$ locally by
$$
     \cos\omega=(1+z_1)/M,\qquad \sin\omega=z_3/M.
$$
The actual orthonormal frame is $T=\cos\omega E_1+\sin\omega N$, $E_2$, with normal $\nu=\cos\omega N-\sin\omega E_1$. For entries in the order $E_2,T$ the two eigenvalues of the following symmetric matrix are the principal curvatures of (1) in the exterior derivative convention:
$$
 \begin{aligned}
 a_* &=\cos\omega\, (N_u\cdot E_2)/P-\sin\omega\, p/P,\\
 m_* &=(N_u\cdot E_1-\omega_u)/P,\\
 n_* &=(N_{s|u}\cdot E_1-\omega_{s|u}-z_2m_*)/M.
 \end{aligned}                                                          \tag{5}
$$
Indeed $d\nu\cdot T=dN\cdot E_1-d\omega$, $E_2\cdot dE_1=p\,du$ and $X_{s|u}=MT+z_2 E_2$. This also explains why estimating curvature by inserting the prescribed $K$ into a trial Gauss equation can be wrong away from zero residual.

If $N_u\cdot E_2>0$ everywhere and (1) has exactly the metric $g$, then $\lambda=0$ and $D=0$. To see this, (3) forces $z_2=0$ and $M=1$. The true connection gives
$$
      p=(T_u\cdot E_2)=p\cos\omega+(N_u\cdot E_2)\sin\omega.
$$
Near $\omega=0$ modulo $2\pi$ the only solution is $\omega=0$ by the nonzero derivative with respect to $\omega$. This holds on the collars, hence everywhere by openness and closedness on the connected regular cylinder. Thus $Z=0$, and taking mean and derivative in $v$ gives the result.

## End data and a freely placed marking orbit

Two exact nonumbilic end disks can be used, including the [constant-curvature disks cut from a different surface of revolution](R940-a-flared-whole-waist-and-two-unequal-polar-disks-on-one-smooth-sphere-metric-with-both-mirror-returns.md). Only a small polar neighborhood is needed. With both curvatures positive, the horizontal normal at distance $r$ from the pole is $r$ times an invertible positive diagonal map applied to the radial unit vector, up to $O(r^2)$ in the angular $C^1$ norm. Its angle is strictly increasing. Write $u=v+b$ and the actual frame in $A,B$ as above. The rotation angle $\gamma$ vanishes on the first mirror for small $r$, and the two connection formulas give $d\gamma=p\,du-j\,dv$. Consequently $h=pb-\gamma$ obeys the required equations. The symmetry supplies the odd periodic choices for both functions. Reflection and reversal of the radial variable give a southern version.

For example, start with a rotational metric and two exact rotational collars. Strictly nonumbilic disks arbitrarily close to the collars can replace them when $K$ is constant near each pole. In a small fixed collar take the two curvature values close to $\sqrt K$ with product $K$, and exchange the two mirror labels if needed. Formula (5) in the linked disk construction tends smoothly to the round disk there. Take $b$ from each new collar with smooth cutoffs and extend by zero between the cutoffs. To arrange $h_s=p'b$ from both ends observe that $h$ tends to zero at either pole, since $j-p$ tends uniformly to zero and $h$ is odd. Correct $b$ in an interior interval where $p'$ has constant nonzero sign by subtracting
$$
          \chi(s)\int_0^L p'(t)b(t,v)\,dt,\qquad
                  \int_0^L p'(t)\chi(t)\,dt=1 .
$$
Set $h$ by integration from the first pole. This recovers both exact collars. When the changes are small the strict chart conditions on the intervening compact subcylinder persist, provided the original profile has $|p|<1$ in the interior. This correction gives the required generating data. It does not assert that $D$ vanishes in the intervening region.

At any regular latitude let $S,L_1$ be the two signed axial radii and $\Delta$ the height at the first minus that at the second. They can be evaluated without tracking either meridian:
$$
 \begin{aligned}
 S&=P\int_0^{\pi/2}J(j\sin\gamma\cos v+\cos\gamma\sin v)\,dv,\\
 L_1&=P\int_0^{\pi/2}J(\cos\gamma\cos v-j\sin\gamma\sin v)\,dv,\\
 \Delta&=-P\int_0^{\pi/2}J w\sin\gamma\,dv .
 \end{aligned}
$$
These follow by integrating $W$ and using the two mirrors. In particular their values are independent of $\lambda$. For distinct pole positions and positive radii these are inputs to the [four marks and two poles estimate](R940-the-entire-arclength-clock-and-the-quarter-shift-test-with-only-a-half-turn.md). The cut need not have $p=0$ and neither the metric nor the world shape must have a symmetry interchanging the poles.

All identities require the generating-coordinate conditions, in particular $P'=p$ and $h_s=p'b$. A discrete residual for those conditions must also be accounted for. The [paired calculation](../notes/R940-whole-angular-curvature-and-mirror-positions-on-the-planar-waist-sphere.md) is an experiment. Embedding, the global normal tube, the required size at one realization and a changing-image family remain separate conditions.
