# R3895. Two characteristic waves without self-shifts on a material mirror

Use the carrier $Y$ and normal $N$ of R3871 on a material chart. Write $m=g_Y$, $K=\mathrm{II}_Y$, and $g$ for the fixed reference metric. Take phase functions $\phi=(\phi_1,\phi_2)$, $P=D\phi$ (rows), a nonvanishing scalar $c$, and put
$$
 B=\begin{pmatrix}0&c/2\\c/2&0\end{pmatrix}.
$$
The intended match is $K=P^tBP$. We keep the discrepancy. Let $L$ be any smooth two-column material vector field, intended to approximate $g^{-1}P^t$. Thus we need no derivatives of the inverse carrier metric to define the tangential correction. The following formulas are exact for a fixed period parameter $e>0$.

## Mixed cell and curvature

Take smooth mean-zero periodic profiles $F(x),H(y)$ with smooth dependence on slow labels. Put $p=F'$, $q=H'$, $a=\langle p^2\rangle$, $d=\langle q^2\rangle$, $M=(a-p^2)/2$, $Q=(d-q^2)/2$. Take zero-mean primitives $I_F'=M$, $J_F'=F$, and the exchanged primitives. Assume only
$$
 \Delta=1-p'q'/c^2>0
$$
at all angle pairs. Define
$$
 U=x+q/c,\qquad V=y+p/c,\qquad (U,V)=\phi/e.
$$
The change on the torus is a local diffeomorphism, hence a covering of degree one by homotopy to the identity. In contrast to a shift by the sum of the slopes, this allows either individual profile to have arbitrarily large second derivative when the other is zero. Define
$$
 W=-F-H-pq/c,\qquad Z_1=I_F+Mq/c-pH-cJ_H,\qquad Z_2=I_H+Qp/c-qF-cJ_F.
$$
With $s=(p,q)^t$, differentiation in $(U,V)$ gives
$$
 D_f W=-s^t,\qquad C=D_f Z=
 \begin{pmatrix}M&-pq-cH\\-pq-cF&Q\end{pmatrix}.
$$
Indeed $dZ_1=M\,dU-(pq+cH)dV$ by the product rule, and the exchanged equation gives the other row. Thus
$$
 C+C^t+ss^t-2WB=\operatorname{diag}(a,d).
$$
If $H=0$, then $x=U$ and $(W,Z)=(-F,I_F,-cJ_F)$ as in the unshifted R2390 single wave. If reflection exchanges the phases and profiles, preserving $c$ and intertwining the columns of $L$ by its material differential, then $W$ is invariant and $LZ$ equivariant by uniqueness, including on the mirror. Here phases can be taken modulo $2\pi e$. The data must extend smoothly across the mirror with those symmetries.

The fast Hessian is
$$
 D_f^2 W=\Delta^{-1}
 \begin{pmatrix}-p'&p'q'/c\\ p'q'/c&-q'\end{pmatrix}.
$$
Its derivative with respect to $p'$ is $-\Delta^{-2}(1,-q'/c)^t(1,-q'/c)$ and similarly for $q'$. Consequently both extreme leading curvature tests for $K+P^tD_f^2 WP$ use just the simultaneous minima and simultaneous maxima of the two profile second derivatives, even when $K\ne P^t BP$. For sinusoidal profiles of heights $f_1,f_2\ge0$ the full inversion test is $f_1 f_2<c^2$.

## Exact first derivatives without small denominators

Denote by $\partial$ slow differentials at fixed $(x,y)$ and by $R_W,R_Z$ slow differentials of the reconstructed cell at fixed $(U,V)$. They are
$$
 R_W=-\partial F-\partial H-pq\,dc/c^2,
$$
$$
 (R_Z)_1=\partial I_F+\frac q{2c}\,da-p\,\partial H
 -J_H\,dc-c\,\partial J_H-(pq+cH)p\,dc/c^2,
$$
with the exchanged expression for the other row. To verify, subtract $-p\,dU-q\,dV$ from $dW$ and $M\,dU-(pq+cH)dV$ from $dZ_1$ using the full differentials of the angle equations. All $dp,dq$ terms cancel. In particular trigonometric polynomial profiles give finite trigonometric polynomials in the independent inverse angles for these first derivatives, even close to the inversion limit.

## Actual Gram and pullback

With slow scalar height $h_0$ and slow material displacement $v_0$, take
$$
 h=h_0+e^2 W,\quad v=v_0-e^3 LZ,\quad T=I+v,\quad X=Y+hN.
$$
Here $I$ denotes the identity map. Set
$$
 r=dh_0+e^2R_W,\quad j=s^tP,\quad
 D_0=Dv_0-e^3[(DL)Z+LR_Z].
$$
Thus $dh=r-ej$ and $Dv=D_0-e^2 LCP$. Denote $A+A^t$ by $\mathcal S(A)$. The exact identity is
$$
\begin{aligned}
 g_X-T^*g={}&m-g-2h_0 K+r^tr-\mathcal S(gD_0)-Dg[v]
 -e\mathcal S(r^tj)+h^2Km^{-1}K\\
 &+e^2 P^t\operatorname{diag}(a,d)P\\
 &+e^2\{\mathcal S[(gL-P^t)CP]-2W(K-P^t BP)\}-E ,
\end{aligned}
$$
where $E=T^*g-g-Dg[v]-\mathcal S(gDv)$. Indeed $g_X=m-2hK+h^2Km^{-1}K+dh^tdh$ by Weingarten, and substitution uses just the cell identity. Thus all terms other than the pullback remainder are finite trigonometric polynomials for finite profiles. This holds with the true slow height and time-dependent carrier.

If $|g|\le G$, $|Dg|\le J$, $\operatorname{Lip}(Dg)\le H_*$ on each displacement segment, then for $u=|v|$, $w=|Dv|$,
$$
 |E|\le H_*u^2/2+Ju(2w+w^2)+Gw^2.
$$
Expand $(I+Dv)^tg(T)(I+Dv)$ and apply Taylor's estimate only to the central term. If $g\ge\mu I$, the relative price measured first against $g$, including $|E|/\mu$, may be divided by $1-[Ju+G(2w+w^2)]/\mu$ when positive to obtain the price against $T^*g$. These bounds are pointwise and can use all-angle suprema. The full curvature test still needs the slow derivatives in $D^2h$, the actual metric, and the smoothing reserve of R3871 or its refinement. The map $T$ must be a diffeomorphism and the spatial support and time conditions must be checked separately.
