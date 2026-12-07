# The exact Mellin adjoint of the returning five-dimensional differential

Date: 2026-12-07 (Asia/Taipei). The negative seventeen-torsion projection of the [deep cancellation shell](2026-12-07-the-deep-cancellation-shell-at-one-fixed-two-torsion-mark.md) supplies the five-dimensional space of derivatives represented by $zH$. A fixed meromorphic differential operator sends these germs to the original holomorphic zero-at-origin plane after positive projection. Its adjoint on the actual Mellin test retains a two-unit integral. The other valuation regions have explicit convergent expansions.

## The finite geometric operator

Continue with $E:y^2=x^3+B$, $B=17$, $t=-x/y$, $D=d/dz$, $X=x^3$ and the actual $S$ of R295. The five reflected holomorphic sections are $H=\sigma^{34}xy A(X)$, $\deg A\le4$. Put
$$
 F_*=\sigma^{34}x^{13}y,\qquad
 L(G)=tF_*D(G/F_*).
$$
The quotient of two degree-34 sections is rational, so this is a meromorphic algebraic differential operator on that line bundle. Its restriction to the reflected plane is
$$
 L(H)=-6\sigma^{34}xy(XA'-4A).
$$
Indeed $H/F_*=A/X^4$, $DX=6yx^2$ and $t=-x/y$. The endomorphism is diagonal on the monomial basis, with eigenvalues $24,18,12,6,0$. On the formal first derivatives it gives
$$
 L(zH)=tH+zL(H),\qquad \Pi_+L(zH)=tH,\qquad \Pi_-L(zH)=zL(H).
$$
The finite magnetic projections have these signs because $tH$ and $L(H)$ are holomorphic degree-34 sections and tame translation fixes the formal elliptic logarithm as described in the deep-shell proof. In particular $H=S/t$ returns $S$ exactly.

On the disk at $O$ write $w=tD\log F_*$. Both $t$ and $w$ give bounded Amice measures. In fact $F_*=t^5$ times an integral formal unit (up to its nonzero leading sign), by R295's integral sigma and the integral Weierstrass coordinates. Thus $tD\log F_*=5Dt+tD\log(F_*/t^5)$ is bounded on this disk. At nonzero seventeen-torsion points the same relative operator is regular on the formal disk: $t$ is regular and the translated $F_*$ is a unit up to a constant, since the zeros of its rational factors are supported at two- and three-torsion. In a translated frame one uses the ratio defining $L$, which is independent of the frame. The operations on the returning sequences can consequently be taken on the actual formal disks.

## The adjoint and the two boundaries

Write $U=\mathbf Z_p^\times$, $\ell(x)=\log_p(x)/\log_p(1+p)$ on $U$ and $\Omega=\Omega_p$. For a bounded source $q$ define
$$
 A_q(x)=\int_{x+y\in U}\ell(x+y)\,d\nu_q(y),\qquad
 B_q(x)=\int_{x+y\in U}(x+y)^{-1}\,d\nu_q(y).
$$
On every residue disk in $x$, the exclusion on $y$ is fixed and $\log_p$ has a uniformly convergent Taylor expansion there. Thus $A_q'=B_q/\log_p(1+p)$. For every bounded section or germ $P$ in this calculation the adjoint is
$$
 J(LP)=\int\{x A_t(x)/\Omega-A_w(x)\}\,d\nu_P(x).
$$
This is the actual convolution formula: $D$ corresponds to multiplication by $x/\Omega$ and multiplication of germs is additive convolution of their measures.

For the parameter derivative $zH$, applying a locally analytic test $\varphi$ means $\Omega\int\varphi'(x)d\nu_H(x)$, by differentiating $e^{c z/\Omega}H(z)$ at $c=0$. This prescription only uses the locally analytic indicated tests; it does not assume $zH$ is a bounded measure. Its adjoint test after $L$ becomes
$$
 A_t(x)+\frac{xB_t(x)-\Omega B_w(x)}{\log_p(1+p)} .
$$
The integral of the second term against $H$ is exactly $\Omega N_{-1}(L(H))/\log_p(1+p)$, where $N_{-k}(P)=\int_U x^{-k}\,d\nu_P(x)$. That is the negative projection. The remaining positive projection is precisely $\int A_t d\nu_H=J(tH)$.

Here is its full valuation partition. Write $\pi b=p$, $\kappa=\pi/b$, $c=b^{-1}u^{-2}$ with $u\equiv\pi\bmod2$ as in the deep-shell formula. Let $H_p$ be the normalized degree-34 transfer and $h_k(P)=P^{(k)}(0)$. Write
$$
 I_{\rm uu}(H)=\int_{x,y\in U,\ x+y\in U}\ell(x+y)d\nu_H(x)d\nu_t(y).
$$
Then
$$
\begin{aligned}
 J(tH)=I_{\rm uu}(H)+\frac1{\log_p(1+p)}
 \bigg(& b^{-1}\sum_{\substack{k\ge1\\ k\equiv5\ (6)}}
 \frac{\kappa^k\Omega^k h_k(H_pH)}{k}\,N_{-k}(t)\\
 &+c\sum_{\substack{k\ge1\\ k\equiv1\ (6)}}
 \frac{\pi^k\Omega^k h_k(t)}{k}\,N_{-k}(H)\bigg).
\end{aligned}
$$
For $x\in p\mathbf Z_p$, $y\in U$, write $x=\kappa v$ using the true core $b^{-1}[\kappa]_*\nu_{H_pH}$. Expand $\ell(y+\kappa v)=\ell(y)+\log_p(1+\kappa v/y)/\log_p(1+p)$. The constant vanishes since $J(t)=0$ by oddness. For $x\in U$, $y\in p\mathbf Z_p$ use $y=\pi v$ and the $t$-core $c[\pi]_*\nu_t$; its constant vanishes since $t(0)=0$. The rotation characters allow just the indicated orders, all odd, giving the positive signs. If both entries are nonunits their sum is outside the test. The two series converge uniformly by the positive valuations of $\kappa,\pi$ and boundedness of the measures. For the actual integral $H=S/t$ and $p>35$ all these measures are integral, also the transferred measure because the zero cylinder is integral and the normalized pullback by $\kappa^{-1}$ on that cylinder has unit scalar $b$. The first boundary term in increasing valuation is $c\pi\Omega N_{-1}(H)/\log_p(1+p)$ since $h_1(t)=1$; every remaining term has valuation at least $4$. This order bound permits the indicated first term itself to have higher valuation.

## The remaining two-unit test

There is one more exact simplification on the two-unit region. For $r=y/x$ set
$$
 A(r)=\tfrac16\sum_{\xi\in\mu_6:\ 1+\xi r\in U}\xi^{-1}\ell(1+\xi r),
 \qquad B(r)=\tfrac16\sum_{\xi\in\mu_6:\ 1+\xi r\in U}\xi^{-1}.
$$
Since $[\xi]_*\nu_t=\xi\nu_t$, averaging the actual test in $y$ shows
$$
 I_{\rm uu}(H)=\int_{U\times U}\{A(y/x)+B(y/x)\ell(x)\}\,d\nu_H(x)d\nu_t(y).
$$
When $\bar r\notin\mu_6(\mathbf F_p)$, $B(r)=0$ and $\log_p(1+p)A'(r)=1/(1-r^6)$ by partial fractions in the six roots. On the disk $\bar r=\bar\rho$ with $\rho\in\mu_6$, exactly $\xi=-\rho^{-1}$ is excluded, $B(r)=\rho/6$, and the derivative is
$$
 \log_p(1+p)A'(r)=\frac1{1-r^6}-\frac1{6(1-r/\rho)}
$$
with a removable singularity at $r=\rho$. The finite logarithm sums specify the constants of integration on all disks. In particular the known inverse unit moment of $H=S/t$ supplies an actual boundary term. The two-unit contribution still appears in the positive projection, so the source-level return $L(zH)\mapsto S$ has not transferred nonvanishing of that inverse moment to $J(S)$.

## The real $t$-cylinder is its own finite Fourier kernel

There is an explicit algebraic input for every unit weight in $I_{\rm uu}$. Keep the connected Fourier label $i$, $\lambda\bmod b^n\Lambda$, $Q_i=\kappa^n\lambda$ and $R_i=-34\lambda/b^n=2v_i$ from the deep-shell formula, with the lift $v_i=-17\lambda/b^n$. No returning condition is needed for the following statement about $t$ itself. For each nonzero $i\bmod p^n$,
$$
 \boxed{\quad \nu_t(-i+p^n\mathbf Z_p)=c^n t(v_i),\qquad
  \frac{\int_{-i+p^n\mathbf Z_p} y\,d\nu_t(y)}
       {\nu_t(-i+p^n\mathbf Z_p)}
       =\Omega\pi^n\!\left(2Z^*(v_i)+\frac{y(v_i)}{x(v_i)}\right).\quad}
$$
Here $v_i=-17\pi^{-n}Q_i$ on $E[b^n]$ and $Z^*(v)=\zeta(v)-\eta(v)$. In particular the mass is a unit at the study place: the nonzero étale $p$-power point $v_i$ reduces away from $O$, the two nonzero points of $E[\sqrt{-3}]$, and the nonzero points of $E[2]$, which contain all the zeros and poles of $t$.

For the proof let $T=(a,0)$, $a^3=-B$, with a half-period representative, and keep the Kronecker function $K$ in the deep-shell proof. At the origin the phase for interchanging its two arguments in $K(-\pi^nT,R_i)$ is exactly one:
$$
 B(-\pi^nT,R_i)=34 B(T,\lambda)\in2\pi i\mathbf Z
$$
by the alternating lattice pairing and $2T\in\Lambda$ (in this formula $B(\ ,\ )$ denotes that pairing). Thus $K(-\pi^nT,R_i)=K(2v_i,-\pi^nT)$. In the second argument only the point matters and $-\pi^nT=u^nT$. On the fixed elliptic curve one has
$$
 k_a(v):=K(2v,T)=-\frac{x(v)^2-2a x(v)-2a^2}{2y(v)} .
$$
Indeed $K(2v,T)$ is elliptic in $v$, is odd since $T=-T$, has a simple pole of leading coefficient $1/2$ at the origin, and has square $x(2v)-a$. For the square identity one can compare divisor and leading coefficient: the zeros are the preimages of $T$ under $[2]$ and the poles the preimages of $O$, all simple before squaring. Duplication gives $x(2v)-a=(x^2-2ax-2a^2)^2/(4y^2)$; the sign is fixed by $y\sim-z^{-3}$. Since $r_T=-1/(3a)$, summing the three rational functions gives $\sum_{a^3=-B}r_T k_a(v)=t(v)$. Reindexing $T$ by $u^nT$ contributes $u^{-2n}$, and the cylinder formula (2) of the deep-shell note now gives its stated mass.

In fact the entire germ is one universal Kronecker function times an explicit rational expression. Put $w=\pi^n z$, $v=v_i$, and use $x_w=x(w),\,y_w=y(w)$. Then
$$
 t_{-i,n}(z)=c^n K(w,2v)
  \sum_{a^3=-B}\frac{r_{T_a}}{k_a(v)}
  \left\{\frac{y_w}{x_w-a}-\frac{y_w-y(2v)}{x_w-x(2v)}\right\}.                \tag{1}
$$
To verify it, divide $K(w-P,R)$ by $K(w,R)K(-P,R)$ with $P=\pi^n T$, $R=2v$. This is elliptic in $w$, has at most simple poles at $P,-R$, and its value and first derivative at $O$ are $0,1$. The same properties hold for
$$
 \frac{\zeta(w-P)-\zeta(w+R)-\zeta(-P)+\zeta(R)}{x(R)-x(P)}
 =\frac1{x(R)-x(P)}
  \left\{\frac{y_w}{x_w-x(P)}
             -\frac{y_w-y(R)}{x_w-x(R)}\right\}.
$$
The two-dimensional space of functions with those pole bounds is determined by these two Taylor data, since the displayed function has derivative one. $R$ is a nonzero odd $p$-power torsion point, so $x(R)\ne x(P)$. Use $x(R)-a=k_a(v)^2$ and the mass computation to obtain (1), with all apparent singularities interpreted as germs.

For the first derivative, the logarithmic derivative of $K(w-P,R)$ at $w=0$ is $Z^*(R)+y(R)/(x(R)-x(P))$ by the zeta addition formula. With $X=x(v)^3$, elementary summation over $a^3=-B$ and the elliptic doubling law give
$$
 \sum_{a^3=-B}\frac{r_{T_a}}{k_a(v)}
  =\frac{4y(v)(X-2B)}{X^2+20BX-8B^2},\qquad
 y(2v)=\frac{X^2+20BX-8B^2}{8y(v)^3}.
$$
For example the first sum is $(2y/3)\sum_a 1/[a(x^2-2ax-2a^2)]$. Inverting the quadratic modulo $a^3+B$ gives coefficient of $a$ equal to $2(X-2B)/(X^2+20BX-8B^2)$, and the sum is three times this coefficient before the factor $2y/3$. Their product is $Dt(v)/2$. Dividing the derivative by the mass therefore gives $Z^*(2v)+\tfrac12 D\log t(v)$. The duplication formula $Z^*(2v)=2Z^*(v)+3x(v)^2/(2y(v))$ and $D\log t=2y/x-3x^2/y$ give the claimed simplification. Multiplication by $\Omega\pi^n$ converts the $w$ derivative to the true cylinder mean. Since the mass is a unit, this mean is congruent to $-i$ modulo $p^n$ in the chosen unramified completion.

As one application, at the returning levels of the deep-shell formula the additive Fourier product gives a finite convolution on the same étale kernel:
$$
 M_S(Q)=c^n\sum_{R\in E[b^n]}M_F(R)\,
            t\!\left(17\pi^{-n}(Q-R)\right),\qquad F=S/t .
$$
Indeed the two cylinder masses for $i$ and $j$ are $b^{-n}M_F(Q_i)$ and $c^n t(17\pi^{-n}Q_j)$, while their convolution at $i+j$ is $b^{-n}M_S(Q_{i+j})$. At zero use $M_F(O)=M_S(O)=t(O)=0$. Thus the two-unit part may be computed with these same products by keeping $R,Q-R,Q$ of exact order $p^n$. If $Q=Q_k$ is primitive, a canonical logarithmic test for the sum label, accurate modulo $p^{n-1}$, is the normalized logarithm of the displayed cylinder mean for $v_k$. Its sign has no effect on the logarithm. For this actual $F$, the constant logarithm of $\Omega$ can also be removed: the full unit mass of $S$ is zero, and each of the two off-diagonal valuation regions has mass zero since both the unit and nonunit masses of $t$ vanish. These formulas supply the rational $t$ weights and a single specified Kronecker germ at all depths. Nonvanishing of the remaining weighted two-unit sum for infinitely many $p$ is still needed.
