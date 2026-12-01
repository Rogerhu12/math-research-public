# A tilted affine material, the rigid first meridian channel, and the true antipodal return

Let $S=1-z^2$, $s=\sqrt S$, $\rho=sR$, $R^2=b+(1-b)z^2$, and $X=(\rho e_r,z)$. Use the registered real threefold ground
$$V=a\cos(mp)e_r-(a/m)\sin(mp)e_\phi+c\cos(mp)e_z,\quad m=3,\quad a=s^{m+1}A,\quad c=s^m C,\quad v=m-1/m.$$
The exact isolated ground and its deposited binary approximation retain their distinct meanings. Choose an invertible real $L$ only once. The full initial tensor is $g_L=(d(LX))^\top d(LX)$. The first field $L^{-T}V$ has the original first metric coefficient. The next equation is solved for $L^{-T}W$ on the original axisymmetric charts, with forcing $-dV^\top P\,dV$ where $P=L^{-1}L^{-T}$. The elliptic horizontal construction treats the trace and the horizontal traceless part of $P$. A genuine tilt adds entries $(P_{xz},P_{yz})$ and can destroy its bearing half-turn.

## The extra quadratic coefficient

Fix the phase of the real first field. In a cylindrical frame a horizontal traceless tensor has weights $\pm2$, an $xz,yz$ tensor has weights $\pm1$, and the horizontal trace and vertical entry have weight zero. The five second-degree shape equations for the previously defined even channels are unchanged. The new linear response in the tilt uses weights $1,5,7$. Fix the rigid freedom in this response. On an invertible signed meridian channel the solution depends linearly on the forcing and commutes with rotations and reflection if both phases are transformed. The mth cubic work contains three copies of a first velocity frequency $\pm3$ and two weights of $P$. The latter sum has absolute value at most four. For the output $+3$ the velocity frequencies must sum to $+3$, and the two matrix weights must sum to zero. Only the products of two zero weights, opposite horizontal traceless weights, and opposite tilt weights survive. Reflection takes an aligned real coefficient to its conjugate. In a rotation-equivariant regular gauge the aligned cosine work is
$$
 C=c_{hh}\sigma^2+c_{hz}\sigma u+c_{zz}u^2+c_e(q_1^2+q_2^2)+c_v(t_x^2+t_y^2).
$$
Here $P_{hh}=\sigma I+\bigl(\begin{smallmatrix}q_1&q_2\\q_2&-q_1\end{smallmatrix}\bigr)$, $P_{zz}=u$, and $P_{hz}=(t_x,t_y)$. Reflection eliminates the sine work in the aligned real phase. A choice with $q_2=t_y=0$ suffices to test the new coefficient without changing either spin-zero coefficient. The PSD condition in this family is $\sigma>|q_1|$, $u>0$, $t_x^2<(\sigma+q_1)u$. A possible zero inside this interval is a static selection criterion. The third-order condition alone does not produce a finite bend.

## Unit horizontal–vertical stress through both poles

Take $P_{xz}=P_{zx}=1$ and all other entries zero when extracting its linear response. For each $k=1,2m-1,2m+1$ write $W=f\cos(kp)e_r+q\sin(kp)e_\phi+h\cos(kp)e_z$. Let $A_k,B_k,D_k$ denote the right sides of the azimuthal, radial, and mixed equations in the normalization
$$
 f+kq=A_k,\quad \rho'f'+h'=B_k,\quad \rho q'-\rho'(kf+q)-kh=D_k .
$$
Direct contraction of the original $V_z,V_p$ gives
$$
 A_k=-mvac\,u_k/\rho,\quad B_k=-a'c'v_k,\quad D_k=ma'c\,d_k+va c'e_k,
$$
where the rows in the order $1,2m-1,2m+1$ are
$$
 u=(1/2,-1/4,-1/4),\quad v_k=(1/2,(1+1/m)/4,(1-1/m)/4),\\
 d=(1/(2m),(1+1/m)/4,(1-1/m)/4),\quad e=(0,1/4,1/4).
$$
In particular $V_{p,x}=-va\sin(mp)\cos p$ and $V_{z,x}=a'(\cos(mp)\cos p+\sin(mp)\sin p/m)$; these give all the phase signs. Elimination gives
$$
 \rho f''+(k^2-1)\rho'' f=\rho A_k''-\rho''A_k-kD_k'-k^2 B_k,\quad
 k^2h=\rho A_k'-\rho'A_k-kD_k-\rho f'-(k^2-1)\rho'f .
$$
For $k=1$, fix $f(0)=f'(0)=0$ and integrate the right side divided by $\rho$ twice. The homogeneous terms $1,z$ are exactly horizontal translation and tilt, as can also be seen from $q=-f$, $h=-\rho f'$. This channel has no artificial Dirichlet endpoint condition. At $m=3$, $A_1=S^3 F$, $D_1=s^5J$, $B_1=s^3 B_0$ for functions $F,J,B_0$ analytic in $z$. The expression for $f''$ is analytic up to both endpoints, including $(\rho''/\rho)A_1$. The Cartesian weight-two coefficient $(f+q)/(2s^2)=A_1/(2S)$, the weight-zero coefficient $(f-q)/2$, and $h/s$ are all analytic. Thus this double primitive reconstructs the whole sphere in the fixed gauge.

