# The positive strip can have arbitrary elliptic coefficients

**Proved.** In the [large-coefficient reduction](./R940-the-large-coefficient-Airy-system-has-only-a-finite-obstruction-off-one-shifted-arithmetic-set.md) keep the hypotheses on $a,b$, the shifted arithmetic condition and the same function spaces. In (1) of that result take arbitrary real smooth $E,I,c,d$ vanishing to the left of the turn, with bounded smooth quotients by $t^3$ on the right. Instead of any smallness assume
$$
                 t-E-I^2/4>0\quad(0<t\le T).                             \tag{1}
$$
Assume the returned trace in (3) there, modulo a compact map, has only the following block on the nonzero modes. On positive and negative inputs separately it is multiplication by a smooth $\pi$-periodic function $\beta_\sigma(z)$, $\sigma$ the sign of the input, followed by projection to the nonzero modes. Require $|\beta_\sigma|\le1$. Then the same integral equation is **Fredholm of index zero**. There is no smallness condition on the trace remainder or on the elliptic coefficients. If the homogeneous problem is injective the corresponding inverse bound holds. The statement applies to the full signed system, with no angular symmetry requirement.

In particular the geometric coefficients
$$
     E=t-B_{tt}/B_{zz},\qquad I=2B_{tz}/B_{zz}
