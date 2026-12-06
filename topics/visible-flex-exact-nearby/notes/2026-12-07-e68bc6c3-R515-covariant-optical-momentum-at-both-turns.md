# Optical momentum with first derivatives of the physical coefficients

Use the true labels and the optical cylinder of R516, the self-adjoint anchor of R517, and $n=3j$, $\mu=|n|S/\pi$. Write $\omega=\pi/S$, $P=\log\sqrt h$, $P_0=\tfrac16\log\sin(\omega s)$, $G=w^2 V/(Jh)$, and $p=P-P_0$. The reference curvature potential of the complete two-turn comparison has $G_0=-\omega^2/36$. In fact $-(e^{P_0})_{ss}/e^{P_0}+G_0=(5/36)\omega^2\csc^2(\omega s)$.

## Exact change of momentum at both ends

The quadratic Lagrangian in $Y$ is one half of
$$
 (Y_s-P_sY)^2-(Y_x-P_xY)^2-GY^2 .
$$
Use the momentum $\pi=Y_s-P_sY$. With the physical and comparison Hamiltonians written in the same variables, their exact difference is
$$
 p_sY\pi-P_xYY_x+\tfrac12(P_x^2+G-G_0)Y^2 .
$$
There is no second derivative of the physical optical speed in this form. The mixed term denotes a symmetrized quadratic form under complex polarization.

Here is the change in the fast coefficient at each turning circle. Let $t$ be inward material time, $\epsilon=d\tau/dt$, $s_e$ inward optical time, $c_0=-M/C$ and $C=B_{\theta\theta}$. Put $\varkappa(t)=-k/t$, $D_c=\partial_\tau+c_0\partial_\theta$, and $A=(2/3)\sqrt{\varkappa(0)}H'_e/Q_e$. On the smooth root germ $s_e=t^{3/2}A(t,\theta)$ in the actual optical angle. The half-sum and half-difference transport identities read
$$
 D s_e=\sqrt t\,g x_\theta,\qquad
 D x=\sqrt t\,g(s_e)_\theta,\qquad
 D=\partial_t+\epsilon c_0\partial_\theta,\qquad
 g=\sqrt{\varkappa}/Q .
$$
At the root $D x_\theta=-\epsilon(c_0)_\theta H'_e$. Differentiating $(3/2)A+t D A=gx_\theta$ once gives $D\log A=(3/5)(D\log g-\epsilon(c_0)_\theta)$. The true $x$-constant time derivative at zero agrees with $D$, since $D x=O(t^2)$. Hence
$$
 P-P_0=p_{00}(x)+p_{01}(x)s_e^{2/3}+O(s_e^{4/3}),\qquad
 p_{01}=A^{-2/3}\left[
 \frac{\varkappa_t}{5\varkappa}+
 \epsilon\left(\frac{g_m}{2}+
 \frac{D_c\log Q+(c_0)_\theta}{10}\right)\right]_{e},
$$
where $g_m=-u-D_c\log W$ is the R515 material coefficient. In particular if $Y=A_s s_e^{1/6}+A_f s_e^{5/6}+\cdots$, then
$$
 \pi=\epsilon(2/3)(A_f-p_{01}A_s)s_e^{-1/6}+o(s_e^{-1/6}).
$$
This is an actual shift of the endpoint variable. Both sides of the original polar matching equation must be written with this same shift.

