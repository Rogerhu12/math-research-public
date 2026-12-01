# A full interior moving-amplitude estimate on the positive body from a Cauchy kernel along the true angular characteristic

For every genuine zero on the closed $s=0$ [R244 component](../results/R244-positive-continuum-with-one-pointwise-amplitude-exit.md), at the original selected metric and implicit parameter, one has
$$
 \sup_{1/3\le r\le3/8}
 \big(\|(T-Q_b)_1(r)\|_\infty+\|(T-Q_b)_2(r)\|_\infty\big)
 <4.961\,10^{-7}<5.6\,10^{-7}.
$$
The interval lies strictly between the true turning root and the old physical cap entrance $9/10$. Both components have unrestricted Fourier support. The [verifier](../notes/astra-fa7bea82-positive-char-gates.py) checks 50 closed output cells. The real state and all three homotopy equations, the even root trace, the root mean charge, and the state-dependent exterior and both independent means are those of R244. Its compactness for sufficiently small positive $s$ on each pinned bridge also preserves strictness here, for instance with $5.5\,10^{-7}$.

## A local Cauchy estimate

Write the real pair $p=(u,v)=T-Q_b$, $z=\Pi_\phi v$, $m=\Pi_\phi T_2$, $S_T=T_1^2+KT_2^2$, $d=-\beta I_\phi S_T$, $s=-\gamma m>0$, $\mu=\sqrt K,\ \sigma=s\mu$. The notation in this paragraph is local to a compact interval on which $K>0$. Equation [R223](../results/R223-oriented-positive-secant-slope-free-Hilbert-conjugation-and-sharper-charged-comparison.md) in the original moving angle reads
$$
 (\partial_r-d\partial_\phi)u=-sK v_\phi+F_1,\qquad
 (\partial_r-d\partial_\phi)v=s u_\phi+F_2 .
$$
With $W=Q_b,\ V=(T_1+W_1)u+K(T_2+W_2)v,\ J_K(x,y)=(Ky,-x)$,
$$
 F=\gamma z J_K W_\phi-\beta I_\phi(V)W_\phi+
 \beta(-u,v)-\beta[S_T p+V W]-t g_b .
