# Exact latitude moments for both shape traces and scalar Gauss reconstruction from a moving oval

Replace the physical short ring of the [signed-curvature reference](R938-a-thick-closed-reference-with-a-finite-negative-curvature-layer.md) by a straight circular cylinder of the same axial length $.105$. Keep its waist, far height $.1155$, signed-curvature mantle, cone and pole. This is another fixed initial metric. The entire initial closed surface has reach at least $.235$ and $2\le D<2.304$. Indeed the mantle, all signed circles at its join, and their slab proof remain identical. The middle portion is now a single cylinder with signed radius $1+b$ and disjoint end heights, and norm at most $\sqrt{1+.1155^2}<1.007$. The unchanged marked endpoints of each working cylinder can move by the exact planar arclength-parametrized convex oval times a vertical interval. The helical disk and cone data on the other side of the mantle can be used after a common rigid motion. These statements prescribe two true end pieces. They do not yet join them by an isometry.

Let $t=v_1-v$ increase inward from the cylinder toward the pole cone, $0\le t\le H$, and use material angle $u$ of period $2\pi$. Write $p(t)=p(v_1-t)$, $g=dt^2+p^2du^2$ and $K=-p_{tt}/p$. On the cylinder end $p=1,p_t=0$. For a candidate immersion put $e=X_u/p$, $T=X_t$, $\nu=e\times T$ and use the sign convention $l=-\langle\nu,X_{uu}\rangle/p^2$, $m=-\langle\nu,X_{ut}\rangle/p$, $n=-\langle\nu,X_{tt}\rangle$. At the oval $l=\kappa_w(u)$, $m=n=0$, with $\kappa_w$ its positive curvature in true material arclength.

## Two exact latitude boundary functions

Gauss and Codazzi are
$$
ln-m^2=K,\qquad (pl)_t=m_u+p_t n,\qquad (p^2m)_t=p n_u.
$$
These follow from $\nabla_e e=-(p_t/p)T$, $\nabla_e T=(p_t/p)e$, $\nabla_Te=\nabla_T T=0$. For a $C^2$ immersion the same Codazzi equations hold distributionally by the [weak frame argument](R938-the-whole-circle-Codazzi-obstruction-for-the-helical-pole-and-short-ring.md); integration in $t$ against smooth angular tests then gives all Fourier-mode identities below. In particular $\overline{p^2m}=0$ throughout.

Write $n_k(t)$ for the complex Fourier coefficient at $k$. Starting with the actual oval, define
$$
 I_k(t)=\int_0^t p\,n_k\,dr,\quad
 D_k(t)=\int_0^t p_t n_k\,dr,\quad
 B_k(t)=\int_0^t I_k(r)/p(r)^2\,dr .
$$
Then $m_k=ik I_k/p^2$ and $p l_k=\kappa_{w,k}+D_k-k^2B_k$. Given actual cone-end traces $l^c,m^c,n^c$ in the same inward frame, matching the first two functions is precisely the pair of moments
$$
\int_0^H p\,n_k\,dt=\frac{p_c^2m^c_k}{ik},\qquad
\int_0^H\left[p_t-k^2p\int_t^H\frac{dr}{p(r)^2}\right] n_k(t)\,dt
=p_c l^c_k-\kappa_{w,k}
$$
for each $k\ne0$. At $k=0$ the second moment remains, and compatibility requires $m_0^c=0$. The latter holds for a regular marked rotational pole disk with bounded second form, by integrating the second Codazzi equation through its pole. Impose $n(0,u)=0$ and $n(H,u)=n^c(u)$ by a lift. All moment corrections below are supported away from the two ends.

