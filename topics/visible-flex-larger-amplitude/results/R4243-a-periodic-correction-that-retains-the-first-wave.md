# R4243. A periodic correction that can be switched off while retaining the first wave

Use the R3895 cell with even profiles $F,H$ and write $p=F',q=H'$, $a=p'/c,b=q'/c$. Its angle map and derivative are
$$
 X(x,y)=(x+q(y)/c,y+p(x)/c),\quad
 J=\begin{pmatrix}1&b\\a&1\end{pmatrix},\qquad \Delta=1-ab>0 .
$$
Use normalized circle averages. This test treats the linearized fast tensor about the combined wave even when only the change from the single wave is to be corrected. The second packet may vanish on a collar where the first remains nonzero. The test uses one-variable integrations, also for the surviving error.

In fast physical coordinates $z=X(x,y)$ let $B$ be R3895's constant mixed matrix, $B_{12}=c/2$, and write $W$ for the combined normal wave. For a tangential covector $v$ and normal scalar $\sigma$ set
$$
 \mathcal L(v,\sigma)=Dv+Dv^t-2B\sigma+
 dW\otimes d\sigma+d\sigma\otimes dW .
$$
Let a smooth symmetric tensor $R$ be odd under $z\mapsto-z$. Form
$$
 S=J^t(R\circ X)J,\quad A=S_{11}/2,\quad D=S_{22}/2,\qquad
 M=(A_y-aD_x)/\Delta,\quad N=(D_x-bA_y)/\Delta .
$$
Then $\mathcal L(v,\sigma)=R$ has a smooth periodic solution if and only if
$$
 r(y)=\langle M\rangle_x=0,\qquad t(x)=\langle N\rangle_y=0 .
$$

### Construction

The Hessian of $W$ in $z$ equals
$\Delta^{-1}\left(\begin{smallmatrix}-p'&p'q'/c\\p'q'/c&-q'\end{smallmatrix}\right)$ since $dW=-(p,q)$. Consequently $J^t(B+D^2W)J=\Delta B$. Set $U=(v+\sigma\,dW)\circ X$. The pullback of the equation is
$$
 J^t DU+(DU)^tJ-2\Delta B\,(\sigma\circ X)=S .
$$
Its diagonal equations are $U_{1,x}+aU_{2,x}=A$, $U_{2,y}+bU_{1,y}=D$. Differentiation gives $U_{1,xy}=M$, $U_{2,xy}=N$, proving necessity.

Since $M+aN=A_y$ and $N+bM=D_x$, vanishing of $r,t$ gives both zero line means of each mixed derivative. Take $U_1,U_2$ to be the successive zero-mean primitives in both variables of $M,N$. They are even under simultaneous reversal. The diagonal defects $A-U_{1,x}-aU_{2,x}$ and $D-U_{2,y}-bU_{1,y}$ depend only on $x$ and only on $y$ respectively. Each is odd. Add their periodic zero-mean primitives to $U_1,U_2$ respectively. Neither change affects the opposite equation. Recover
$$
 \sigma\circ X=\big((J^t DU+(DU)^tJ)_{12}-S_{12}\big)/(c\Delta),\qquad
 v\circ X=U+(\sigma\circ X)(p,q)^t .
$$

### A representative for the surviving error

Allow arbitrary $r,t$ and write $r_0=\langle r\rangle$, $t_0=\langle t\rangle$. From the two identities for $M,N$ one gets $r_0=-\langle at\rangle$, $t_0=-\langle br\rangle$. With $\partial^{-1}$ denoting the zero-mean primitive in its indicated variable, set
$$
 A_*=\partial_y^{-1}(\Delta r-r_0-a t_0),\qquad
 D_*=\partial_x^{-1}(\Delta t-t_0-b r_0).
$$
Both arguments have zero mean there and both primitives are odd under simultaneous reversal. The associated mixed functions are
$$
 M_*=r-at-r_0,\qquad N_*=t-br-t_0
$$
by substitution. Their required line averages are exactly $r,t$. Thus one can obtain $\mathcal L(v,\sigma)=R-R_*$ with
$$
 R_*\circ X=J^{-t}
 \begin{pmatrix}2A_*&0\\0&2D_*\end{pmatrix}J^{-1}.
$$
The off-diagonal zero can be replaced by any smooth odd function and one may freely add odd functions of $x$ to $A_*$ and of $y$ to $D_*$. For the displayed choice the relative residual against a positive fast metric $G$ is exactly the spectral norm of the diagonal matrix relative to $J^tGJ$. This gives an upper bound without requiring optimality of this representative.

### Retaining the first phase

Take the R3895 cell at $(F,H)$ minus the cell at $(F,0)$ at the **same physical angles** and add the difference to a retained first wave with normal height $-e^2 F(z_1)$, using fast argument $z=\phi/e$. The total fast normal height is $e^2W$. In particular the subtracted cell uses $F(z_1)$, not $F(x)$. Use smooth data in local phase coordinates with $B$ equal to the second form in these coordinates. As in R2350 the cubic Gram coefficient from an even normal and odd tangential wave with a slow height at order $e^2$ is odd. Indeed each fast derivative flips parity and each slow derivative at fixed $z$ preserves it. The coefficients of the tangent increment at orders one, two, three are odd, even, odd respectively.

Take $R$ equal to minus the difference of these cubic coefficients, with slow data unchanged. Adding $e^3\sigma$ along the normal and $e^4 v^\sharp$ tangentially to the combined cell changes the cubic coefficient by $\mathcal L(v,\sigma)$ by direct differentiation. This leaves $-R_*$ as the difference at that order. The construction with the displayed representative is linear in $R$ at fixed cell, uses no division by amplitude and is smooth in slow labels on compact smooth families with $|c|,\Delta$ bounded below. On any open collar of zero second wave the input difference is zero, hence the physical correction is zero there. The same holds at a clock of identically zero second wave since no time derivatives occur.

This is an exact periodic correction at the indicated order. It does not estimate higher-order terms at a fixed frequency or remove discrepancies of the assumed second form or leading coefficients. These and the true curvature still require evaluation on the final maps.