$$
Fix any real output $(r_0,\phi_0)$. Follow the actual scalar characteristic $\Phi'=-d(r,\Phi),\ \Phi(r_0)=\phi_0$, introduce $x=\int_{r_0}^r\sigma\,dr,\ y=\phi-\Phi(r)$, and put $U(x,y)=u(r,\Phi+y)+i\mu(r)v(r,\Phi+y)$. Then
$$
 (\partial_x-i\partial_y)U=c\,\partial_y U+
 (F_1+i\mu F_2)/\sigma+i\,\frac{K'}{2K\sigma}\Im U,\qquad
 c=\frac{d(r,\Phi+y)-d(r,\Phi)}{\sigma}.
$$
In particular $|c|\le\Lambda |y|,\ |c_y|\le\Lambda$ on a true optical disk $x^2+y^2<\rho^2$, where $\Lambda=\sup\|d_\phi\|_\infty/\sigma$. No derivative of the unknown state is required in this coefficient. Take $0<\rho<\pi/4$ within a positive radial window $J$ containing the preimage of the disk. Set $q=\sup_J\max(1,\mu),\ s_+=\sup_J\sigma$ and let $P_J$ bound the full radial-angular $L^2(dr\,d\phi/(2\pi))$ norm of $p$ on $J$. Fourfold periodicity gives
$$
 \|U\|_{L^2(\mathrm{disk},dx\,dy)}\le P_U
 =\sqrt{\pi s_+/2}\,qP_J .
$$
Indeed the angular slice has length at most $\pi/2$ and occupies at most one period, even after the real translation by $\Phi(r)$.

Use the plane fundamental solution of $\partial_x-i\partial_y$, $G=1/[2\pi(x-iy)]$, with $|G|\le1/(2\pi r'),\ |\partial_yG|\le1/(2\pi {r'}^2)$, $r'=(x^2+y^2)^{1/2}$. This kernel identity follows by the ordinary boundary integral on a punctured disk. In the product with the cutoff $\chi=(1-{r'}^2/\rho^2)_+$, the free cutoff derivative gives at most $\int_{\rm disk}|U|/(\pi\rho^2)$. Integrate $c\partial_y U$ by parts. Its terms involving $\partial_yG$ and $c_y$ cost $2\Lambda\int\chi |U|/(2\pi r')$; the term with $\partial_y\chi$ costs at most $\Lambda\rho\int |U|/(\pi\rho^2)$. The puncture does not leave a scalar point charge, since $c(0,0)=0$ and $|c|\le\Lambda |y|$. The kernel is local to this moving-angular disk. Its normalized term $I_\phi(V)$, however, remains the full periodic primitive including its mean subtraction.

Let $A,D$ be native upper bounds for the component-sum angular sup and first derivative sup of the fixed $W$, $X=5.6\,10^{-7}$, $Z=6.667889\,10^{-9}$. Use the following coefficient upper bounds on each original cell, then maximize each on the chosen $J$ (here $q_r=\max(1,\mu)$):
$$
 \begin{split}
 L_c&=\big[|\beta|(1+3q_r^2(A+X)^2)+|K'|/(2K)\big]/\sigma,\qquad
 \Lambda=2|\beta|q_r^2(A+X)^2/\sigma,\\
 L_n&=.454|\beta|q_r D\max(1,K)(2A+X)/\sigma,\qquad
 L_m=\gamma\mu q_rD/\sigma,\qquad L_g=q_r g_0/\sigma .
 \end{split}
$$
The local reaction plus $K'$ term costs $L_c|U|$: $S_T\le q_r^2(A+X)^2$ and $|V|\le q_r(2A+X)|U|$. For the nonlocal term the true normalized $I_\phi:L^2\to L^\infty$ norm is below $.454$ by Cauchy--Schwarz on the signed nonzero frequencies $4\mathbb Z$, giving $L_n\|p(r)\|_2$. In the independent mean-speed row the weighted norm of $J_K W_\phi$ is $\mu\|(W_{1,\phi},\mu W_{2,\phi})\|$. The last known ordinary source is the unaltered moving $g_b$, with its complete native angular budget $g_0$ and $t\le1$. Finally $\|d_\phi\|_\infty\le2|\beta|\|S_T\|_\infty$ pays the zero mode of $S_T$ in its projected derivative.

The integral of $\chi/(2\pi r')$ is $2\rho/3$. For any $0<\epsilon\le\rho$ split the potential $\int\chi |U|/(2\pi r')$ at $\epsilon$; the inner piece costs $\epsilon q X$, the outer at most $\sqrt{\log(\rho/\epsilon)/(2\pi)}\,P_U$. For the nonlocal angular-independent bound, integrating this kernel first in $y$ costs at most $\log(3\rho/|x|)/\pi$. The $L^2(dx)$ norm of that function on $[-\rho,\rho]$ is less than $1.05\sqrt\rho$, since $2[(\log3)^2+2\log3+2]/\pi^2<1.05^2$. Changing $dx=\sigma\,dr$ in the remaining input norm gives
$$
 |U(0,0)|\le
 (1+\rho\Lambda){\sqrt{s_+/2}\,qP_J\over\rho}
 +(2\Lambda+L_c)\left[\epsilon q X+
 \tfrac12\sqrt{s_+\log(\rho/\epsilon)}\,qP_J\right]
 +\tfrac{2\rho}{3}(L_m Z+L_g)+1.05\sqrt{\rho s_+}\,L_nP_J . \tag{1}
$$
The bound is independent of the observation angle. Thus the sum of the two separate component suprema at $r_0$ costs $1+1/\mu(r_0)$ times its right-hand side.

## The local full-state input and calculation

In the charged comparison put $e=p-tU_{\rm trial}$, with R184's complete signed trial. R244 gives $E_b(e)<4.83\,10^{-9}$ for $t>0$; at $t=0$ the state equals its baseline. Use the actual positive [R156 completed squares](../results/R156-positive-root-mean-charge-and-whole-source-dual.md) separately on every Gram cell. They dominate the sum $w h\|e_H\|_2^2+w g\|e_L+G^{-1}d\,(\Pi e_2)\|_2^2$ and its independent nonnegative scalar term, where $h,g>0$ and the scalar shear has norm $\le\sqrt{V/g}$. Here $V$ is the original Gram scalar. Writing $w_*=\inf_J w\min(g,h)$, $H=\sup_J\sqrt{1+V/g}$, gives by triangular reconstruction
$$
 P_J={4.83\,10^{-9}\over\sqrt{w_*}}+
 \big[H\,(Z+3.84\,10^{-10})+2.32\,10^{-9}\big]\sqrt{|J|}.
$$
The true scalar is restored in the same norm as the shear, explaining the $1$ under the square root. The last two trial bounds and all its scalar Fourier factors are those of R189/R244. Every interval's use of the charged total is a complete estimate for its own point evaluation.

The original $g_0,A,D$ come jointly from the complete PRIMITIVE packet, entries source[0], cap[0], cap[1] in units $2^{-112}$. These component-sum absolute bounds include the base and scaled direction, and the shared actual $\delta_*$. The intrinsic $K,K',\gamma,\beta$ use both directed ends of each native whole-jet box; this compact positive interval is beyond the selected metric control's support $[1/20,9/50]$. The original whole $|\eta|$ domain is retained. Use $-m\ge1.06789$ from $|m_b|>1.0679$ and $Z$, and $-m\le A+Z$. The local enclosures use the complete 4650-row Gram archive with raw SHA-256 4e484ea66cee635b83b022d75839ab371e4d4b445d36e267ce5cada6248c36fe, original gauge mask SHA-256 95b8839379543e7e9323953eb9b818d6a8753ffb7047e8eaa49807d5719f5502, all 4656 original packets (whole log SHA-256 658db1f0771527ae4f4b5268c0642e31172621114a832509754163ad0b1c34ab), and byte-pinned native row parts.

For each closed output cell $[a,b]$ and proposed $\rho$, the verifier chooses a common enclosing $J=[l,h]$ with $\int_l^a\sigma_-\ge\rho,\ \int_b^h\sigma_-\ge\rho$, using exact intersections and directed positive lower $\sigma_-$. This puts the disk for **every** output point of the cell inside the same actual positive metric window. Assess (1) for each complete choice, using $\epsilon=\rho/d$ for nine positive $d$'s, and then minimize the valid bounds. The largest of the 50 cell results, including both real endpoints, is $<4.961\,10^{-7}$. There are 1015 common marked intervals in the verifier's $[.27,.43]$ working cover. This local result uses uniform positive ellipticity within each selected disk; the turning root is a separate interval.

## Reproducible receipt

Verifier SHA256: `3d401f3cb0d4ab0c482e241e21ea82769812c1d68f62a8d275afd765a2a56474`. Its four positional inputs are the original native parts directory, complete PRIMITIVE log, original Gram gzip and original gauge mask, respectively. The complete successful output was:

    true original mark intervals 1015 output cells 50 pointwise bound 4.960220496736577e-07

The rational assertion checks the stated strict bound before the displayed conversion. All known source budgets and completed squares are from the original inputs; this is a new interior receiver.