For every mode these trace constraints have an explicit linear right inverse. Divide the second density by $p$ and call the quotient $Q_k=p_t/p-k^2\int_t^H p^{-2}$. Its derivative is
$$
Q_k'=\frac{k^2-p_t^2-Kp^2}{p^2}.
$$
Everywhere on the reference $|p_t|<.908$, and $Kp^2=-p p_{tt}<2.39$ by the signed layer estimates ($|p_{tt}|<1.71$ on the caps of the closing turn, $<2.39$ in its middle, $<.688$ on the negative layer). Thus $Q_k'>0$ for $|k|\ge2$. Take a positive smooth bump $b$ on the active open annulus, vanishing in the flat cylindrical end interval and to at least second order at its own endpoints. With $x$ its normalized inward coordinate, use $(1-x)b,xb$. The ratios of their second moments to their first are strictly ordered because $Q_k$ and $x$ are strictly increasing. For example, cross-multiplication gives a positive double integral of $(Q_k(t)-Q_k(r))(x(t)-x(r))$ against the positive density $p(t)b(t)p(r)b(r)/2$. For $|k|=1$ the same construction inside the open negative layer works since $1-p_t^2-Kp^2>0$ there, or use positive bumps on two disjoint subintervals of that layer. For $k=0$, one positive bump supported where $p_t<0$ has nonzero second moment. Inverting these real two-by-two matrices (one scalar for $k=0$) matches every prescribed finite set of modes, preserves real Fourier conjugacy, and leaves the two endpoint values of $n$ unchanged. Adding any free smooth field after subtraction of its own moments preserves the matched traces. For smooth periodic target traces this also works on the complete Fourier series: for $|k|\ge2$ the common two-bump determinant grows like $k^2$ with a nonzero leading coefficient, by strict monotonicity of $-\int_t^H p^{-2}$. Entries and inverse entries thus have at most polynomial growth. Smooth Fourier coefficients and all their derivatives still decay faster than every power. The scalar Gauss equation must subsequently be satisfied, so a projected field alone does not establish an immersion.

## Actual closed annulus reconstruction

Start with $X(0,u)=W(u)$, $e(0,u)=W_u$, $T(0,u)=e_z$, $\nu=e\times T$. Set $C=(e,T,\nu)$ as a matrix of columns. Along the inward material rays solve
$$
 X_t=T,\qquad C_t=CG,\qquad
 G=\begin{pmatrix}0&0&m\\0&0&n\\-m&-n&0\end{pmatrix}.
$$
This always gives an orthonormal frame. For a sufficiently smooth trial field satisfying the remaining scalar equation $ln-m^2=-p_{tt}/p$, define
$$
 B=\begin{pmatrix}0&p_t&pl\\-p_t&0&pm\\-pl&-pm&0\end{pmatrix}.
$$
Direct multiplication shows $B_t-G_u+[G,B]=0$ by the three displayed equations. Consequently $(C_u-CB)_t=(C_u-CB)G$, with zero starting value by the actual oval Frenet equations. Hence $C_u=CB$. It follows that $(X_u-pe)_t=0$ with zero initial value, so $X$ induces the prescribed full metric, has the prescribed second form and is periodic in $u$. The calculation works piecewise for matched smooth pieces with continuous data and matching frame jets. It uses neither division by $l$ nor elliptic Cauchy evolution.

To join to the supplied cone, require a **single** rigid placement carrying its entire marked position and $e,T$ frames to those at $t=H$. The traces just matched include the meridian curvature, mixed curvature and circle curvature, so the common metric and the agreed frames give equality of all second Cartesian jets at that seam. The opposite seam uses the true moving vertical cylinder. Embedding and reach through both caps and the entire time interval are separate requirements. For imperfect finite fields the radially integrated positions need independent angular differentiation to test $X_u=pe$ and the three true Gram components. Neither the skew frame integration nor the exact linear moment eliminations certify that last scalar Gauss or the terminal rigid placement equations hold.


The [weak positive-curvature window](R938-a-weak-positive-curvature-window-at-the-true-straight-oval.md) rules out a thick terminal extension on this particular straight-ring reference family. The exact linear moment identities and conditional reconstruction above remain valid; the next constructive input must change the waist-side curvature profile.
