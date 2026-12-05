# Measuring a true foot derivative with values of the negative field on a strict interval

Write $A>0$ for the angular-speed coefficient, $\beta$ for the radial logarithmic-radius coefficient, $n=\sqrt{-K}$ and $q=n_t/n$ on a strictly negative time interval. In the material angle the R400 equations give $w_\pm=u\pm nv$ and
$$
 (\partial_t-Aw_{-k}\partial_\theta)w_k
   ={q\over2}w_k-\{\beta(1+w_k^2)+q/2\}w_{-k},\qquad k=\pm1 .
$$
Follow the true material ray $h_t=-Aw_k(t,h)$ labeled by its waist normal angle $\varphi$. In the formulas below $a=w_k(t,h)$ and $b=w_{-k}(t,h)$ are the two field values, not metric radii. Put $j=h_\varphi$, $W_a=\partial_\varphi a$ and $W_b=\partial_\varphi b$. Then
$$
 j'=-A W_a,\quad b'={q\over2}b-[\beta(1+b^2)+q/2]a,\quad
 W_b'=L W_b+M j',\quad
 L={q\over2}-2\beta ab,\quad M={\beta(1+b^2)+q/2\over A}.
$$
The value of $j$ can independently be evaluated by the R402 transport identity
$$
 j=-v(t,h)\exp\!\left[-\int_0^t\beta(1-ab)(s,h(s))\,ds\right].
$$
Its initial value is the true waist radius $-v(0,h(0))=d\theta/d\varphi$. All these formulas are valid for both signs. On a backward reconstructed leg one may carry $j$ multiplied by the common constant $\exp(\int_0^T\beta(1-ab))$ and undo that factor after integration.

For $0<t_0<t_1<T$, the contribution of this strict interval to the derivative of $H_k=\int_0^T\beta ab\,dt$ is
$$
 H'_{k,[t_0,t_1]}=\Lambda(t_0)W_b(t_0)+\int_{t_0}^{t_1}D\,dj,\qquad
 \Lambda(t)=\int_t^{t_1}\beta(s)a(s)\exp\!\left(\int_t^s L(r)\,dr\right)ds,\quad
 D=\Lambda M-\beta b/A .
$$
Indeed $\Lambda'+L\Lambda=-\beta a$, so integration by parts removes the propagated $W_b$, and $W_a=-j'/A$ removes the remaining angular derivative. The coefficients of this formula throughout the strict interval, including its terminal condition for $\Lambda$, require only the negative field values and $n_t/n$. The initial $W_b(t_0)$ is still a measured first jet.

For interval arithmetic choose any real constants $d_i$ on its consecutive cells. Discrete summation by parts gives
$$
 \int D\,dj=d_{m-1}j_m-d_0j_0+
 \sum_{i=1}^{m-1}(d_{i-1}-d_i)j_i
       -\sum_{i=0}^{m-1}\int_{I_i}(D-d_i)A W_a\,dt .
$$
A coarse true first jet suffices in the last sum when $D-d_i$ is small. This order of summation also avoids charging independent node errors twice per cell. The [implementation](2026-12-05-a95a6ced-guarded-adjoint-derivative-feet.mjs) evaluates $\Lambda$ backward by the scalar integrating factor, encloses its values throughout each cell, and takes $d_i$ to be the binary midpoint of the resulting $D$ interval. It intersects the outputs of several strict windows with the direct first-jet and the mass-Jacobian observations. The two omitted end intervals are paid by the original first jet. These identities and the strict-window procedure do not impose a sign on the true return's second derivative.