For $k=5,7$ put $f=-A_k/(k-1)+s^{k+1}W_k(z)$, with $W_k$ odd. The regular fields have Cartesian coefficients multiplying $\zeta^{k+1},\bar\zeta^{k-1},\operatorname{Re}\zeta^k$, $\zeta=n_x+i n_y$. For the last coefficient the potentially singular term at $k=2m+1$ is
$$
 {1\over S}\left({R G\over2m}+T F-J\right)
 ={R F'\over2m}+R' F-\tfrac14[(m-1)A'C+vAC'],
$$
where $T=-zR+SR'$, $G=-2mzF+SF'$ and $F=mvAC/(4R)$. Both sides follow by inserting the forced $D_{2m+1}=s^{2m-1}J$ and cancelling its $zAC$ term. The smooth pole values are therefore part of the same position. Finite projected solutions and their residuals may be used as spatial columns even while the continuum signs remain unresolved.

To certify the signed regular odd problem, try a positive test field $zS^{(k+1)/2}Y(z^2)$ on the half interval with $Y>0$. For $w=z^2$, $U=b+(1-b)w$ the differential residual, after positive factors are cleared, is
$$
 4w(1-w)U^2Y''+[6(1-w)-4(k+1)w]U^2Y'
 +[-(k+1)(k+2)U^2+(k^2-1)(1-w)b(1-b)-2(k^2-1)w(1-b)U]Y .
$$
Choose $4Y'(1)+[k+2+2(k-1)(1-b)]Y(1)=0$ to divide the polynomial by $1-w$. A final opposite adjustment of its two highest coefficients enforces this normalization with coefficients affine in $b$. The divided residual has degree at most three in $b$, so its four Bernstein coefficients on the deposited ground interval enclose it; a sign proof in $w\in[0,1]$ for each gives a uniform sign. The positive-ground identity proves positive spectrum for negative residual. Positive residual gives a strictly negative Rayleigh value. The earlier codimension-one positive estimate applies also to odd functions restricted to $[0,1]$ and all $k\le8$, using the original single interior-point constraint and the already enclosed upper bound for the positive potential. It then leaves exactly one negative eigenvalue and excludes zero. This uses the sphere's regular endpoint condition at $1$ and the odd Dirichlet condition at $0$. An unsuccessful sign trial leaves the continuum property open.

## Two physical legs and their common material

The material antipode $\iota(z,p)=(-z,p+\pi)$ gives $LX\circ\iota=-LX$ for every $L$. The threefold first velocity is even under $\iota$; $a$ is even, $c$ is odd, and changing the bearing by $\pi$ reverses the horizontal frame. The forced secondary response is odd under $\iota$ in the above gauges. For any finite spatial path $Y_t$ starting at $LX$, take its first leg backwards to $LX$ and then the second leg $-Y_t\circ\iota$ out from the same point, using the established time reparametrization flat to second order at the join. Both legs refer to the same full tensor on the labeled sphere. The ambient inversion changes the alignment handedness so both $O(3)$ components are always tested. The diameter and required radius are taken from the actual first body. A circular source's reach $\tau$ gives a middle lower bound $\tau\,\sigma_{\min}(L)^2/\sigma_{\max}(L)$ by the two signed normal-ball inequalities. Its diameter gives a middle upper bound scaled by $\sigma_{\max}(L)$. Neither bound supplies reach of the finite bent endpoint.

Central inversion also gives zero centered third volume tensor on the middle. Under the fixed invertible change of coordinates it suffices to test the old body's functional $\int(x+iy)^3$ using velocity $PV$. The single tilt weights $\pm1$ cannot pair into this third harmonic; the horizontal traceless weights $\pm2$ likewise do not contribute. The center derivative is annihilated by $\int(x+iy)^2=0$ at the original circular middle. The previously proved signed moment for $\sigma,u$ consequently applies with the same positivity hypothesis to any such tilted middle. Its use for a finite polynomial path requires its actual first coefficient to be the stated Jacobi multiple. Free first speeds have their own moment test.

For an accepted general first speed let $U=L^{-1}\dot Y_0$ on the original circular material. In the Fourier convention $U_j=\sum_k(c_{jk}\cos(kp)+s_{jk}\sin(kp))$, the real part of the centered complex third moment derivative, divided by $\pi$, is
$$
 \int\rho^3\left\{\tfrac\rho2(c_{x2}+c_{x4}+s_{y4}-s_{y2})-RTc_{z3}\right\}dz .
$$
The imaginary part replaces the parenthesis by $s_{x2}+s_{x4}+c_{y2}-c_{y4}$ and the last coefficient by $s_{z3}$. This follows by integrating the four products of $\cos(3p),\sin(3p)$ with $\cos p,\sin p$, and using $\rho\rho'=RT$. Adding $X$ to $U$ leaves all participating Fourier coefficients unchanged. Each position column is evaluated at its actual first load coefficient. A nonzero directed real or imaginary interval proves change of the centered third tensor on a short embedded segment in these pulled-back coordinates. Invertibility of the fixed $L$ carries nonzero tensor to nonzero tensor. The middle has zero entire third tensor, independently of its pose.
