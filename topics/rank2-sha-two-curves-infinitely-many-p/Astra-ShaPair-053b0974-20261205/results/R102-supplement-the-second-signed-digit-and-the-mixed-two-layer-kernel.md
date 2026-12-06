# Both original supersingular digits from weight $p+1$. The mixed second-layer coefficient

**Proved intermediate result.** The infinitude target remains open.

Set $E_d:y^2=x^3-d^2x$, $d=137,219$, $N_d=32d^2=2F_d^2$, $F_d=4d$. Use the real period $\Omega_d^+$, the original positive real symbol $s_d$, and the period $\Omega$ of $E_1$ from the four-digit weight-$p+1$ calculation. At all sufficiently large primes $p\equiv3\bmod4$, write $a_d^\pm=[T^2]L_d^\pm(T)$ with the R102 sign and $\kappa=1+p$. Put $K_d=(4F_d\Omega_d^+/\Omega)^p$, a unit at $p$.

For $a\in(\mathbf Z/p^3)^\times$ define $u(a),v(a)\in\{0,\ldots,p-1\}$ by
$$
       a=\omega(a)\kappa^{\,u(a)+pv(a)}\pmod {p^3}.
$$
The negative signed digit has the following three equivalent readings:
$$
\begin{split}
 a_d^-&\equiv \sum_{a\bmod p^3}^{*}u(a)v(a)s_d(a/p^3),\\
 -K_d a_d^-&\equiv\sum_{a\bmod p^3}^{*}u(a)v(a)\,p^{-4}
                 C_{p^4}(-(N_da)^{-1}),\\
 -K_d a_d^-&\equiv [t^{p^6-1}]\,{\cal S}_-(t)\,\Xi_d/dt .
                                                        \tag{1}
\end{split}
$$
All three are congruences modulo $p$ in the fixed old unramified setting. In the middle line choose any lift of each $a$ modulo $p^4$. The last line uses the relative Frobenius twist, the pairing $q_3^{(p)}=e_{p^3}(T,[i]^{(p)}T)$ on that twist, and exactly the differential $\Xi_d=C_{\rm rel}(R_d\omega)$ used for the positive digit. In particular it is a known fourth root of unity times the reduction of the fixed old differential $J_d=-\sum_b\bar\varepsilon_d(b)L_{Q_b}$, where $Q_b=\Omega b/F_d$, $L_Q=F_d^{-1}\,d\log f_Q$ and $\operatorname{div}(f_Q)=F_d([-Q]-[0])$. Both curves use the identical kernel ${\cal S}_-$.

**Eliminating the factor $p$ before passage to modular symbols modulo $p$.** The full-depth second moment congruence for the actual unaveraged tame trace at layer $n=2$ reads
$$
        2p\,a_d^-\equiv\sum_{a\bmod p^3}^{*}
                        (u(a)+pv(a))^2s_d(a/p^3)\pmod {p^2}.
$$
For each fixed $u$, the sum of its symbol coefficients over all $v$ and all tame labels is exactly zero. Indeed the original $a_p=0$ Hecke relation gives $\operatorname{pr}_{2,1}\Theta_{d,2}=-\operatorname{Inf}_{0,1}\Theta_{d,0}$, and $\Theta_{d,0}=0$ by the central value of the rank-two curve together with the original $T_p$ relation. Hence the $u^2$ term vanishes in characteristic zero and the $p^2v^2$ term vanishes modulo $p^2$. Dividing the remaining term by $2p$ proves the first line. This step allows the original Pollack–Weston comparison to be used at its established precision.

**The same absolute normalization.** The actual weight-$p+1$ form $\operatorname{AI}(\psi_d^p)$ and the same fixed tame normalizing cusp as in the four-digit formula give, from its equations (4) and (5), for every $k\ge2$
$$
       p^{-k}C_{p^k}(-(N_da)^{-1})
                \equiv -K_d\,s_d(a/p^{k-1})\pmod p .
$$
The weight, normalizing cusp and proportionality factor do not vary with $k$. The two modular-symbol ratios are rational and their denominator at the normalizing cusp is a $p$-unit, giving the stated precision even when the field of division points is ramified. Taking $k=4$ gives the second line of (1). This reads the normalized original torsion sum through its fifth digit.

