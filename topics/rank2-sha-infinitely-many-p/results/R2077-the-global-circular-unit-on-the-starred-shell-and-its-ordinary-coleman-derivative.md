# R2077 — The global circular unit on the starred shell and its ordinary Coleman derivative

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-global-circular-unit-on-the-starred-shell-and-its-ordinary-coleman-derivative.md)。以下保留全部证明正文。

# The global circular unit on the starred shell and its ordinary Coleman derivative

Let $A,B,C$ have coefficients $225,2025,25$, respectively, and let $K=\mathbf Q(\lambda)$, $\lambda^2=-3$. Retain the arithmetic CM generators, the cubic marking $\delta_s$, and the fixed integer clearing $d$ in [the original prime table](../notes/2026-12-11-one-fixed-integer-brandt-table-and-a-product-of-residue-directions-detecting-every-usual-primary.md), [the squarefree projection](../notes/2026-12-11-the-exact-projection-of-the-integer-table-at-every-squarefree-shell-and-eighty-nine-in-every-progression.md) and [the repeated split shell](../notes/2026-12-11-the-repeated-prime-shell-at-its-own-study-prime-and-the-integral-ordinary-point-quotient.md). Use one sufficiently divisible $d$ common to all three calculations. A further fixed multiple raises all the units below to that power and changes only a fixed finite set of primes in the order laws.

For a squarefree product $n$ of the retained split primes, or a power $n=p^k$ of one of them, write $H_n=(\mathbf Z/n)^\times$. Fix compatible primitive roots $\zeta_n$ with $\zeta_{ne}^e=\zeta_n$. For $\epsilon\in\mu_6$ take the actual coefficient $R_n(j)=R_n^{AC}(j)$ of the integer table, before its CM trace, and put
$$
 w_n^\epsilon(j)=d\,{\rm Tr}_{K/\mathbf Q}(\lambda\epsilon R_n(j)),
 \qquad
 U_n^\epsilon=\prod_{j\in H_n}(1-\zeta_n^j)^{w_n^\epsilon(j)}.       \tag{1}
$$
At a prime power the periodic Weyl calculation uses the same fixed finite old action, so $d$ also clears the six indicated weights there. Write $w_n=w_n^1$ and $U_n=U_n^1$. Every weight has sum zero. For the squarefree case this follows from the prime mass and the exact projection (6) of the squarefree calculation. For prime powers the primitive label sums have zero $A$-mass by the split ray relation starting from the zero mass at level one, and the imprimitive label sums are inflations of lower zero-mass sums. Complex multiplication by $-1$ preserves both original rigidified sections, so $w_n^\epsilon(-j)=w_n^\epsilon(j)$. Therefore (1) is a totally positive global circular unit. For $n$ with two or more prime factors this also uses $\Phi_n(1)=1$. For $n=p^k$ all factors have the same valuation at the sole prime above $p$ and are units elsewhere; the total valuation is zero. Each pair $j,-j$ contributes a power of $|1-\zeta_n^j|^2$ under every complex embedding.

## One prime and the full group of integral units

For a split prime $s$ put $F_s=\mathbf Q(\zeta_s)^{\mu_6}$ and $\Gamma_s=H_s/\mu_6$, taking the actual sixth roots in $H_s$. The weight $w_s$ is constant on their orbits by the original six-unit invariance of the marked sections. Fix a generator $\sigma=\sigma_g$ of $\Gamma_s$ where $\sigma_g(\zeta_s)=\zeta_s^g$. Let
$$
 \beta_s=\prod_{\epsilon\in\mu_6}(1-\zeta_s^\epsilon),
 \qquad W_s=\sum_{a\in\Gamma_s}w_s(a)[a],
 \qquad m_s=a_s(A)-\delta_s-\bar\delta_s .
$$
Here and below $x^{\sum c_g[g]}=\prod_g g(x)^{c_g}$. The number $\beta_s$ generates the unique prime $\mathfrak S$ over $s$ in $F_s$ and has norm $s$. Indeed $1-\zeta_s$ is a uniformizer in the full cyclotomic field and $\beta_s$ is its norm down to $F_s$. The extension above $s$ is totally ramified at every step. Thus
$$
  U_s=\beta_s^{W_s},\qquad W_s\in I_s=\ker(\mathbf Z[\Gamma_s]\to\mathbf Z),
  \qquad U_s\bmod\mathfrak S=Z_s.                                 \tag{2}
