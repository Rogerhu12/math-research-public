# One CM division logarithmic derivative of quarter-power degree computes the native quadratic moment without any Fermat quotients

Use $E:y^2=x^3+225$, the original $G_0=G,G_1,G_2$ and the exact local markings of the [three-function formula for the native quadratic moment](2026-12-13-the-native-quadratic-moment-uses-one-etale-point-three-fixed-old-functions-and-cm-division-polynomials-of-linear-degree.md). For every $\epsilon>0$ and every sufficiently large ordinary $p=\pi\lambda$ there is a **single** $a\in\mathcal O_K$ of norm
$$
                        Na\ll_\epsilon p^{1/4+\epsilon}
$$
whose CM division logarithmic derivative computes the original second logarithmic moment modulo $\pi$. The same $a$ suffices for its first surviving moment through order five. One may require $a\equiv1$ modulo any prescribed fixed old rational modulus. The formula needs no Fermat quotient of an integer or CM generator.

Write $T_1,T_2$ for the genuine opposite generators with $[\lambda]T_2=T_1$, $T=[p]T_2$, $c_T$ for the nonzero additive translation constant, $\kappa=-\lambda/c_T$ and $c=t(\lambda)/\lambda$ at the marked place. Use the full first-layer finite étale residue algebra $\mathcal A$ over the old residue field. Concretely adjoin $E[\lambda]$ to the fixed old field in characteristic zero and take the product of residue fields at all primes over the chosen old place above $\pi$. The full diamond group $D=\mathbf F_p^\times$ acts by $\sigma_v(T_1)=[v]T_1$. It is essential to include the product if the chosen prime has more than one extension. Indeed the marked line is étale at $\pi$, and at $\lambda$ the primitive connected first-division polynomial is Eisenstein of degree $p-1$, giving the full group over any fixed old field unramified there for large $p$. Use $e=p-1$, the unnormalized trace $\operatorname{Tr}=\sum_v\sigma_v$, and $P=e^{-1}\operatorname{Tr}$ on this algebra. We have $\sigma_v\kappa=\kappa/v$. The coefficients of $G_j$ are fixed by $D$.

Choose $a$ as below with $g=\bar a\bmod\pi$ generating $D$. Set
$$
 \begin{split}
 R_g&=\frac1e\sum_{i=0}^{e-1} i\,\sigma_g^i,\\
 H_a&=\frac{\kappa}{Na}\,(\partial\log\Psi_a)(T_1),\qquad
 \eta=R_g(1-P)H_a.
 \end{split}                                                         \tag{1}
$$
Then the exact original residual moment is
$$
  \boxed{\displaystyle\
   \overline L_2
      =c\operatorname{Tr}
         \bigl(\eta^2G(T_1)-2\eta\kappa G_1(T_1)+\kappa^2G_2(T_1)\bigr).} \tag{2}
$$
All divisions in (1) are by units in the residue algebra. The rational function $\partial\log\Psi_a$ has at most $Na$ poles counted with their orders, all at $a$-division points. Its geometric degree is therefore also $O_\epsilon(p^{1/4+\epsilon})$. The trace and the inverse of one ordinary cyclic difference in (1) act on a table of length $p-1$.

## Removing the carry in the whole residue algebra

Put $A=(\partial\log\overline B_\pi)/c_T$ as in the linked formula. For the Teichmüller integer lift $\widehat u\bmod p^2$, its carry is
$$
             \delta_u=A([\widehat u]T_2)/u-A(T_2).
$$
Every $\delta_u$ belongs to $\mathcal A$. For example its first-layer expression there is
$$
             \delta_u=Q_p(\bar a_u)+
                        \frac{\kappa}{Na_u}(\partial\log\Psi_{a_u})(T_1)
$$
for any lift with $\bar a_u\bmod\pi=u$ prime to both marks. The first term belongs to the base residue field. There is also the exact cocycle identity
$$
                     \sigma_v\delta_u=\delta_{vu}-\delta_v.           \tag{3}