**Full finite-flat reduction at $p^4$.** In the relative dualizing trace for $[p^4]$, its parameter is $t^{p^8}$ on the special fiber. Its coefficient-extracting trace has positive sign. The old CRT factor $\bar\varepsilon_d(p^4)^p$ is also positive. Write the weighted sum of the old kernels as $-D^{p-1}R_d$ and integrate by parts $p-1$ times as in the height-two Cartier computation. Its equation (3) at $j=4$ gives $D^{p-1}(q_4^b)=-q_4^b t^{(p-1)p^7}$ for $p\nmid b$. The minus sign cancels that of the old kernel, leaving degree $p^7-1$. On $\ker\mathrm{Fr}^7$, the polarization $\mathcal O(p^4[0])$ is the relative Frobenius pullback of $\mathcal O(p^3[0])$. Thus $q_4=q_3^{(p)}\circ\mathrm{Fr}$ there. One relative Cartier on the differential gives degree $p^6-1$ and $\Xi_d$ in (1). The argument works over the integral finite-flat kernel before reduction. In particular fractional valuations of individual characteristic-zero deep torsion points do not enter this extraction.

**The exact kernel and its lowest degree.** For $B'$ running over the units modulo $p^3$, set $A(B')=-(2B')^{-1}\bmod p^3$. Define
$$
       S_-(W)=\sum_{B'\bmod p^3}^{*}
                  u(A(B'))\,v(A(B'))(1+W)^{B'}
                     \quad\text{in }\mathbf F_p[W]/W^{p^3}.
$$
Use ${\cal S}_-=S_-(q_3^{(p)}-1)$. Reciprocal Weil pairing conventions give the same function, since $A(-B')=-A(B')$ has the same two digits. Moreover $F_d^2 B=-(2a)^{-1}$, exactly the same for both curves. This proves the last line of (1).

Write $B'=b+pt+p^2s$, $1\le b\le p-1$, $0\le t,s<p$. Modulo $p$, $u(A(B'))=u_0(b)-t/b$ and $v(A(B'))=v_0(b,t)-s/b$. The second assertion follows because adding $p^2s$ changes the unit by $1+p^2s/b$, whose $\kappa$-exponent is $ps/b\bmod p^2$. Write an exponent as $n=n_0+pn_1+p^2n_2$. By Lucas's theorem the coefficient from each label is the product $\binom b{n_0}\binom t{n_1}\binom s{n_2}$. The sum over $s$ vanishes for $n_2<p-2$. For $n_2=p-2$, only the linear term in $s$ survives. The sum over $t$ then vanishes if $n_1<p-2$. When $n_1=n_2=p-2$ the coefficient is
$$
       \sum_{b\in\mathbf F_p^\times} b^{-2}\binom b{n_0},
$$
because $\sum_{s\in\mathbf F_p}s\binom{s}{p-2}=-1$ and the corresponding $t$-sum is identical. This last sum is zero for $n_0=0,1$ and $-1/2$ for $n_0=2$. Consequently
$$
       \operatorname{ord}_{W}S_-=(p-1)(p^2-2),\qquad
       [W^{(p-1)(p^2-2)}]S_-=-1/2.                         \tag{2}
$$

Finally $q_3-1$ has order $p^2(p+1)$ by the true height-two pairing compatibility $q_{j+1}(T)^p=q_j([p]T)$ and the nonzero first coefficient of $q_1-1$ in degree $p+1$. The unitary Teichmüller action of $\mu_{p^2-1}$ preserves this whole kernel: the norm acts by a tame multiplication on $B'$ and leaves both digits unchanged. In a strict coordinate $y$ which linearizes that action it follows that the first degree is exactly $(p^2-1)p^2(p^2-2)$. Since $p^6-1=(p^2-1)(p^4+p^2+1)$, the extraction in (1) uses only the coefficients
$$
      [y^{j(p^2-1)}]\Xi_d/dy,\qquad 0\le j\le3p^2+1.      \tag{3}
$$
The top listed coefficient has a nonzero multiplier by (2). This produces a second common kernel on the same two original old differentials. The remaining arithmetic question is nonvanishing of either signed digit for at least one of the two curves on infinitely many inert primes.

Proved inputs: [the all-depth signed identity](R102-supplement-both-supersingular-leading-coefficients-at-every-precision.md), [the integral CM calibration](R102-supplement-the-original-supersingular-coefficient-as-a-four-digit-cm-torsion-sum.md), and [the original finite-flat Cartier argument](R102-supplement-the-height-two-cartier-trace-of-the-complete-norm-chirp.md).