$$
For the last equality divide each factor of (1) by $1-\zeta_s$, using total exponent zero, and reduce $(1-\zeta_s^j)/(1-\zeta_s)$ to $j$. More generally the exact order formula is
$$
 {\rm ord}(Z_s^{m_s})=\min\{a>0:\ 
 U_s^{a m_s}=\sigma(v)/v,\quad v\in\mathcal O_{F_s}^{\times}\}.       \tag{3}
$$
The same minimum is attained with a totally positive circular unit $v$. To prove necessity observe that every integral unit and its conjugates have the same residue in $\mathbf F_s$. For sufficiency use the isomorphisms $I_s/I_s^2\simeq\Gamma_s\simeq (H_s)^6$, carrying $[g]-1$ to $g^6$. The first isomorphism follows by writing $\Gamma_s$ as a cyclic group and reducing its single relation modulo $(\sigma-1)^2$. For a general augmentation-zero sum this composite sends $W_s$ to $Z_s$. Indeed the product of the six labels of an orbit $a\mu_6$ is $-a^6$ and the signs cancel by the zero mass of $W_s$. If $(Z_s^{m_s})^a=1$ we may therefore write $a m_s W_s=(\sigma-1)V$ with $V\in I_s$. The choice $v=\beta_s^V$ proves (3) with the stated global integrality and positivity.

In fact residue induces an isomorphism on the entire cyclic unit cohomology
$$
 \ker\!\left(N_{F_s/\mathbf Q}:\mathcal O_{F_s}^{\times}\to\{\pm1\}\right)
 \big/(\sigma-1)\mathcal O_{F_s}^{\times}
                      \ \xrightarrow{\sim}\ (\mathbf F_s^\times)^6 .   \tag{4}
$$
For a norm-one unit $v$ write $v=\sigma(x)/x$ by Hilbert 90. Its principal fractional ideal $(x)$ is invariant. Away from $s$, an invariant ideal is extended from a rational ideal: all primes above each rational prime are conjugate and unramified. At $s$ it is a power of $(\beta_s)$. Hence $x=t\beta_s^a u$ with $t\in\mathbf Q^\times$, $a\in\mathbf Z$ and $u$ a unit. The residue of $\sigma(\beta_s)/\beta_s$ is $g^6$, by taking the six quotients at $1-\zeta_s$. This has order $[F_s:\mathbf Q]$, and $\beta_s^{[F_s:\mathbf Q]}/s$ is a unit. This proves (4), also at the two- and three-primary divisors of $[F_s:\mathbf Q]$. Thus neither an unknown circular-unit index nor a class number enters (3).

Consequently the probabilities and the joint independence in [the order law for the starred residue](../notes/2026-12-11-the-complete-order-distribution-of-the-starred-residue-and-a-single-progression-criterion.md) are exactly those for the order of $U_s^{m_s}$ in (4). Infinitely many study primes with finite whole usual primary for $A/\mathbf Q$ are equivalent to the following global assertion: in every invertible progression of split primes there are arbitrarily large $s$ for which $U_s^{m_s}$ is not $\sigma(v)/v$ for an integral unit of $F_s$. Here progressions are taken as in Section 5 of the order law, with modulus divisible by three and residue one modulo three. The generator of $\Gamma_s$ does not affect the assertion.

## Exact norm relations before reduction

For $n=st$ squarefree with $s$ prime and $t>1$, let $\rho\in H_t$ be the common rescaling of the retained ray labels in (5) of the squarefree-shell calculation. Use $[a]$ for $\sigma_a$ on $\mathbf Q(\zeta_t)$. Then
$$
 N_{\mathbf Q(\zeta_{st})/\mathbf Q(\zeta_t)}U_{st}^\epsilon
 =
 \left((U_t^\epsilon)^{a_s(B)}
        / \bigl([{\rho}]U_t^{\epsilon\bar\delta_s}
                           \,[\rho^{-1}]U_t^{\epsilon\delta_s}\bigr)
 \right)^{\,1-[s^{-1}]}.                                           \tag{5}
$$
Indeed the norm of $1-\zeta_{st}^j$ is $(1-\zeta_t^j)/(1-\zeta_t^{s^{-1}j})$ for every unit $j$. Among the $s$ lifts of the identity modulo $t$ one omits the multiple of $s$, which accounts for the denominator with this inverse. The projected exponent at $j\bmod t$ is
$$
 a_s(B)w_t^\epsilon(j)-w_t^{\epsilon\bar\delta_s}(\rho^{-1}j)
                         -w_t^{\epsilon\delta_s}(\rho j)
$$
by (6) of the squarefree projection and linearity of the trace. Reindexing gives (5). The distinct old cubic marks and the conductor-dependent rescaling are retained. The single integer $a_s(B)-\delta_s-\bar\delta_s$ arises after taking the finite residue index.

