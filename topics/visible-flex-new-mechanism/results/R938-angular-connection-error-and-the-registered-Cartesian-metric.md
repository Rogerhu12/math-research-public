# Angular connection error and the registered Cartesian metric on the complete moving bridge

Fix the R924 first annulus with arc coordinate $s\in[0,L]$, angle $\phi$ and $g=ds^2+D(s)^2d\phi^2$, $D>0$. The angular material marks are those of the two actual hard Enneper collars, and $L=47/40$. The following estimates apply at every angle, including rays with $k=0$. They use no division by an entry of the second fundamental form.

## Moving-frame identity

Use $U=D_s$. With $\widehat v x=v\times x$, define
$$
 A=\widehat{(\omega,-k,0)},\qquad B=\widehat{(Da,-D\omega,U)} .
$$
Let $F_s=FA,\ X_s=F e_1$ start at the genuine left position and oriented orthonormal frame. Write
$$
 Z=F^T F_\phi-B,\quad C=X_\phi-D F e_2,\quad
 \mathcal R=B_s-A_\phi+[A,B] .
$$
Direct differentiation gives $Z_s=[Z,A]-\mathcal R$. Also $B e_1=Ue_2+D\omega e_3$ and $Ae_2=\omega e_3$, whence $C_s=FZe_1$. On the left hard collar $Z=C=0$. Conjugation by an orthogonal matrix preserves operator norm. Variation of constants therefore gives, on each ray,
$$
 \|Z(s)\|\le \int_0^s\|\mathcal R(t)\|\,dt,\qquad
 |C(s)|\le\int_0^s (s-t)\|\mathcal R(t)\|\,dt .
$$
One can also propagate backwards, using the actual $Z(L),C(L)$. The entries of $\mathcal R$ are the two Codazzi defects and the Gauss defect, scaled by the actual material factors and expressed in the chosen frame. The identities apply piecewise when the connection data are absolutely continuous on each open cell and their boundary traces match. A jump in $B$ contributes its full norm to the integral comparison.

## Reattaching the right pose

Let $X_R(\phi),F_R(\phi)$ be the prescribed right position and frame. Assume the trial uses the actual $D(L),B(L)$ on that collar. Put $X_L=X(L,\phi)$, $F_L=F(L,\phi)$, $Q=F_RF_L^T$, $d=X_R-X_L$, $M=Q-I$ and
$$
 \Delta=d+M(X-X_L),\quad P=I+wM,\quad Y=X+w\Delta .
$$
Here $0\le w=w(s,\phi)\le1$ is a twice differentiable periodic material function, identically zero on the left hard collar and identically one on the right. On that right collar the two solutions of the same radial frame equation differ by exactly this one rigid motion per angle. Hence $Y$ reproduces both full open positions and their six traces, including angular and mixed derivatives. Angular variation of $w$ in the intervening bridge is allowed.

At $L$, $F_{R,\phi}=F_R B(L)$ and $X_{R,\phi}=D(L)F_Re_2$; differentiating $Q$ gives
$$
 Q_\phi=-F_R Z(L)F_L^T.
$$
Using $X_{L,\phi}=D(L)F_L e_2+C(L)$ cancels the potentially large two frame terms at the right. The exact columns of the normalized physical differential are
$$
 Y_s=PFe_1+w_s\Delta,\qquad
 \frac{Y_\phi}{D}=PFe_2+
 \frac{P C+w\{Q_\phi(X-X_L)-Q C(L)\}+w_\phi\Delta}{D}.
$$
This accounts for the derivative of the actual endpoint rotation, even when its angle is small.

Write $\delta=\|Q-I\|$, $r=|X-X_L|\le L-s$, $b=|d|+\delta r$. A choice for the sum of squared column-error bounds is
$$
 v^2=|w_s|^2 b^2+
 \left(\frac{|C(s)|+w(r\|Z(L)\|+|C(L)|)+|w_\phi| b}{D(s)}\right)^2 .
$$
If desired, the norms of the actual signed column errors above can replace these triangle estimates. Since $Q$ is orthogonal,
$$
 I-P^TP=w(1-w)M^TM,\qquad \|P\|\le1 .
$$
The spectral error in the normalized first fundamental form on the actual corrected bridge thus obeys
$$
 \eta(Y)\le w(1-w)\delta^2+2v+v^2.
$$
In particular the pure rotation contribution to the Gram estimate is quadratic in the frame mismatch. The bound for the whole moving annulus is its supremum over the entire registered material cylinder. This supplies a continuous sufficient condition only when all terms are uniformly bounded there. It supplies neither a curvature bound on $Y$ nor the other shoulder, marked-ball and full-shell qualifications.

## Numerical transfer and actual Hermite surface

