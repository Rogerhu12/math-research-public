# The first surviving ramification coefficient of the two old orbit traces

**Proved intermediate result.** The infinitude target remains open.

Use [the common cyclotomic divisor and integral lattice](R102-a-common-cyclotomic-divisor-for-the-two-signed-principal-tests.md), its two actual old evaluations $E_d$, and its orientation. The complete finite-layer identity below is the one proved in [the all-precision signed formula](R102-supplement-both-supersingular-leading-coefficients-at-every-precision.md). For $h=n+1\ge2$ write
$$
 K_h=\mathbf Q(\zeta_{p^h})^{\Delta_h},\quad
 u_h=v_h-(p-1),\qquad v_h=\sum_{\delta\in\Delta_h}\zeta_{p^h}^{\,\delta},
 \qquad D_{d,h}=(-1)^hE_d(P_hP_{h-1}).
$$
Thus $D_{d,h}=\Theta_{d,n}(\sigma^{-1})v_h$, where $\sigma(\zeta)=\zeta^{1+p}$. Normalize $\operatorname{ord}_h$ at the unique prime of $K_h$ over $p$ by $\operatorname{ord}_h(p)=p^n$. Put $e=\lfloor n/2\rfloor$, let $\epsilon(n)$ be $+$ for odd $n$ and $-$ for even $n$, and set
$$
 S_n=\sum_{\substack{1\le j<n\\j\not\equiv n\pmod 2}}p^j .
$$
Then the first permitted coefficient of this actual field element is
$$
 \operatorname{ord}_h(D_{d,h})\ge S_n+3,\qquad
 \boxed{\quad\overline{\displaystyle D_{d,h}/u_h^{S_n+3}}
       =(-1)^{e+1}\,2\,\overline{a_d^{\epsilon(n)}}\quad\text{in }\mathbf F_p.} \tag{1}
$$
The bar on the left denotes reduction modulo the maximal ideal $(u_h)$, and the right bar reduction of the signed coefficient in $\mathbf Z_p$. Equality in the valuation bound at any level of one parity is equivalent to that original signed coefficient being a unit. The first exponents are $3$ at $h=2$ and $p+3$ at $h=3$.

**The cyclotomic uniformizer.** Write $\pi=\zeta_{p^h}-1$ in the full cyclotomic field. The coefficient of $\pi^a$ in $v_h$ for $0<a<p-1$ vanishes modulo $p$ by summing the nonconstant polynomial $\binom xa$ of degree $a$ and constant term zero over $\mathbf F_p^\times$. The coefficient for $a=p-1$ is one modulo $p$. Thus $u_h\sim\pi^{p-1}$ with residual coefficient one, so $\operatorname{ord}_h(u_h)=1$. For $0\le j<n$ put $\delta_j=\sigma^{p^j}-1$ and $b_j=(p^{j+1}-1)/(p-1)$. The congruence $( (1+p)^{p^j}-1)/p^{j+1}\equiv1\bmod p$ gives $\delta_j\pi\sim\pi^{p^{j+1}}$ with coefficient one. The exponents are below the absolute ramification degree of the full cyclotomic field, and reduction of the binomial polynomial gives this leading term directly. Applying $\delta_j$ to the expansion of $u_h$ yields
$$
 \delta_j u_h=-u_h^{b_j+1}+\text{terms of strictly greater order}.          \tag{2}
$$
In particular, if $x$ has order $r$ and leading coefficient $c$ in $u_h$, its difference has order at least $r+b_j$. Its coefficient at that order is $-r c$ in $\mathbf F_p$. This follows by expanding in $u_h$ with coefficients from the base Teichmüller representatives, fixed by $\sigma$.

**Each opposite-parity factor.** For $r\equiv3\bmod p$, $x$ of order $r$, and $1\le j<n$,
$$
 \operatorname{ord}_h(\Phi_{p^j}(\sigma)x)=r+p^j,\qquad
 \overline{u_h^{-r-p^j}\Phi_{p^j}(\sigma)x}
                 =\overline{u_h^{-r}x}.                                  \tag{3}
$$
Indeed $\Phi_{p^j}(\sigma)=\sum_{a=0}^{p-1}\binom p{a+1}\delta_{j-1}^a$. All terms except the last have order at least $r+p^n$. In $\delta_{j-1}^{p-1}x$ the naive increase $(p-1)b_{j-1}=p^j-1$ gains at least one more: unless a prior increase was already strict, the intermediate order at the $(p-3)$rd step equals $r+(p-3)b_{j-1}\equiv0\bmod p$, so (2) forces the next step to be strict. There is such a next step for $p\ge5$. The resulting lower bound is $r+p^j$. On the other hand $\delta_{j-1}\Phi_{p^j}(\sigma)x=\delta_jx$ has order exactly $r+b_j$ and (2) gives the matching upper bound since $b_j-b_{j-1}=p^j$. Comparing coefficients by (2), the factor is $r/(r+p^j)=1$ in the residue field. This proves (3).

By (2), $\delta_0^2 v_h$ starts with $2u_h^3$. Each factor of the original $W_n(\sigma)=\prod_{1\le j<n,\ j\not\equiv n(2)}\Phi_{p^j}(\sigma)$ can now be applied using (3): the order remains $3$ modulo $p$ after each step. Thus $W_n(\sigma)\delta_0^2 v_h$ starts with $2u_h^{S_n+3}$. With $\sigma^{-1}$ in place of $\sigma$ the expression differs only by a power of $\sigma$, which fixes its leading coefficient. By the complete finite-layer identity,
$$
 \Theta_{d,n}(\sigma^{-1})v_h=(-1)^{e+1}
 (a_d^{\epsilon(n)}+(\sigma^{-1}-1)R(\sigma^{-1}-1))
 W_n(\sigma^{-1})(\sigma^{-1}-1)^2 v_h ,
$$
where $R\in\mathbf Z_p[[T]]$. The finite-group action of an integral power series is integral and nondecreasing for the field valuation, and $\sigma^{-1}-1$ raises it strictly on the maximal ideal. This proves (1). At every level it reads the unit digit of the original principal second derivative. The full cofinal cubic group-ring lattice of the common-divisor theorem separately characterizes its exact vanishing.
