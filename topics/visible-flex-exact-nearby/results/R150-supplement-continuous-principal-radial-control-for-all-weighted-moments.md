# A continuous principal radial control for all weighted arithmetic moments

**Proved.** Fix an integer $d\ge2$ and the arithmetic flat-pole sphere with $\alpha=1+1/(2d)$. Put $t=\tanh x$, $m_j=d(1+4j)$, and normalize the latitude-even Legendre modes $y_j(0)=1$. The true moment map
$$
 v\longmapsto \bigl(\int_{-1}^1 v(t)y_j(t)^2\,dt\bigr)_{j\ge0}
$$
has a bounded real linear right inverse from $\ell^2_1$, into even $H^1$ functions supported in two compact radial blocks away from the poles and the turning latitudes. Here $\|r\|_{\ell^2_1}^2=\sum(1+j)^2|r_j|^2$. In particular the controls are continuous. This strengthens the earlier unweighted $L^2$ right inverse in the regularity that a perturbation of the principal radial coefficient actually needs.

The background construction is the [flat-pole sphere](R150-supplement-closed-flat-pole-sphere-arithmetic-modes-and-open-grip.md), with the [complete unweighted moment inverse](R150-supplement-flat-pole-full-resonance-radial-moment-right-inverse.md). The same construction applies for the stated $d$: $\alpha^2-1/4\le21/16<2$, so the comparison with the positive $\operatorname{sech}x$ solution keeps the even geometric mode positive; the unchanged $h$ gives the same $C^2$ polar asymptotics. The nonzero auxiliary spectral gap is at least $(\ell+1/2)/(2d)$, since its two linear factors differ by a nonzero multiple of $1/(2d)$.

## A parametrization of candidate controls

Use $D(x)=\alpha^2\operatorname{sech}^2x-1$ and $s=4d\int_0^x\sqrt D\,dx$ on the oscillatory belt. Its turning values are $\pm\pi$, by the elementary integral in the unweighted proof. Choose $\pi/2<L<\pi$ and $A=\{|s|\le L\}$. Set $a=(D(0)/D)^{1/4}$ on $A$, $J=dt/ds>0$, $k_j=j+1/4$ and $\lambda_j=2k_j$. All changes of variable below are smooth with bounded inverses on the compact support.

Choose a real nonnegative even $\chi\in C_c^\infty((-L,L))$ whose $\pi$-periodic sum equals one: divide an even bump positive on $[-\pi/2,\pi/2]$ by its positive periodic sum. Thus $\int\chi(s)\cos(2ns)\,ds=\pi\mathbf1_{n=0}$. For $c\in\ell^2$ define on $A$
$$
 S_0c={4\over\pi}\,{\chi\over a^2J}\sum_{j\ge0}c_j\cos(\lambda_js).
$$
This maps $\ell^2$ boundedly to $L^2$, and $\ell^2_1$ to compactly supported $H^1$. Indeed on every fixed interval the series is the sum of ordinary Fourier series times $e^{\pm is/2}$; differentiation brings at most $O(1+j)$. Subtract $\mu(S_0c)v_*$ to define $Sc$, where $\mu(v)=\int_A v a^2dt/2$ and $v_*$ is smooth, even, compactly supported in the interior of $A$, with $\mu(v_*)=1$. The resulting controls satisfy $\mu(Sc)=0$.

## Gain of one on the moment error

The Liouville transform $u_j=y_j/a$ solves $u_{ss}+k_j^2u=E(s)u$ on $A$, with $E$ smooth and independent of $j$, $u(0)=1,\ u_s(0)=0$. In its Volterra sine-kernel equation, replacing $u$ by $\cos k_js$ in the first iterate costs $O(k_j^{-2})$ uniformly as $j\to\infty$. The product-to-sum identity and one integration by parts of the phase $k_j(s-2r)$ give
$$
 u_j(s)=\cos(k_js)+{\sin(k_js)\over2k_j}\int_0^s E(r)\,dr+O(k_j^{-2}).
$$
After squaring, the only order $k_j^{-1}$ term is $C(s)\sin(\lambda_js)/k_j$ for one fixed smooth $C$. For any $v\in L^2(A)$ with $\mu(v)=0$, it follows that its true moment sequence differs from $(\int_A v a^2\cos(\lambda_js)\,dt/2)_j$ by at most $C'\|v\|_2$ in $\ell^2_1$. The sine samples are Bessel by the same shifted ordinary Fourier-series estimate; the uniform $O(k_j^{-2})$ remainder multiplied by $1+j$ is square summable. The finitely many first rows cause no issue.

On $S_0c$ the leading cosine sampling has diagonal coefficient one by the periodic partition, plus a Hankel matrix with entries constant times $\widehat\chi(2(j+k)+1)$; this matrix maps $\ell^2$ to every fixed polynomially weighted sequence space. The subtracted smooth multiple of $v_*$ also has rapidly decreasing cosine samples. Consequently $T={\cal M}S=I+K$ has $K:\ell^2\to\ell^2_1$ bounded, hence compact on $\ell^2$.

## Repair of the finite cokernel

Write $u=1-t^2$. Exactly as in the unweighted proof, $y_j^2=u^{m_j}D_j(u)$, $D_j(0)\ne0$, $\sup_{|u|\le1/2}|D_j|\le C^{m_j}$. Here $\ell_j=\alpha m_j-1/2=m_j+2j$; the same Rodrigues coefficient estimate applies. Take $u_0>0$ sufficiently small, and a second symmetric block $D_0=\{u_0/3\le1-t^2\le2u_0/3\}$ disjoint from $A$. On this block the columns decay exponentially in $j$. If $b\in\ell^2$ annihilates the moments of all smooth even compactly supported controls in its interior, then $\sum b_j u^{m_j}D_j(u)$ vanishes on an interval. The series is holomorphic for $|u|<u_0$; its least nonzero Taylor coefficient would equal $b_j D_j(0)$. Thus $b=0$.

The range of $T$ is closed of finite codimension. By the just proved separation, finitely many smooth even $\varphi_i$ in the second block suffice to span that cokernel by their moment images $w_i={\cal M}\varphi_i$. Each $w_i$ belongs to every $\ell_s^2$. The surjection $(c,\beta)\mapsto Tc+\sum\beta_iw_i$ now has a bounded linear right inverse at $\ell^2$, by restriction to the orthogonal complement of its kernel. For $r\in\ell^2_1$ its selected solution satisfies $c=r-Kc-\sum\beta_iw_i\in\ell^2_1$, with a bound by $\|r\|_{\ell^2_1}$. The required $H^1$ control is $Sc+\sum\beta_i\varphi_i$.

Finally a principal change $q(x)\mapsto q(x)+v(\tanh x)\operatorname{sech}^2x$ in $P=h^4q$ adds $m_j^2v(t)$ to the auxiliary scalar operator in mode $m_j$. Therefore any sequence $R_j$ with $(R_j/m_j^2)\in\ell^2_1$ is paid exactly by a continuous coefficient, without an angular cutoff. In particular any uniformly bounded divided residual $R_j$ qualifies. This is a linear parameter inverse. It does not show that the nonlinear cubic residual, after division by its seed amplitudes, has this size or that higher-order corrections converge.