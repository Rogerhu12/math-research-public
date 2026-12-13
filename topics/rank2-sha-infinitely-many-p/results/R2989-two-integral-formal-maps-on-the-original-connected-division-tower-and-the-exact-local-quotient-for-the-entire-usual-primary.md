# R2989 — Two integral formal maps on the original connected division tower and the exact local quotient for the entire usual primary

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-two-integral-formal-maps-on-the-original-connected-division-tower-and-the-exact-local-quotient-for-the-entire-usual-primary.md)。以下保留全部证明正文。

# Two integral formal maps on the original connected division tower and the exact local quotient for the entire usual primary

Use the same split ray and the [two fixed additive antiderivatives](../notes/2026-12-13-fixed-additive-antiderivatives-of-two-unary-theta-sections-give-independent-elliptic-logarithms-at-every-connected-division-level.md) $H_A,H_C$ for the coefficient $225$ and coefficient $25$ rows in degree 360. Require also complete splitting of the fixed old coefficient field and take $\pi$ to be the arithmetic Frobenius generator for $E_1$ at the chosen place, using the same old congruences. These choices are simultaneous by imposing the ray conditions on a generator congruent to one modulo both the old data and the CM conductor. Then $[\pi](t)\equiv t^p\bmod p$ in $t=-x/y$. All formal maps below use the **original** formal group $\mathcal F=\widehat E_1$ over $\mathbf Z_p$. In particular the local field contains its own formal torsion.

Choose $P_b$ of exact order $\pi^b$ with $[\pi]P_{b+1}=P_b$, and put $L_b=\mathbf Q_p(P_b)$. On $P_b$ the group of $L_b/\mathbf Q_p$ acts as $(\mathbf Z/p^b)^\times$, by ordinary inertia. Put $\gamma=1+p$, let $s$ act by $[\gamma]$ and let $R_b=\mathbf Z_p[\langle s\rangle]$, where $s$ has order $p^{b-1}$. For the tame factor use the projector $e$ to the character $\omega_p$. Set
$$
          \mathcal L_b=e\log_{\mathcal F}\mathcal F(\mathfrak m_{L_b}),
                      \qquad T_b=s/\gamma-1 .
