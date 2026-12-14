# R4323. A one-derivative inverse for the standing and travelling packets

This calculation includes the transverse localization error. In R4275 or R4315 take
$$
 w=1-cW_{pp}>0,\quad k=b+cW_{xp},\quad
 R=W_{xx}+DW_{pp},\quad C=Dw/c+R=D/c+W_{xx}.
$$
Here $R$ is the full residual, including the cosine factor when R4315 is used. Write $h=F+W-cW_p^2/2$ at $p=bx+cy+cW_p$. For a prescribed symmetric tensor $B$ seek a tangential vector $v$ and a scalar $\sigma$ satisfying
$$
 Dv+Dv^t-2K\sigma+dh\otimes d\sigma+d\sigma\otimes dh=B .
$$
Derivatives in this equation are physical. In what follows the subscripts on the pulled-back fields denote derivatives in $x,p$. Assume smooth data. The same identities hold piecewise with the specified first order fields matched at the seams.

The coordinate vectors and components of the input in them are
$$
 r=(1,-k/c),\quad s=(0,w/c),\qquad
 B[r,r]=2P,\quad B[r,s]=Q,\quad B[s,s]=2wT/c .
$$
Write $U=v+\sigma\nabla h$, $H=U_2$, $A=r\cdot U$. Then the equation is equivalent to
$$
 \sigma=H_p-T,\qquad A_x=C\sigma+P-C_p H,\qquad
 A_p=Q-wH_x/c+w_xH/c .
$$
Indeed $K+D^2h$ is diagonal in the coordinate vectors, with entries $C,w/c$. This follows by differentiating $h_x$ and $h_y$ in physical variables as in R4275, or by the partial Legendre transform. Its mixed entry vanishes. Use $k_x/c=C_p$ and $k_p=-w_x$ when differentiating $A$. Thus $H$ must solve
$$
 \frac{w}{c}H_{xx}+C H_{pp}=Q_x-P_p+(CT)_p .
$$
Conversely this is the compatibility condition for $A$, since $C_{pp}=-w_{xx}/c$. On a simply connected domain it suffices. The missing component is $U_1=A+kH/c$.

### Finite pulse and exact cost of the unmet equations

Take a finite $x$ interval with periodic $p$ of period $2\pi/\kappa$, with forcing zero on two end collars. Write brackets for period averages and $\mathcal I$ for the mean-zero periodic primitive of the oscillatory part. Choose any smooth $H$ zero on these collars. Define
$$
 J=\frac wc H_{xx}+C H_{pp}-Q_x+P_p-(CT)_p,\quad
 L=C(H_p-T)+P-C_pH,\quad M=Q-wH_x/c+w_xH/c.
$$
For any real smooth interior density $\rho$ of integral one use the changes
$$
 \delta Q=-\langle M\rangle,\qquad
 \delta P=-\mathcal I J-\rho(x)\int\langle L\rangle\,dx .
$$
Indeed $J=L_p-M_x$ gives $(L+\delta P)_p=(M+\delta Q)_x$. The latter component has zero period and the former has zero total mean integral. The resulting potential $A$ can be taken periodic and zero on both collars. Thus one obtains compact longitudinal corrections with **actual signed residual**
$$
 2\delta P\,dx^2+\delta Q(dx\otimes dp+dp\otimes dx),\qquad
 dp=(k\,dx+c\,dy)/w .
$$
The cost is the norm of this matrix, with no further inverse operator factor. An exact solution with both $U$ and $\sigma$ zero on the collars is equivalent to having such an $H$ with $J=0$ and $\int\langle L\rangle=0$. Indeed then $\langle M\rangle$ is constant and is zero there.

### Decoupled trial from two moments per mode

Put $S=(c/w)(Q_x-P_p+(CT)_p)$. For $R=0$, on the transverse mode $e^{in\kappa p}$ the equation is
$$
 H_n''-n^2\kappa^2 D H_n=S_n .
$$
With zero left data the solution vanishes on both collars exactly when the two moments of $S_n$ against a fundamental pair of the homogeneous equation vanish. Integrate the Wronskian identity against both solutions and use the invertible right endpoint matrix. For zero mode take $1,x$. For the first mode of R4275 use the real and imaginary parts of its explicit complex solution, whose Wronskian is $r\mu\ne0$ in that notation.

For a finite set of modes these moments can always be removed by subtracting a smooth interior cutoff times a linear combination of the two solutions. Use a nonnegative cutoff positive on an open interval, so the weighted Gram matrix is positive definite by uniqueness for the second order equation. Pair conjugate modes. If the resulting forcing including truncation is $\widetilde S$, the same trial for arbitrary $R$ has
$$
 J=(w/c)(\widetilde S-S)+R H_{pp}.
$$
Hence the taper is paid in the signed residual above without differentiating it in $x$. The identity concerns the linear correction. Adding $\sigma$ to the normal profile costs also $d\sigma\otimes d\sigma$ in the leading nonlinear tensor. Varying carrier derivatives and the final physical Gram still need their own charges.
