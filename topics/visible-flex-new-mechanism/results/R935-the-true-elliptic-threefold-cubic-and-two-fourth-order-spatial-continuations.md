# Isolating the elliptic threefold cubic on the exact ground and continuing the two physical legs through fourth order

We use the regular threefold ground and the signed even channels of [Elliptic horizontal sections and a third-order tuning parameter](R935-elliptic-horizontal-sections-and-the-threefold-cubic-of-a-closed-material.md). That result gives a true continuum cubic $C(q)=C_0+c_e q^2$ for $P=\operatorname{diag}(\sigma+q,\sigma-q,1)$, $\sigma=21/25$, with a vanishing independent sine stress. The reference $\rho=sR$ has $s^2=S=1-z^2$, $R^2=b+(1-b)z^2$. In the sign test $b$ is the isolated true threefold ground parameter. In the separate spatial continuation the previous seven changes, the actual binary surface, all the polar polynomials and the single tensor identifier c673ba98bef858babe120aea10a96342c224cb91253c02314c9ae33bc0c10437 are retained.

## A true ground enclosure and the entire secondary equations

Write $a=s^4 A$, $a'=S B$, $c=s^3 C$, $c'=s E$. Use $D=S\partial_z$, $T=s\rho'$, $L=S^2\rho''/\rho$. The exact ODE gives
$$
DA=B+4zA,\quad DB=2zB-8LA,\quad C=-(RB+8TA)/9,\quad E=-TB.
$$
For a positive trial $a_0=s^4 A_0(z^2)$ from the deposited signed ground bracket, enclose $\eta=\sup|S(a_0''+8(\rho''/\rho)a_0)/a_0|$ simultaneously over that bracket. Its polynomial numerator before division by $U^2 A_0$ is
$$
4v(1-v)U^2A_0''+[2(1-v)-16v]U^2A_0'
+[-12U^2+8b(1-b)(1-v)-16(1-b)vU]A_0 ,
$$
where $v=z^2,U=b+(1-b)v$ and derivatives in this formula use $v$. The numerator has degree at most two in $b$, so exact evaluation at the left endpoint and its two unit translates bounds the entire bracket without requiring the trial to satisfy a new endpoint slope. If $h=a/a_0$, pole regularity gives $(a_0^2 h')(1)=0$. Integrating the Wronskian to that pole gives $|h'(z)|\le e\|h\|_\infty/(1+z)$ on $[0,1]$, where $e=\eta(\max A_0/\min A_0)^2$. Indeed $\int_z^1 S(t)^3dt\le(1-z)S(z)^3$. Since $h(0)=1$, $e<1$ bounds both $|h'|$ and $|h-1|$ by $e/(1-e)$. Thus $A$ and $B$ lie in explicit polynomial tubes, including both poles.

The second-order radial equations have real even angular frequencies $k=0,2,4,6,8$. For each positive $k$ denote their angular, mixed and meridional sources by $A_k=s^5F$, $D_k=s^4J$, $B_k=S H$, in the sign convention of the cited equations. Set $v_3=8/3$ and $F_*=(\sigma S v_3^2 A^2+9C^2)/(4R)$. At zero and six the respective triples $(F,J,H)$ are
$$
(-F_*,0,-[(10/9)\sigma SB^2+E^2]/4),\qquad
(F_*,[\sigma Sv_3 AB+3CE]/2,-[(8/9)\sigma SB^2+E^2]/4).
$$
At $k=2,4,8$ they are $(-qS v_3^2\alpha A^2/(2R),qS d v_3AB,-qS\beta B^2/2)$ with $(\alpha,\beta,d)$ respectively $(1/2,4/9,1/6),(-1/4,4/9,1/3),(-1/4,1/9,1/6)$.

Use a real, regular trial $w=s^{k+1}W(z)$ for the signed equation, with radial displacement $f=-A_k/(k-1)+w$. Its weak residual on test $v$ is exactly $\int_0^1 v\,{\cal U}/s$. In terms of $G=-5zF+DF$, $J_w=-(k+1)zW+DW$ it is
$$
K=S[kG/(k-1)-kJ/R]-S^{(k-2)/2}J_w,\qquad
{\cal U}=S[-kLF+kJT/R^2+k^2H/R]+(k^2-1)S^{(k-2)/2}LW+zK-DK.
$$
To verify the powers, start with the known right-hand side $\int k v' A_k'/(k-1)-k v(\rho''/\rho)A_k-k(v'/\rho-v\rho'/\rho^2)D_k+k^2 vB_k/\rho$ and subtract $Q_k(w,v)$. The remaining $v'$ coefficient is $sK$, whose derivative is $(-zK+DK)/s$. Its boundary term vanishes at the pole and at the symmetric center. Since $|v(z)|\le\sqrt{1-z}\|v'\|_2$, the dual residual norm is at most $\int_0^1|{\cal U}|$.

For $k=2$, $\|w_{\rm true}'-w'\|_2\le(8/5)\int|{\cal U}|$. For $k\ge4$ let $M$ be the previous pinned positive-potential bound on the two sides of a common height. The second eigenvalue is at least $(9/4)[1-(k^2-1)M]>0$ by the codimension-one restriction and half-interval Poincaré inequality. Testing on the true threefold ground gives first eigenvalue at most $-(9/4)(k^2-9)/8$. Put $\gamma$ equal to the smaller of those two absolute gaps. The shifted energy $Q_k+t\|\cdot\|_2^2$ dominates $\|\cdot'\|_2^2$, for $t=1+(k^2-1)(1/b_{\min}-2)$, since $\rho''/\rho\le1/b_{\min}-2$. Its spectral decomposition bounds the signed inverse between this energy and its dual by $1+t/\gamma$. This controls the full correction even though the operator has a negative eigenvalue.

## The contraction, errors and the scalar zero

For clarity the angular projection can be evaluated directly. In the following cylindrical triples leave the angular cosine in the radial/vertical components and the sine in the azimuthal component of the $z$ derivative. The $p$ derivative interchanges these factors. The ground triples are $(B,-B/3,E)$ and $(-v_3 A,0,-3C)$. For the secondary write
$$
f_s=-SF/(k-1)+S^{(k-2)/2}W,\quad q_s=(SF-f_s)/k,\quad
f_1=-SG/(k-1)+S^{(k-2)/2}J_w,\quad q_1=(SG-f_1)/k,
$$
$$
h_s=[RSG-TSF-kSJ-Rf_1-(k^2-1)Tf_s]/k^2 .
$$
The normalized secondary triples are $(f_1,q_1,S H-T f_1)$ and $(-kf_s-q_s,kq_s+f_s,-kh_s)$. At $k=0$ take $f_s=SF$, $f_1=SG$, and zero azimuthal coefficients. Here the zero-frequency vertical position is unnecessary since its constant affects no cubic work.

Let $B_{ij}$ denote the contraction of a ground triple $i$ with a secondary triple $j$, multiplying its two horizontal components by the cylindrical block of $SP$ and its vertical component by one. The exact integrand on either half-interval is $S^2$ times the angular coefficient
$$
-\frac{9A}{R}[B_{zz}]_{\cos3p}
+3\left(\frac B R-\frac{AT}{R^2}\right)[B_{zp}+B_{pz}]_{\sin3p}
-\frac{9AL}{R}[B_{pp}]_{\cos3p}.
$$
Here brackets mean twice angular average after multiplication by the indicated sine or cosine. This uses the ordinary second derivative of $\rho$. Every trigonometric factor is integrated by its exact two Laurent coefficients, including the horizontal $\cos2p,\sin2p$.

Compute the last contraction with the two source-free increments $(\delta f_1,\delta f_s)=(1,0),(0,1)$, obtaining functions $\alpha_k,\beta_k$ before the $S^2$ prefactor. The actual increments are $\delta w'/s,\delta w/s^3$. The derivative norm estimate above and $|\delta w|\le\sqrt{1-z}\|\delta w'\|_2$ bound the total two-sided missed cubic by
$$
2\sum_{k>0} C_k \left(\int_0^1|{\cal U}_k|\right)(\|\alpha_k\|_\infty+\|\beta_k\|_\infty).
$$
The implementation translates the retained exact rational trials before outward interval evaluation. On a cell, it evaluates the displayed polynomials using the true ODE for the $D$ derivatives. For the ordinary Taylor range enclosure, the differences of $A,B$ from their two polynomial trials are independent interval parameters held constant for that particular comparison function. Every true evaluation at a point is included by some choice of those parameters.

Strict $C(0)<0<C(1/8)$ would establish a unique $q_*\in(0,1/8)$ by the quadratic form in $q$. If $[a,b_0]$ and $[c,d]$ are the two complete directed ranges, with $b_0<0<c$, then
$$
\frac{-b_0}{64(d-b_0)}\le q_*^2\le\frac{-a}{64(c-a)}.
$$
This conclusion requires the actual two interval signs. A failure to resolve the sign at a finite refinement has no exclusion content. Killing the two threefold stresses by itself is insufficient to assert an exactly integrable nonlinear deformation.

## A thickness margin for every candidate in this parameter interval

The bound .3 belongs to the already checked circular binary middle. To transfer it to the exact ground middle, set $\delta=b_*-b_\#$ and apply $(x,y,z)\mapsto(fx,fy,z)$ with $f^2=1+\delta(1-z^2)/U_\#$. The deposited interval has $|\delta|<10^{-10}$ and $b_\#,b_*\in(1/4,1/2)$. On the convex cylinder with horizontal radius one and $|z|\le1$, the absolute bounds for $(1-z^2)/U_\#$ and its first two derivatives are $4,32,544$. Hence $\|J-I\|\le21|\delta|$ and $\|D^2F\|\le320|\delta|$. Apply the original ordered rolling inequalities to the transformed unit normal $J^{-T}n/|J^{-T}n|$ and the chord $Jd+e$ with $|e|\le160|\delta||d|^2$. The transformed radius is at least $.3(1-21|\delta|)^2/(1+21|\delta|+96|\delta|)>.299$. The axisymmetric base has exact diameter two. Under $L=P^{-1/2}$ the minimum singular value is one and the maximum is $(\sigma-q)^{-1/2}$. The resulting exact middle reach/diameter is at least $.299(\sigma-1/8)/2>1/10$. This estimate concerns the middle. The program measures the true loaded initial sphere and both physical legs separately.

## The actual finite three- and four-order fields

On the binary tensor restore the complete seven-update trajectory. For a proposed $X_L+tL^{-T}V+t^2L^{-T}W_2+t^3L^{-T}W_3+t^4L^{-T}W_4$, the two new equations have right sides
$$
-[dV^\top P\,dW_2+dW_2^\top P\,dV],\qquad
-[dV^\top P\,dW_3+dW_3^\top P\,dV+dW_2^\top P\,dW_2].
$$
Use all odd frequencies one through thirteen for the cubic field and all even frequencies zero through eighteen for the fourth field. The angular support follows from multiplication and the two extra weights of the actual horizontal block. The third frequency is absent from the fourth-order forcing by parity. We solve the actual finite meridional problems and report their full residuals, including both poles. We make no invertibility inference for untested higher frequencies.

For example each positive $k$ uses real Chebyshev polynomials $P_+,P_-,H$ in the global Cartesian expression $W_x+iW_y=P_+(z)\zeta^{k+1}+P_-(z)\bar\zeta^{k-1}$, $W_z=H(z)\Re\zeta^k$, $\zeta=n_x+i n_y$. The actual $L^{-T}$ acts on all components. In cylindrical coefficients $(f\cos kp,q\sin kp,h\cos kp)$ the three rows of $\mathcal L_X$ have coefficients $2(\rho'f'+h')$, $\rho q'-\rho'(kf+q)-kh$, and $2\rho(kq+f)$. Scaled singular-value least squares includes the rigid and nearly null directions through an explicit truncation and removes the arbitrary transverse translation. The fitted global Cartesian polynomials, their projected mode residuals and the independent full two-jet checks are all saved.

One trajectory starts at the seven-update parameter array extended by eighteen zeros, and jointly changes load and cubic endpoint controls. A second trajectory prescribes all four fitted initial orders with finite load selected from several candidates. The old endpoint can be retained exactly at initialization using a fifth-order correction. This branch updates load plus fifth- and sixth-order controls, preserving its four lower orders up to their common load rescaling. Each leg uses the same elliptical material tensor and the original discrete half-turn. The actual endpoint and middle are compared on each branch and each new path independently measures the two parity material witnesses, diameter upper, sampled curvature, ordered contact and Gram. No observation on these binary paths is transferred to the ideal $q_*$ material.