$$
Thus torsion is killed before forming any index. We construct two integral maps $f_A,f_C\in t^2\mathbf Z_p[[t]]$ giving $x_{D,b}=\log_{\mathcal F}(f_D(P_b))$. Then
$$
 \begin{gathered}
       \mathcal L_b=R_b x_{C,b}\simeq R_b,\qquad
       \operatorname{Tr}_{b/b-1}x_{D,b}=\bar\pi\,x_{D,b-1}\quad(b\ge2),\\
       \mathcal L_b/(T_b\mathcal L_b+R_b x_{A,b})
                  \simeq \mathbf Z_p/p^{\min(b,t_p)}\mathbf Z_p,
          \qquad t_p=v_p\left((U_A/U_C)'(0)\right).                    \tag{1}
 \end{gathered}
$$
Here $U_D$ are the original trivial-tame unit measures and $v_p(0)=\infty$. Consequently finiteness of the whole usual primary of $E_{225}/\mathbf Q$ is equivalent to a single strict index test at some $b$:
$$
                         x_{A,b}\notin T_b\mathcal L_b.                 \tag{2}
$$
These are actual formal points over $L_b$, with no height or modular-map comparison index. The construction does not assert that these individual local points are global algebraic points.

## Integral formal maps

Put $d=\pi/\bar\pi$. With $\eta$ the nonzero scalar of the connected trace in the additive-antiderivative calculation define
$$
 h_D(t)=e\big(H_D(t)-(\eta/\pi)H_D([d]t)\big),
 \qquad
             eF(t)=\frac1{p-1}\sum_{\epsilon\in\mu_{p-1}}
                                     \epsilon^{-1}F([\epsilon]t).
$$
Write $\iota(T)$ for the formal multiplicative marking, with $\log_{\mathcal F}\iota(T)=\Omega_p\log(1+T)$. Under this marking
$$
       h_D(\iota(T))=\Omega_p
          \int_{\mathbf Z_p^\times}\frac{(1+T)^x-1}{x}\,d\widetilde\nu_D(x),
                                                                         \tag{3}
$$
where $\widetilde\nu_D$ averages the unit part of the original measure by multiplication by tame units. In fact the removed derivative is the connected term with scalar $\eta/\bar\pi$ as in (3) there. The inverse tame weight on the primitive cancels the factor from the change of variable in the derivative. Formula (3) has integral coefficients because $x$ is a unit. The coordinate changes are integral units in their linear terms over the completed unramified ring. Since the original data, $d$, $\eta$ and the endomorphisms in this formula are over $\mathbf Q_p$ (the trace operator is defined over the split completion), $h_D\in t\mathbf Z_p[[t]]$. Its linear coefficient is $U_D(0)$.

For a germ let $sF(t)=F([\gamma]t)$, $T_* =s/\gamma-1$. The two integral germs
$$
                         w_A=h_A,\qquad w_C=T_* h_C
$$
have zero linear term, the first by the original central zero. Define the maps by
$$
        \log_{\mathcal F}(f_D(t))
               =\sum_{k\ge0}\pi^{-k}w_D([\pi]^k t).                    \tag{4}
$$
The series converges coefficientwise: in the additive coordinate the factors at degree $j\ge2$ are $\pi^{k(j-1)}$. Its difference with $\pi^{-1}$ times its pullback by $[\pi]$ is $w_D$.

Here is the integrality verification for (4). If $F$ is any integral series with zero constant, then
$$
    \log_{\mathcal F}F(t)-\pi^{-1}\log_{\mathcal F}F([\pi]t)
                              \ \in\ \mathbf Z_p[[t]] .
$$
Indeed $[\pi]F(t)$ and $F([\pi]t)$ agree modulo $p$ by Frobenius, so their formal group difference is in $p t\mathbf Z_p[[t]]$, whose logarithm is divisible by $p$ by integrality of the differential. Conversely solve (4) first formally in characteristic zero. If the map is integral below degree $j\ge2$, subtract the logarithm of its integral truncation there. The resulting difference under $1-\pi^{-1}[\pi]^*$ is integral by the preceding argument. Its coefficient in degree $j$ is $(1-\pi^{j-1})$ times the first unknown coefficient of the map, proving integrality inductively. At any division point (4) reduces to the finite sum through $k=b-1$ by iterating the difference equation on the disk. The tame action is the specified one on these logarithms. The top summand has trace zero by (3), since the $p$ lifts differ by the kernel of $[\pi]$. The remaining terms have trace factor $p/\pi=\bar\pi$ compared with the preceding level. This proves the trace assertion.

## The reference lattice, including the torsion cost

Over the completed unramified integers $O$ identify the division field with the cyclotomic extension using the marking. Since $L_b$ is totally ramified of degree $\varphi(p^b)$, this is integral base change: a uniformizer still has its Eisenstein polynomial. Use $P_i$ with $1+T=\zeta_i$, a primitive $p^i$th root, in the chosen marking. Compatibility of the $\zeta_i$ under $p$-th powers is unnecessary. The additive $e$-part of the integers after this base change decomposes as
$$
      \bigoplus_{i=1}^b O[\langle s\rangle]\, e\zeta_i
                 \simeq\bigoplus_{i=1}^b O[X]/\Phi_{p^{i-1}}(X),
                       \quad X\mapsto s.                               \tag{5}
$$
Powers of the roots span, the constant is killed by $e$, and the trace from each layer $i\ge2$ on $\zeta_i$ vanishes. The displayed cyclic quotients thus surject. The ranks agree by the characteristic-zero regular representation, so this is an isomorphism. The $e$-part is unchanged if we use the maximal ideal instead of the integers.

By (3), $h_C(P_i)$ generates the $i$th summand of (5). More explicitly it is $\Omega_p U_C(s/\gamma-1)e\zeta_i$: for $x=\epsilon\gamma^z$ the factor $1/x$ cancels the tame action and leaves $\gamma^{-z}s^z$ in the integral. The discarded constant term vanishes by tame averaging. This operator is a unit since $U_C(0)$ is a unit and $s/\gamma-1$ is topologically nilpotent. Use the fractional lattice generated by the single orbit of
$$
                         y_b=\sum_{i=1}^b\pi^{i-b}h_C(P_i).
$$
It has exactly the same covolume as (5). To see this, before scaling the summands the projection of $O[X]/(X^{p^{b-1}}-1)$ into the direct sum of the cyclotomic quotients has index length
$$
                     \sum_{i=1}^b(b-i)\varphi(p^{i-1}).
$$
Indeed adjoining a higher factor $\Phi_{p^{j-1}}$ contributes the valuation of its resultant with the product of the earlier factors, and at every earlier root its value is $p$. This also follows successively from the exact sequence for two monic relatively prime over the fraction field factors, whose last term is the quotient by both. Scaling each summand by $\pi^{i-b}$ cancels precisely this length. All the primitive coordinates are nonzero and the orbit is free over the group ring. Multiplication by $T_b$ has determinant of valuation $b$, since $v_p(\gamma^{p^{b-1}}-1)=b$. Hence the orbit lattice of $x_{C,b}=T_b y_b$ has index length $b$ relative to the additive lattice in the sense of determinants.

The actual logarithm lattice has exactly that covolume as well. Work first over $\mathbf Z_p$. At high integral depth the formal logarithm is an equivariant isometry onto the corresponding additive ideal. Between the first and that high depth the associated graded of the formal group is the additive graded, equivariantly. The tame projector is exact. The kernel of the logarithm on the formal group is its torsion, since multiplication by a sufficiently large power of $p$ takes each point into the isometry range. This torsion is precisely the cyclic group of order $p^b$ in $L_b$ by ordinary inertia and the degrees of the connected division fields. It lies entirely in the $e$-part. Thus passing to the logarithm costs length $b$, and the determinant comparison is preserved by unramified base change. The inclusion of the reference orbit in the logarithm lattice was already proved by integrality of (4). Equality follows.

## The quotient at the actual division character

Put $V=U_A/U_C$. Its coefficients belong to $\mathbf Z_p$. Indeed the unramified Frobenius acts on the multiplicative marking by an automorphism of the formal multiplicative group, hence by a common unit rescaling of the arguments of the two measures, since the old data are split. On the wild Mellin series this is the same group-like multiplier and cancels. Frobenius-fixed completed unramified integers are $\mathbf Z_p$. Also $V(0)=0$.

Equation (3) gives $h_A(P_i)=V(T_b)h_C(P_i)$ in each layer by the same computation as in (5). Consequently
$$
      x_{A,b}=V(T_b)y_b =
                 (V(T)/T)|_{T=T_b}\,x_{C,b}.
$$
In $R_b/(T_b)$ the relation on $s$ gives the exact scalar ring
$\mathbf Z_p/(\gamma^{p^{b-1}}-1)=\mathbf Z_p/p^b$. The coefficient of the target reduces there to $V'(0)$. This proves (1) and (2) by the [signed physical comparison](../notes/2026-12-13-one-fixed-signed-hermite-sequence-approximates-the-genuine-inverse-heegner-point-quotient-at-arbitrarily-many-primes.md), whose constant is a unit outside the fixed exclusions. In particular the first strict inequality occurs at $b=t_p+1$ if the derivative is nonzero. To prove the main assertion by this quotient requires the strict inequality for infinitely many distinct primes.