$$
To verify it, lift $\sigma_v$ to the genuine Teichmüller action on the full second-layer étale algebra. Then $T_2$ goes to $[\widehat v]T_2$ and $A$ goes to $A/v$. The Teichmüller section is multiplicative, giving (3) by subtraction. Using another lift adds a multiple of $T$ to the transformed argument and its linear translation constants cancel. The use of the full residue algebra justifies (3) even for a $v$ outside one local decomposition group.

The trace-zero element $\eta_0=-e^{-1}\sum_u\delta_u$ satisfies $\delta_v=(\sigma_v-1)\eta_0$. In fact (3) gives this difference and averaging it gives $P\eta_0=0$. In particular $\operatorname{Tr}\delta_g=0$. Since the Fermat quotient in $\delta_g$ is a base scalar, $\delta_g=(1-P)H_a$. The elementary identity $(\sigma_g-1)R_g=1-P$ and trace zero of $(1-P)H_a$ show that (1) equals $\eta_0$: it is the unique trace-zero solution of the difference equation because $g$ generates. This proves that the unknown carry has disappeared from the input.

For the native moments put $\mathcal L(t)=\sum_{r=0}^5\overline L_rt^r/r!$ and $\mathcal G(t)=\sum_{l=0}^5\kappa^lG_l(T_1)t^l/l!$, working modulo $t^6$. The original triangular trace formula, stated there with one representative for each free six-unit orbit, becomes upon summing over all $u\in D$
$$
         \exp(A(T_2)t)\mathcal L(t)
                   =c\exp(\eta t)\operatorname{Tr}
                               \bigl(\exp(-\eta t)\mathcal G(t)\bigr). \tag{4}
$$
Indeed each orbit summand originally multiplies $\sigma_u\mathcal G(t)$ by $\exp(-\delta_u t)$; now apply (3). The two exponential factors in front have constant term one. Since the native $\overline L_0=\overline L_1=0$, the coefficient of $t^2$ gives (2). More generally, if $\overline L_j=0$ for $j<r\le5$, the true $\overline L_r$ equals $c\operatorname{Tr}\sum_{l=0}^r {r\choose l}(-\eta)^{r-l}\kappa^lG_l(T_1)$, so no second-layer parameter is needed for that first surviving coefficient.

## One short primitive CM action

Fix the old modulus $M$. In an integral basis $1,\omega$ of the Eisenstein integers take
$$
          a=1+M(i+j\omega),\qquad 1\le i,j\le H,
             \qquad H=\lceil p^{1/8+\epsilon_0}\rceil ,
$$
where $0<2\epsilon_0<\min(\epsilon,1/4)$. For large $p$ the residues $\bar a\bmod\pi$ form a proper rank-two generalized arithmetic progression of size $H^2$. A collision would give a nonzero multiple of $\lambda$ of norm $O_M(H^2)<p$; also every $a$ is a unit at both study marks by the same norm bound. The rank-two Burgess estimate of Alsetri and Shao gives a power saving $O_{\epsilon_0}(H^2p^{-\delta})$ for the sum of each nontrivial multiplicative character on this progression, uniformly in the character. See [Burgess-type character sum estimates over generalized arithmetic progressions of rank 2, Theorem 1.1](https://arxiv.org/pdf/2509.07765).

By the standard primitive-element indicator, the number of generators in the progression is
$$
        \frac{\varphi(e)}{e}H^2
                     \bigl(1+O_{\epsilon_0}(2^{\omega(e)}p^{-\delta})\bigr).
$$
This follows by expanding the indicator as $\varphi(e)e^{-1}\sum_{d\mid e}\mu(d)\varphi(d)^{-1}\sum_{\operatorname{ord}\chi=d}\chi$. Since $2^{\omega(e)}=p^{o(1)}$, a generator exists. The corresponding $Na=O_M(H^2)$ gives the claimed degree. The representation (2) isolates the original aggregate trace; the low degree of its input alone gives no uniform lower bound for that trace.