$$
of any positive definite form $B$ automatically give (1). For $\alpha=\sqrt{t-E-I^2/4}$ and $\lambda_\pm=i\sigma I/2\pm\alpha$, the frozen exterior decaying condition on $(p,p'/|j|)$ is $p'/|j|=\lambda_- p$. Its returned multiplier is
$$
         \beta_\sigma=\frac{\lambda_-+\sqrt T}{\lambda_--\sqrt T}
                    \quad\text{at }T ,
$$
of modulus strictly less than one. The hypothesis on the remainder is a real condition on a disk solve. We do not infer it from the sign of curvature alone.

## Isolation of the elliptic term

Use $m=|j|$ and the integral equations (6)–(10) of the linked result. The unknown nonzero pair is now written $v_j=(p_j,r_j)$, with $r_j$ representing $p'_j/m$. Modulo compact operators the linear part takes the form $S+\mathcal H$. Here $S$ is exactly the negative resonance operator from (10) there, with $S^2$ compact. We describe $\mathcal H$ first with $E,I$ cut off by a common smooth scalar $\chi$ equal to zero for $t\le2\epsilon$ and one for $t\ge3\epsilon$, $0\le\chi\le1$, $3\epsilon<T$. In formulas involving the cutoff use $E,I$ for the cut coefficients. The gap in (1) remains bounded below by $c_*t$ with a fixed $c_*>0$ independent of $\epsilon$, by concavity in $\chi$ and the original gap.

On mode $j\ne0$ consider the following operator $H_j(z)$ on **one** continuous input pair $v=(v_1,v_2)$, with $z$ held constant. Its output is $(y,y'/m)$, where
$$
 \begin{aligned}
 y''-m^2t y&=-m^2(E v_1-i\sigma I v_2),\\
 y'(l)-s_m y(l)&=0,\\
 y'(T)/m+\sqrt T y(T)&=\beta_\sigma(z)(v_2(T)-\sqrt T v_1(T)).           \tag{2}
 \end{aligned}
$$
Use the same shifted scalar inverse, including any finite choices $s_m$. If $H_{j,h}$ is the $h$-th Fourier coefficient in the frozen variable $z$, set
$$
                  (\mathcal H v)_j=\sum_{k\ne0} H_{j,j-k}v_k .            \tag{3}
$$
The means are omitted. For fixed $j$ each block is compact by integration and the scalar ODE. Derivatives of every fixed order in $z$ are bounded in the single-mode norm $\|v\|_m=\sup(|v_1|+|v_2|)/w_m$ uniformly in $m,\epsilon$, by (5) of the linked proof and the estimates there on $m^2 t_+^3$. In particular truncation in $j-k$ is arbitrarily accurate by summation with the factor $C(1+|j-k|)^{r+1/6}$ accounting for both weights.

To verify the decomposition for the cut system, write
$$
 (\partial_z+b)J=\partial_z^2(Ep+Iq)
        +\partial_z\{cp+dq+b(Ep+Iq)\}+b(cp+dq)-b_z(Ep+Iq).
$$
All but the first term yield compact contributions. Each has at least a factor $1/m$ left over in the $m^2t_+^3$ estimate, and finite outputs are compact by integration. In the first term replace $q_k$ by $-i\,\mathrm{sgn}(k)r_k$ by (8) of the linked proof. The error is compact by the extra $1/|k|$ on high inputs of the product, the small high tail of products with finitely many input frequencies, and compactness on finite output projections. Changing input sign to output sign across the convolution is compact too, since opposite signs at large frequencies require arbitrarily large frequency differences. The boundary multiplication works the same way with compact finite rows. This proves (3).

For fixed cutoff, $\mathcal H S$ and $S\mathcal H$ are compact. For the first product the outputs of $S$ on $[2\epsilon,T]$ decay exponentially at large frequencies and only these restrictions and the terminal data enter (2). For the second, (5) of the linked proof gives exponentially small outputs of (2) for $t\le\epsilon$, with the same bound for $y'/m$ in our weights. For $t\ge\epsilon$ the $R_m$ in (10) there is exponentially small. These statements imply compactness by bandwidth truncation followed by truncation of finitely many output modes, using the rank-one range of each $S$ mode or the compact blocks of (2).

The uncut operators are obtained as norm limits. Indeed in the reflected part the contribution of $t\le3\epsilon$ has weighted integral bounded by
$$
 C m^2\int_0^{3\epsilon} t^{5/2} e^{-m\Phi(t)}\,dt
              \le C\min(m^2\epsilon^{7/2},m^{-1/3})\le C\sqrt\epsilon .
$$
The corresponding direct term is at most $C\epsilon^2$ by the substitution $u=\Phi(t)$. The estimates hold for every fixed number of angular derivatives of the symbols and the same convolution bounds apply. Thus both compact products persist. It remains to invert $I-\mathcal H$ modulo compacts, **uniformly** as the cutoff is removed.

## Frozen inversion, including the incoming trace

For a fixed cutoff and large $m$, solve $(I-H_j)v=D$ by setting $v=D+(y,y'/m)$ in (2). Write $Y=(y,y'/m)^{\mathsf T}$,
$F=E D_1-i\sigma I D_2$. Then
$$
 Y'=m\begin{pmatrix}0&1\\ t-E&i\sigma I\end{pmatrix}Y+
                       \binom{0}{-mF}.
                                                                         \tag{4}
$$
At $T$ the row of $Y$ is now
$$
           L=(\sqrt T(1+\beta_\sigma),1-\beta_\sigma),\qquad
           LY=\beta_\sigma(D_2-\sqrt T D_1).
$$
In particular $L(1,\lambda_+)^{\mathsf T}$ is uniformly separated from zero. Indeed $|\lambda_++\sqrt T|>|\lambda_+-\sqrt T|$ there and $|\beta_\sigma|\le1$.

At $t=\epsilon$ the left homogeneous Airy condition has become
$$
                   Y_2(\epsilon)=k_m Y_1(\epsilon),\qquad
                               k_m\longrightarrow\sqrt\epsilon .         \tag{5}
$$
Here and through the next construction the large-frequency threshold may depend on $\epsilon$. To check (5), use the left solution from (5) of the linked proof. On the positive axis its growing term is $m^{1/6}D_*(m^{2/3}t)$, with a multiple of $R_m$ of at most polynomial size. The growing term dominates at $\epsilon$. Indeed the Wronskian with the decaying Airy function and its exponential bound give a lower bound $c_\epsilon e^{m\Phi(\epsilon)}$ at $\epsilon$ for the sum of its value and derivative divided by $m$. The ratio of derivative to value after division by $m$ is bounded there. To see this and the limit directly, rescale the positive increasing convex growing term to value one at $\epsilon$ and use the variable $u=m(\epsilon-t)$. On every fixed bounded $u$ interval in $[0,\infty)$ it is between zero and one and has uniformly bounded second derivative. The first derivative at zero is bounded by the secant and second derivative on $[0,1]$. Every limit solves $y_{uu}=\epsilon y$, is bounded on the half-line and has value one at zero, hence equals $e^{-\sqrt\epsilon u}$. This proves (5). It also shows that extension of data satisfying (5) back to $l$ has bounded norm from $|Y(\epsilon)|$ for fixed $\epsilon$ and large $m$. On $[0,\epsilon]$ use monotonicity of both the growing function and its derivative, and on the negative interval the polynomial bounds divided by the large endpoint value. The decaying term is bounded using the same polynomial estimate for its coefficient.

On $[\epsilon,T]$ use the columns $v_\pm=(1,\lambda_\pm)^{\mathsf T}$ and order them $-,+$. With $P$ this matrix, let $Y=PZ$. The equation is
$$
 Z' =m\,\mathrm{diag}(\lambda_-,\lambda_+)Z+
          m\frac{F}{2\alpha}(1,-1)^{\mathsf T}-P^{-1}P'Z .                \tag{6}
$$
The last coefficient and each of its angular derivatives are bounded for fixed $\epsilon$. The boundary conditions become
$$
 Z_-(\epsilon)=u_m Z_+(\epsilon),\qquad
 Z_+(T)=v_* Z_-(T)+g_*
$$
with $u_m\to0$ by (5), independent of $z$, and $v_*$ uniformly bounded. All fixed angular derivatives of $v_*,g_*$ are bounded independently of the cutoff, with factor $\|D\|_m$ for $g_*$, by the separated right row.

For clarity let $D$ be constant with respect to the frozen parameter when taking angular derivatives. Use the ordinary unweighted supremum norm on the two components on $[\epsilon,T]$. Integrate the minus equation forward and the plus equation backward with propagators $\exp(m\int_s^t\lambda_\pm)$. The propagators and each fixed angular derivative are bounded by
$$
                    C_\nu e^{-c m|\Phi(t)-\Phi(s)|}                     \tag{7}
$$
in their respective directions. Indeed $\alpha\ge\sqrt{c_* t}$ and all fixed angular derivatives of $\lambda_\pm$ are bounded by constants times $\sqrt t$, independently of $\epsilon$, so polynomial factors are absorbed in the exponential. The uncoupled integrals of the forcing $mF/(2\alpha)$ and their angular derivatives are bounded uniformly by $C_\nu\|D\|_m$. Here $|F|$ and its derivatives are bounded by $C t^{3-1/4}\|D\|_m$, so division first by $\alpha$ and then by $\sqrt t$ in changing variables to $\Phi(t)$ costs only one power of $t$. The two endpoint values satisfy a two-by-two system with feedback $u_m v_*$ times the product of the two full propagators. This tends to zero with all fixed angular derivatives. This proves the same uniform bound including the boundary data. With any bounded additive forcing without the $m$ factor the response for fixed $\epsilon$ has norm $O_\epsilon(1/m)$, also after any fixed number of angular derivatives of the response operator, since $\Phi'\ge\sqrt\epsilon$. Thus the last term of (6) is absorbed by a Neumann series. More explicitly its operator and finitely many derivatives have norms tending to zero for fixed $\epsilon$, so the inverse and its derivatives converge to those of the identity. In particular the limiting upper bounds for the response to $D$ are independent of $\epsilon$.

The values at $\epsilon$ tend to zero in this estimate, including angular derivatives. The $F$ forcing vanishes up to $2\epsilon$, the right endpoint contribution crosses a positive distance, the feedback is bounded, and the last term of (6) has response tending to zero. The extension in (5) therefore costs $o_\epsilon(1)$ in operator norm for fixed cutoff. Since $1/w_m$ is uniformly bounded on the strip we have proved
$$
 B_j(z)=(I-H_j(z))^{-1},\qquad
   \limsup_{|j|\to\infty}\sup_z
       \|\partial_z^\nu B_j(z)\|_{m\to m}\le C_\nu                       \tag{8}
$$
with constants independent of the cutoff. This proof gives actual bounded inverses on the single continuous mode space at every sufficiently large $m$ for fixed cutoff. By (2), $B_j-I$ is compact on each such space.

## Assembling the modes

For fixed $\epsilon$ and fixed even $h$,
$$
                \sup_z\|H_{j-h}(z)-H_j(z)\|_{m\to m}=o(1),
                \qquad |j|\to\infty.                                    \tag{9}
$$
We give the details because frozen invertibility without slow variation would not justify multiplying the symbols. The two signs agree for large $m$, and the norms at $m,m'=|j-h|$ are uniformly equivalent. Subtract (2) for the same input at these frequencies using the $m$ operator. The left condition agrees, the unscaled right discrepancy is bounded by $C_h\|v\|_m$, and the bulk discrepancy is bounded by $C_h m w_m(t)\|v\|_m$. On $t\le\epsilon$ it is exponentially small relative to this bound, since the sources are supported above $2\epsilon$ and the $m'$ solution there is exponentially small by (5) of the linked proof. For sources on $t\ge\epsilon$ both the scaled derivative and value Green operators from $D$ have norm $O_\epsilon(m^{-2})$ in the weighted supremum norm. This follows by exponential decay for the reflected term and changing variables to $\Phi$ for the direct term. The terminal discrepancy costs $O(1/m)$ by (5) there. Changing the scaling of the output derivative from $1/m'$ to $1/m$ costs the same. This proves (9). The inverse identity and (8) give (9) also for $B_j$.

Define $B_j=I$ below the chosen threshold. Use formula (3) for $\mathcal B_*$ with the $B$ symbols. For a fixed $r$ the threshold can be increased so that its norm is bounded independently of $\epsilon$, by (8) through order $r+4$ and summation of the Fourier majorants as in (3). The two products of $I-\mathcal H$ with $\mathcal B_*$ are the identity modulo compact operators. In detail, multiplying two matrices of the form (3) produces blocks $A_{j,h}C_{j-h,k}$ in the sum from mode $j-h-k$ to mode $j$. Replacing $C_{j-h,k}$ by $C_{j,k}$ for each fixed $h,k$ changes the product by a compact operator. The difference tends to zero in norm by (9) and each finite block of the difference is compact since the identity parts cancel. Terms traversing a missing zero mode can only affect finitely many indices at fixed bandwidth and have a compact factor, as a nonzero shift does not come from an identity term. The high bandwidth tails are arbitrarily small in norm for both products by the differentiated bounds. The resulting frozen products are identity above threshold and identity plus compact blocks at the remaining finitely many output indices. This proves the assertion, with the identity used on the mean components.

In the quotient by compact operators the cut inverses are bounded uniformly. Hence the uncut $I-\mathcal H$ is invertible there by the norm convergence above and the Neumann series for a sufficiently small difference. Since $\mathcal H S$ and $S\mathcal H$ are compact and $I-S$ is invertible modulo compacts, the full operator is Fredholm. For the index deform $E,I,c,d,\beta_\sigma$ and the compact return to zero by a common factor in $[0,1]$. This is a norm-continuous path of the integral operators, preserving (1), the terminal bound and the same arithmetic shift. At zero the preceding large-coefficient result gives index zero. The same proof on invariant reflection sectors works by restriction when the data have the corresponding symmetries, since all parametrices commute with the reflection or can be averaged with their conjugates. This proves the claim.

The fixed boundary symbol is the only property of the positive exterior used beyond its action on trace spaces. An exterior with that symbol may still have a finite interior kernel requiring extra variables and conditions. Matching such a disk and constructing a large closed background are separate tasks.