For powers of one sufficiently large split $p$, put $U_{p^0}=1$. The unstabilized recurrence of the repeated-shell calculation gives for $k\ge2$
$$
  N_{\mathbf Q(\zeta_{p^k})/\mathbf Q(\zeta_{p^{k-1}})}U_{p^k}
           =U_{p^{k-1}}^{a_p(B)}U_{p^{k-2}}^{-1}.                   \tag{6}
$$
The norm of $1-\zeta_{p^k}^j$ is now $1-\zeta_{p^{k-1}}^j$; the term inflated from level $k-2$ multiplies back to $U_{p^{k-2}}$ in level $k-1$. At $k=2$ that term is empty because the mixed zero-label mass vanishes. Put $u=\iota(\alpha_B)$ and $v=p/u$, in the same split embedding as the repeated shell. Then
$$
 V_k=\big(U_{p^k} U_{p^{k-1}}^{-1/u}\big)^{u^{-k}}                 \tag{7}
$$
is a norm-compatible sequence in the $p$-completions of the global circular units. Here the lower unit is included in the larger field. Its norm is its $p$th power when checking compatibility at $k\ge2$, and $a_p(B)-p/u=u$.

## The integral ordinary measure and its Coleman series

Use coefficient projection $\operatorname{pr}$ and coefficient inflation $\operatorname{Inf}$ between $H_{p^k}$ and $H_{p^{k-1}}$. On the full unit groups define
$$
 \nu_k=u^{-k}\big(w_{p^k}-u^{-1}{\rm Inf}\,w_{p^{k-1}}\big).
$$
Take $w_{p^0}=0$. The recurrence above and $\operatorname{pr}\operatorname{Inf}=p$ give $\operatorname{pr}\nu_k=\nu_{k-1}$ for $k\ge2$. These integral measures have mass zero. Write $\nu$ for their limit on $\mathbf Z_p^\times$. For the original $DE=AC,CC$ coefficient set $b=\iota(b_{DE})$ with $b_{AC}=\alpha_B$ and $b_{CC}=\alpha_C$. Its ordinary measure is $b^{-k}\iota(N_k^{DE})$, using the unnormalized definition $N_k^{DE}=b_{DE}^{-k}M_{D,k}^{\natural}M_{E,k}$ from the repeated shell. Indeed the two ray projections multiply the product by $\alpha_D\alpha_E=b_{DE}^2$ and their opposite group translations cancel, giving $\operatorname{pr} N_k^{DE}=b_{DE}N_{k-1}^{DE}$. This is why the additional factor $b^{-k}$ is needed. In particular the true $CC$ measure has mass $(1-u_C^{-1})^2$ and the primitive $AC/CC$ ratio contains $(\alpha_C/\alpha_B)^{2k}=\delta^{-k}$.

Denote by $\mathcal N$ the resulting ordinary $AC$ measure pushed to $\Gamma=1+p\mathbf Z_p$ by $j\mapsto\langle j\rangle=j/\omega(j)$, with coordinate $T=[1+p]-1$. Likewise write $\bar\nu$ for the pushforward of $\nu$. The inverse-label identity $\overline{R_k(j)}=R_k(j^{-1})$ before the split embedding gives
$$
 \bar\nu=d\,\iota(\lambda)(\mathcal N-\mathcal N^{\natural}),
       \qquad \bar\nu'(0)=2d\,\iota(\lambda)\mathcal N'(0).           \tag{8}
$$
For $l_p(j)=\log_p(j)/\log_p(1+p)$ define $\Lambda_p^{\rm ord}$ by the compatible residues
$$
     u^{-k}l_p(Z_{p^k})\equiv\Lambda_p^{\rm ord}\pmod {p^{k-1}}.
$$
To verify this apply $l_p$ modulo $p^{k-1}$ to $\nu_k$. The sum of the logarithms on the $p$ lifts of a unit $j$ is $p\,l_p(j)$ modulo $p^{k-1}$ by the lift product. Thus $B_k=u^{-k}l_p(Z_{p^k})$ satisfies
$$
       B_k\equiv\bar\nu'(0)+(v/u)B_{k-1}\pmod {p^{k-1}}.
$$
Since $v/u\in p\mathbf Z_p$, induction gives
$$
       (1-v/u)\Lambda_p^{\rm ord}=\bar\nu'(0).                     \tag{9}
$$