At the root, the R505 density identity gives $D_c\log Q+(c_0)_\theta=u B_{ss}/C+v_\tau F/(CW)$. Also $g_m=-u+2v_\tau F/(CW)$. If $H_e=h_e\circ\Phi_e$ in the normalized angle of R516, then $A^{-2/3}=(3q_0/(2\sqrt{\varkappa}\,h'_e))^{2/3}$. Thus the only angular inputs needed in this shift are the true first derivative of the endpoint label, $B_{ss}/C$ and the signed residual. For a numerical enclosure use $|v_\tau|<5$, $W>.63$, $-C>.38$ and $|F|<1.885\cdot10^{-9}$ at either root. The determinant identity gives $B_{ss}/C\ge-|F|/C^2>-.000000014$. The R496 complete material turn cells give upper bounds $.219371$ and $.061772$ at south and north. The biased shift $v+c_*$ changes neither $C$ nor $B_{ss}$, and $F_c=F$ at each root. R498 bounds the mean $q_0$ at $c=0$, with relative change below $2\cdot10^{-10}$ by R516. Substitution of the directed R487 root jets and the actual R516 label first derivatives gives
$$
 -.731<p_{01,S}<-.480,\qquad -4.121<p_{01,N}<-3.539 .
$$
[Directed physical turn jets](2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json) · [True turning cells](2026-12-06-e68bc6c3-R487-low-schur-complete-material-receipt.json) · [Complete unshifted model](2026-12-07-e68bc6c3-R515-complete-optical-cosecant-reference.md)

## A derivative estimate uniform in the reference mode

Take the Wronskian-one row $E_n$ of the complete two-turn comparison, and write $X=\omega s$, $d=\min(X,\pi-X)$ and $\mathcal C E_n=(\partial_s-P_{0,s})E_n$. For $\mu\ge2$, on $d\ge1/\mu$ the Sonin estimate used in that comparison implies
$$
 \|\mathcal C E_n\|/\sqrt{|n|}
 \le \sqrt{B(\mu)}
 \left(\sqrt{1+\frac{5\pi^2}{144}}+\frac16\right).
$$
Indeed $\sin X\ge 2d/\pi$ and $|\cot X|\le1/d$. The Sonin norm here is the sum over the two normalized basis columns of $|E_i|^2+|\partial_s E_i|^2/(n^2+5\omega^2\csc^2X/36)$, bounded by $B(\mu)/|n|$ in exactly the midpoint proof.

For the southern endpoint $X=d\le1/\mu$, use the hypergeometric series at $\sin^2(X/2)$. For either exponent $v=1/6,5/6$, the absolute successive term ratio is at most
$$
 \frac{1/4+(v+k)^2/16}{(v+1/2+k)(k+1)}\le 3/8
$$
for $k\ge1$; for $k=0$ use $|\mu^2-v^2|\le\mu^2$ directly, giving the same bound. Its first ratio is at most $\mu^2X^2/[4(v+1/2)]$. It follows that
$$
 |f_a'-a\cot X f_a|\le1.92\,\mu^2 X^{a+1},\qquad
 |f_b'-a\cot X f_b|\le(16/15)X^{-a}+.96\,\mu^2X^{b+1}
$$
for $a=1/6$, $b=5/6$; the primes in this display differentiate in $X$. Use the derivative series $\sum k\,|T_k|\le |T_1|/(1-3/8)^2$. With $r_c=3\,2^{-2/3}\Gamma(2/3)/\Gamma(1/3)$, $\lambda=\mu d\le1$, $\gamma=5/(324\mu^2)$ this gives
$$
 \frac{\|\mathcal C E_n\|^2}{|n|}
 \le \frac32\left[
 \frac{1.92^2}{r_c}\lambda^{2+2a}
 +r_c e^\gamma\left((16/15)\lambda^{-a}+.96\lambda^{1+b}\right)^2\right].
$$
At the northern endpoint multiply this right-hand side by at most $3$ for the exact transfer matrix, using the reverse inward clock. Thus the only possible weight beyond the uniform interior bound is $(|n|s_e)^{-1/6}$. The physical mixed coefficients are integrable against this weight: $p_s=O(s_e^{-1/3})$, $P_x=O(1)$; $G=O(s_e^{-2/3})$ multiplies two undifferentiated rows. These facts concern propagation in a fixed smooth optical coordinate. They provide an alternative to absolute-value estimates on the second-order optical potential; a quantitative bound for the full opposite-direction interaction is still needed.

For scale, on the physical field at $c=0$, two-ended material propagation with 256 angular samples gave $\int\sup_x |(\partial_s\pm\partial_x)P-P_{0,s}|ds$ approximately $4.359$, $4.411$, $4.461$ and $4.466$ on the trimmed intervals $s/S\in[\delta,1-\delta]$ at $\delta=.003,.001,.0003,.0001$. The two signs agree by reflection. These are numerical diagnostics; the untrimmed weighted integral and a directed error are not supplied by these samples.