A finite CF4 transfer at original nodes has its own positions, frames and angular derivatives. The comparison $\|Z\|\le\int\|\mathcal R\|$ needs a consistent verified bound on transfer, quadrature and differentiations before it can be applied to those numbers. The computed $Z,C$, finite right-frame derivative and all actual represented Cartesian derivatives can instead be used directly.

More generally take any sampled or enclosed matrices $V,P$, where $V$ carries two reference unit directions, and let $J=[Y_s,Y_\phi/D]$ be the actual represented differential. With $H=J-PV$ the elementary, pointwise bound
$$
 \|J^TJ-I\|\le \|V^TP^TPV-I\|+2\|PV\|\|H\|+\|H\|^2
$$
continues to hold with imperfect frames or finite interpolation. The first term uses the actual matrices. If replacing the other terms by moving-frame estimates, one must keep the measured $X_s-Fe_1$, $Q_\phi+F_RZ(L)F_L^T$, $QF_L-F_R$, right tangent mismatch and interpolation or rounding debits. Computing $\|J^TJ-I\|$ directly on the same material marks provides a separate check. Samples alone do not majorize unsampled material.

## Positive spatial blending fields

For an explicit family on this same fixed metric take $x=(s-\epsilon)/(L-2\epsilon)$ clipped to $[0,1]$, $\epsilon=1/2048$. For $i=0,\ldots,n$, let $W_i(x)$ be the regularized incomplete beta integral with parameters $i+3,n-i+3$. Each $W_i$ increases from zero to one with zero first and second endpoint derivatives. For positive periodic weights $\lambda_i(\phi)$ summing to one, $w=\sum_i\lambda_iW_i$ has the required hard traces and range. The reference weights
$$
 p_i=30{n\choose i}\,\mathrm B(i+3,n-i+3)
$$
sum to one, by integrating the Bernstein partition of unity against $30x^2(1-x)^2$. They give exactly the original quintic $10x^3-15x^4+6x^5$ on the free interval. Spatial variations can use normalized positive exponentials $\lambda_i=p_i e^{z_i(\phi)}/\sum_jp_j e^{z_j(\phi)}$. This changes the actual right-pose correction inside the bridge without changing the fixed $g$ or either hard open collar. When the uncorrected pose already agrees at every angle, $\Delta=0$ and these controls contribute no spatial displacement. No rank assumption on this family is used.


## What one scalar blend can correct at an actual material mark

At an interior mark keep the raw surface and its end correction fixed. For a value $w\in[0,1]$ write
$$
 H(w)=[X_s+w\Delta_s,\ (X_\phi+w\Delta_\phi)/D].
$$
If $\Delta=0$, the two gradient variables contribute nothing and the actual Gram is exactly $H(w)^TH(w)$. In particular, a zero displacement at one mark alone does not force either spatial derivative of $\Delta$ there to vanish.

Otherwise put $e=\Delta/|\Delta|$, $S(w)=(I-ee^T)H(w)$. The normalized differential is $S(w)+e\,l$ with the row $l=e^TH(w)+|\Delta|(w_s,w_\phi/D)$. Hence its Gram is $S(w)^TS(w)+l^Tl$. Write $\lambda_1\ge\lambda_2\ge0$ for the two eigenvalues of $S(w)^TS(w)$. The exact best pointwise spectral error over independent scalar gradient entries is
$$
 \min_{l\in\mathbb R^{1\times2}}\|S(w)^TS(w)+l^Tl-I\|=|1-\lambda_1|.
$$
Indeed the largest updated eigenvalue is at least $\lambda_1$, and the smaller is at most $\lambda_1$ by evaluating on a vector in the kernel of $l$. When $\lambda_2\le1$, take $l$ along its unit eigenvector with length $\sqrt{1-\lambda_2}$; otherwise take $l=0$. These choices attain the asserted error. This is an algebraic minimum with free first derivatives at fixed value. For a globally constrained $0\le w\le1$, an interior mark at value zero or one also has zero gradient. The unrestricted minimum is still a necessary lower bound in that case.

The matrix $S(w)=(1-w)S(0)+wS(1)$ is affine. Thus $\|S(w)\|\le\max(\|S(0)\|,\|S(1)\|)$. If both squared norms are below $1-\eta_0$, no scalar registration achieves tolerance $\eta_0$ at this one point. Conversely choose any fixed unit two-vector $v$. For $u=S(0)v$ and $b=(S(1)-S(0))v$, put $t=\min(1,\max(0,-u\cdot b/|b|^2))$, using zero if $b=0$. Then $|u+tb|^2$ lower-bounds $\lambda_1$ for every blend value. A lower bound exceeding $1+\eta_0$ rules out every scalar blend by overextension. Both tests concern the exact same raw field and the same registered material mark; they do not exclude a change transverse to its displacement. With sampled floating derivatives the tests are numerical diagnostics until enclosed.
