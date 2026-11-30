# A closed material position with the exact transverse R407 metric and an exactly isometric central strip

Keep the complete R407 metric, shell, pulse, time interval and material coordinates. There is a new closed $C^2$ position family whose inlay satisfies $|P_y|^2=g_{yy}$ identically, for all $x,y,t$. Moreover the entire positive-width central band $|x|\le .111$, including all eight transverse packets and the holding rectangle, satisfies the full metric $I_P=g$ exactly. This construction supplies true boundary data to a subsequent two-component physical strain solve. Whole reach and the remaining longitudinal and mixed metric errors for the new position require independent bounds.

Write $a=a(x)$, $a_x=da/dx$, $\theta=.0406$, $w=.0097$, $r=.673$, and $c_j(t)=(\cos t,\sin t,-r\sin t,-r\cos t)_j$. On negative $y$ reverse the sign of the turning angle, as in R407. Let $(X,Y,Z)$ denote the three original unregistered Cartesian components of the exact 69d native position. Set $W=X_y$ and
$$
L(x,y,t)=\sqrt{g_{yy}(x,y)-W(x,y,t)^2}.
$$
The position keeps its first coordinate $X$ literally. Starting at $(Y_*,Z_*)(x,-4w,t)=(-4w,0)$, integrate
$$
(Y_{*,y},Z_{*,y})=L(x,y,t)\big(\cos(a\beta p c_j),\sin(a\beta p c_j)\big).
$$
There is one positive scalar $\beta=\beta(a,a_x,t)$ chosen so that $\int_{-4w}^{4w}Y_{*,y}\,dy=8w$. The opposite transverse angles are odd in $y$ while $L$ is even: the native $Y$ is odd, $Z$ is even, and $W=-a_x\gamma_a\cdot\gamma_y$ is odd. Consequently the vertical displacement integrates to zero. The definition gives $|P_y|^2=g_{yy}$ before and after every whole-body rigid motion.

Write $\langle\cdot\rangle$ for the mean over one positive half of the pulse train, including its four equally weighted packets, and write $m_j=\int_0^1p^j$ and $q_j=\int_0^1 qp^j$ for single-pulse moments. Set $S_2=(1+r^2)/4$, $S_4=(1+r^4)/4$. The mean of $c_j^2$ is exactly $S_2$ and the mean of $c_j^4$ is at most $S_4$. Put
$$
n_2=\theta^2 S_2m_2/2,\quad n_4=\theta^4 S_4m_4/24,
\quad d_2=\theta^2 S_2q_2/2,\quad d_4=\theta^4 S_4q_4/24,
\quad d=q_0-d_2.
$$
Taylor's alternating inequalities give the native compensator $b_t(a)$ between $(a^2n_2-a^4 n_4)/(q_0-a^2d_2+a^4d_4)$ and $a^2n_2/(q_0-a^2d_2)$. In particular $b_t(a)\le b_H a^2$ with $b_H=n_2/d<.000176089$. At a fixed $a$ its phase spread is at most $a^4(n_4/d+n_2d_4/d^2)<1.32413\,10^{-8}a^4$. Differentiating the quotient and using $|\sin s|\le|s|$ gives $|b'_t(a)|\le a b_1$ with $b_1=\theta^2S_2(m_2+b_Hq_2)/d<.000352208$.

Let $h=1+b_H$. Integrating from the nearer exterior edge over length at most $4w$, the two components of $\gamma_a$ are bounded by $4wa(b_1+h\theta^2)$ and $4w\theta(b_1+h)$. Multiplication by $\gamma_y$ and $|a_x|<5.387$ gives
$$
|W|<\eta a,\qquad
\eta=5.387(4w)h\,[b_1+h\theta^2+\theta^2(b_1+h)]<.000764.
$$
Write $L_0=(\operatorname{mean}_{48}(1+b_jq)^2)^{1/2}$. It lies between the smallest and largest native speeds at that $a,y$. Since $L^2-L_0^2=\operatorname{mean}_{48}W_j^2-W_t^2$, its absolute value is at most $\eta^2a^2$. Thus $L\ge1-\eta^2$ and $|L-L_0|\le\eta^2a^2/(2-\eta^2)$. Compare $J(\beta)=\langle L\cos(a\beta p c_j)\rangle$ to the exact original closing integral at $\beta=\theta$. These inequalities and the exact moments give
$$
|J(\theta)-1|<2.99409\,10^{-7}a^2.
$$
For $\beta\in[.0405391,.0406609]$ one has $-J'(\beta)\ge a^2(1-\eta^2)\beta(1-\beta^2/6)S_2m_2$. From $\theta$ to either endpoint the corresponding normalized change is greater than $3.29649\,10^{-7}$. Hence there is precisely one root in this interval. All displayed numerical comparisons use exact rational polynomial moments and integer comparisons in `3f95_short_unequal_exact_transverse.cjs`.

At $a=0$, $b$ is even analytic in $a$ with a double zero, and $W$ is odd analytic with at least a simple zero, for $a_x$ viewed as an independent parameter. Thus $(J(\beta)-1)/a^2$ has a regular analytic extension there with strictly negative $\beta$ derivative as just bounded. The selected root is smooth in the three parameters, including at $a=0$ by the implicit function theorem. Along $x$ the actual taper is $C^3$, giving a $C^2$ position with the inherited $C^2$ dependence on $t$. At the transverse endpoints $p=q=p'=q'=0$ and the native transverse derivatives coincide with those of the plane. In particular $W=W_y=0$, $L=1$, $L_y=0$, and the new tangent, mixed and second transverse derivatives are the plane jets. The two other radial jets agree by differentiating exact closure. At the longitudinal ends $a,a_x,a_{xx},a_{xxx}$ vanish, which gives plane two-jets there as well. Hence the original static shell attaches through its original full $C^2$ seams.

On the central band $a=1$, $a_x=0$, $W=0$, and the change is independent of $x$. Here $P_x=e_x$, $P_y$ lies in the $yz$ plane, and the full original frozen metric is exactly $dx^2+L_0(y)^2dy^2$. Removing the $W$ term from the root estimate gives $.04059797<\beta<.04060203$ everywhere on this band. Within the true holding rectangle, $p=1$, $q=0$, and the transverse segment is straight with speed one. Translate its center to the registered location and rotate through $-\beta\cos t$ about the $x$ axis. This single whole-body registration fixes every material point of the original closed holding rectangle for every time. The original shell outside the inlay continues to be exactly isometric after the registration.

The construction is an exact reduction on the specified metric. It introduces a new physical position on the full inlay. Its global normal tube and its two residual components on the taper must be checked on that new position.