Write $\mathscr C_\nu(S)$ for the multiplicative integral
$$
 \mathscr C_\nu(S)
 =\mathop{\int\nolimits^\times}_{a\in\mathbf Z_p^\times}
       \frac{(1+S)^a-1}{\omega(a) S}\,d\nu(a)
               \quad\in 1+(p,S)\mathbf Z_p[[S]].                    \tag{10}
$$
Precisely, take products over the compact-open residue classes, with any representatives $a$ and exponents their $\nu$-masses. The displayed integrand is continuous in $a$ into this abelian pro-$p$ group with its $(p,S)$-adic topology. This follows termwise from the binomial expansion. Reducing modulo any $(p,S)^b$ gives a finite $p$-group, so sufficiently fine partitions give the same product there. This proves existence and independence of representatives, including for $p$-adic integral exponents.

At $S=\zeta_{p^k}-1$ the integral (10) gives the local principal-unit image of the global unit (7). The common denominator disappears by zero mass, while the Teichmüller factors remove the finite prime-to-$p$ part. In fact the residue of $(\zeta^a-1)/(\zeta-1)$ is $a\bmod p$. For the norm property, the product of the integrand evaluated at $\zeta(1+S)-1$, $\zeta^p=1$, equals the integrand evaluated at $(1+S)^p-1$, using that $a$ permutes $\mu_p$ and $\omega(a)^p=\omega(a)$. This can first be checked for positive integers $a$ prime to $p$ and then by continuity. These facts characterize the Coleman series of the local images. Uniqueness follows from Weierstrass preparation since a nonzero bounded power series has only finitely many zeros in the open disk. In particular
$$
      \frac{\log_p\mathscr C_\nu(0)}{\log_p(1+p)}
          =\int l_p(a)\,d\nu(a)
          =(1-v/u)\Lambda_p^{\rm ord}.                              \tag{11}
$$

There is an integral global interpretation of the same first derivative. Let $\Delta=\mu_{p-1}$, $D_k=\mathbf Q(\zeta_{p^k})^\Delta$, and take $c_k=N_{\mathbf Q(\zeta_{p^k})/D_k}(1-\zeta_{p^k})$, using the full norm at every level. These are compatible totally positive $p$-units, with norm $p$ to $\mathbf Q$. The pushforward $\bar\nu$ has augmentation zero, so there is a unique $h\in\mathbf Z_p[[T]]$ with $\bar\nu=T h$. Let $h_k$ be its image for $\operatorname{Gal}(D_k/\mathbf Q)$. In the $p$-completions of the global $p$-unit groups, $W_k=c_k^{h_k}$ then satisfies
$$
      W_k^{\gamma-1}=N_{\mathbf Q(\zeta_{p^k})/D_k}V_k,\qquad
      N_{D_k/\mathbf Q} W_k=p^{\bar\nu'(0)}.                        \tag{12}
$$
Indeed the first identity follows from (7) by multiplying the exponents over the $\Delta$-fibers, with no division by their size. For the second identity $N_{D_k/\mathbf Q}$ sends every conjugate of $c_k$ to $p$ and the sum of the exponents in $h_k$ is $h(0)=\bar\nu'(0)$. Thus the bottom $p$-adic valuation of this once-divided system is exactly the scalar read in (11). The value $p^{\bar\nu'(0)}$ is in the $p$-completion of the rational $p$-units. The computation does not assert that its exponent is a rational integer.

For clarity, this gives the normalized derivative of the repeated shell and its square comparison with the ordinary companion point quotient of that calculation. Its valuation is at least $v_p c(p)$ (after the indicated fixed exclusions), so a nonzero reading proves finiteness of the whole usual primary. The exact equivalence in all study primes is (3)–(4) together with the starred distribution theorem. Equation (5) has a cyclotomic Euler factor and two separate old marking operators. The global units here use precisely these transfers. They are distinct from [the unit that orients the inert anticyclotomic field](../notes/2026-12-11-a-positive-circular-unit-giving-the-exact-anticyclotomic-descent-of-the-three-primitive-cm-central-values.md), whose Kummer root generates that field and whose scale cancels from the primitive central-value ratio. The ordinary norm logarithm of the separate fixed [weight-two form at the marked CM point](../notes/2026-12-11-the-ordinary-tangent-as-the-norm-logarithm-of-one-fixed-weight-two-form-at-its-marked-cm-point.md) acts on its Fourier norm indices. An equality of these two derivatives would require a comparison of their measures or of their normalized point classes. Neither the positivity of the units in (1) nor the nonvanishing of the cyclotomic $p$-unit generator in (12) proves that $\bar\nu'(0)$ is nonzero for infinitely many study primes.
