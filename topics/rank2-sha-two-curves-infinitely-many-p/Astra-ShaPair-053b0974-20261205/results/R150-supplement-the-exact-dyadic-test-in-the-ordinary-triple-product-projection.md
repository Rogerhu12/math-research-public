# The exact dyadic test in the ordinary triple-product projection

Let $p=\ell$ be a split study prime as in R150. Keep its primary generators and the positive function-side packet $\Pi=\operatorname{AI}(\rho\chi_\delta)$, use the unaveraged trace, and write $\alpha$ for the unit root of $\Pi$, $\beta_p=p\chi_{137}(p)/\alpha$. In this note $\beta$ without a subscript is the fixed coefficient used in the old trace. Choose a primitive character $\xi$ of the ray of depth $e$ with $\xi^2$ still primitive. For the Hida comparison take $\xi$ of $p$-power order on the principal tame branch. On Gaussian numbers write $u(a)=\xi(a\bmod\bar\pi^e)$, $v=u^c$, and let $\nu=\xi$ on rational units, so $\nu\circ N=uv$. Fix an embedding $\sigma$ of the old field $L=\mathbf Q(\zeta_{17})$, acting on all old scalars and fixing the angular variable. In the individual formulas suppress $\sigma$. Put
$$
 g=\theta_{\eta_1u^2},\quad h=\theta_{\eta_2u^2},\quad h'=\theta_{\eta_2v^{-2}},
 \qquad k=\nu^{-2},\quad t=\xi(2),\quad q_g=\eta_1(1+i)t.
$$
These are normalized primitive forms; notation such as $V_d h$ refers to the classical $q$-series dilation. The two appearances of $h'$ below include its original omission on the designated Gaussian prime.

For each $\sigma$ define $I_{\sigma,p}(\xi)$ to be the first coefficient of the $\Pi$-isotypic ordinary projection of $(V_8 g) h[k]$ at tame level $M=4384$; the input is conjugated by $\sigma$ only in its old finite characters. Here $h[k]$ has coefficient $k(n)a_n(h)$ for $(n,p)=1$ and zero for $p\mid n$. Write $\kappa_\sigma=\sigma(\eta_1(\pi)\eta_2(\bar\pi))$ and $\kappa'_\sigma=\sigma(\eta_1(\bar\pi)\eta_2(\pi))$ and set
$$
 E_{\sigma,p}=\frac{1-\chi_{137}(p)/\alpha^2}
 {(1-\kappa_\sigma/\alpha)(1-\kappa'_\sigma/\alpha)} .
$$
Then the ordinary element of R150 has the following actual test-vector formula:
$$
 \boxed{\displaystyle
 \Theta'_{\alpha,e}(\xi)=
 4(1-\beta_p/\alpha)\,\xi(8)\!
 \sum_{\sigma:L\hookrightarrow\overline{\mathbf Q}}
 \sigma\big(\beta\eta_1(1+i)^3\big)\,E_{\sigma,p}\,I_{\sigma,p}(\xi).}       \tag{1}
$$
The original $i$ in $\beta$ is fixed by the coefficient trace. No congruence-number normalization is included in $I_{\sigma,p}$.

## One-sided $p$-depletion

At a coefficient $n$ prime to $p$, multiplying the $\eta_2u^2$ term by $\nu^{-2}(n)$ changes it to $\eta_2v^{-2}$. Thus $h[k]=(h')^{[p]}$, the literal $p$-depletion. Write $\lambda=1+i$ and $\widetilde\gamma=\eta_2u^2$, $\gamma=\eta_2v^{-2}$. The original Euler polynomials are $A(\gamma)=(1-\gamma(\lambda)V_2)\theta_\gamma$, $D(\gamma)=(2\gamma(\lambda)V_8-V_4)\theta_\gamma$. Since $\lambda^2=2i$, $\widetilde\gamma(\lambda)=\eta_2(\lambda)t$ and $\gamma(\lambda)=\eta_2(\lambda)/t$. The identity $(V_dh)[k]=k(d)V_d h[k]$ gives
$$
 A(\widetilde\gamma)[k]=A(\gamma)^{[p]},\qquad
 D(\widetilde\gamma)[k]=t^{-4}D(\gamma)^{[p]},\qquad
 \widetilde\gamma(2)t^{-4}=\gamma(2).
$$
Thus the two dyadic placements in the first chart with its second leg depleted have exactly the native $g,h$ coefficients before twisting the second leg.

For $s\ge e$ compare tuples of norm $p^s n$. With the first column active, $p\nmid Nb$ forces $p\nmid Na$ and both other entries are units. On these tuples the angle equals that of $C_e$. Conversely every tuple in $C_e$ has both norms prime to $p$. The same condition holds with $2b$ or $2a$ since $p$ is odd. Therefore $U_{p^s}$ of the depleted product is exactly $U_{p^s}C_e$. The column-boundary bijections in R150 give $U_{p^s}(A_e-C_e)=\kappa U_{p^{s-1}}A_e$ and $U_{p^s}(B_e-C_e)=\kappa' U_{p^{s-1}}B_e$. All these statements precede the fixed coefficient trace.

Take the characteristic-zero projector onto the isotypic packet $\Pi$ away from the bad places and its ordinary $U_p$-quotient of eigenvalue $\alpha$. Write $l$ for its first coefficient at the original tame level. The packet there has exactly its tame newform line, and at $p$ its ordinary line. In particular $l(U_p X)=\alpha l(X)$ and $l(f_\Pi)=\alpha/(\alpha-\beta_p)$ from the two standard $p$-stabilizations. Applying the column identities gives
$$
 l(C_e)=(1-\kappa/\alpha)l(A_e)=(1-\kappa'/\alpha)l(B_e),\qquad
 l(A_e+B_e-C_e)=E_{\sigma,p}l(C_e).
$$
Here $\kappa\kappa'=\chi_{137}(p)$. The denominators cannot vanish, since every complex conjugate of $\alpha$ has absolute value $\sqrt p$ while $\kappa,\kappa'$ are roots of unity.

To remove $\Delta_{137}$ in R150 after projection, first project to the whole isotypic packet, retaining the enlarged old space on its output. The deletion commutes with this projection and with the ordinary projection because it uses only translates at $137$. At the initial tame level $M$, the ordinary packet is the line of the normalized ordinary stabilization. Deleting its $137$-multiples is injective on that line since its first coefficient is one. Thus the undepleted ordinary equality follows on the original line. No Petersson scalar for projecting the depleted vector back down is used.

## The two translates at $2$

Pass to the original $g,h'^{[p]}$ after the twist and again suppress the coefficient embedding. Put $q_h=\eta_2(1+i)/t$. Then $q_gq_h=\chi_{\bar\delta}(1+i)=1$ by the actual old quadratic sign, and the corresponding Fourier coefficients at $4$ are $q_g^2,q_h^2$. Define $T_{ab}=l((V_{2^a}g)(V_{2^b} h'^{[p]}))$. Both weight-one legs have $2$-conductor exponent $2$; the target has exponent $5$. If $|a-b|\le2$, remove the common dilation $V_{2^{\min(a,b)}}$. The resulting form has exponent at most $4$, so its automorphic components exclude $\Pi$ and the common dilation preserves that exclusion. Only $T_{30}$ and $T_{03}$ survive in the eight-term dyadic expansion. Their coefficients are respectively $2q_g^3$ and $2q_h^3$.

Choose a common odd multiple $M_o$ of the away-$2$ levels including the depletion. Normalize $w_{32}=\bigl(\begin{smallmatrix}32a&b\\32M_oc&32d\end{smallmatrix}\bigr)$ by $\det=32$, $a=1\bmod M_o$, $b=1\bmod32$; normalize $w_4$ in the same manner. Let $D_s=\operatorname{diag}(s,1)$. For $0\le j\le3$ the matrix $2^{-j}D_{2^j}w_{32}D_{2^{3-j}}^{-1}$ equals $\bigl(\begin{smallmatrix}2^{2+j}a&b\\4M_oc&2^{5-j}d\end{smallmatrix}\bigr)$ with determinant $4$. Its product on the right by $w_4^{-1}$ lies in $\Gamma_0(4M_o)$ with lower-right entry $1\bmod4$ and $2^{-j}\bmod M_o$. Hence for a weight-one form $g$ with the stated normalized partial eigenvalue,
$$
 (V_{2^j}g)|W_{32}=2^{(3-2j)/2}q_g^{-2j}\lambda_4(g)V_{2^{3-j}}g.
$$
The same identity applies to $h'^{[p]}$: $p$-depletion is $1-a_p(h')V_p$ and the $W_4$ commutator phase is $\chi_{-4}(p)=1$. For a primitive weight-one form of this CM type the normalized companion under $W_4$ is the same form by the quadratic self twist of induction from $\mathbf Q(i)$. The Atkin–Li prime-power formula gives $\lambda_4(g)=4^{-1/2}G(\chi_{-4})/a_4(g)=i/q_g^2$, and similarly for $h'$. Their product is $-1$. See Atkin–Li, Theorem 2.1, also Brunault–Neururer, *Fourier expansions at cusps*, §5, Theorem 5.3, with the same matrix convention. The weight-two $W_{32}$ eigenvalue on $\Pi$ is $-1$. Indeed its local component is that of $E_1$ because $\chi_\delta(1+i)=1$; its old character at $2$ is unramified with value $\chi_{137}(2)=1$. For completeness the level-$32$ form of $E_1$ is $f(z)=\eta(4z)^2\eta(8z)^2$: the eta transformation criterion and positive cusp orders give a weight-two cusp form of trivial character at level $32$, and its coefficients through the Sturm bound $8$ agree with those of $E_1$ ($q-2q^5$). The transformation $\eta(-1/z)=\sqrt{-iz}\eta(z)$ gives $f(-1/(32z))=-32z^2 f(z)$, hence its normalized $W_{32}$ eigenvalue is $-1$. The old prime-to-$2$ determinant components of the normalized $w_{32}$ contribute no extra character. The ordinary projection commutes with this dyadic operator ($p=1\bmod8$). We get $T_{03}=q_g^6 T_{30}$. The full dyadic expression has projection $4q_g^3 T_{30}$, and $T_{30}=I_{\sigma,p}(\xi)$. Combining with the fixed-R150 coefficient and $l(f_\Pi)$ proves (1).

## The published test and its scope

Use the primitive Hida family specializing to $\bar\Pi=\operatorname{AI}(\rho\chi_{\bar\delta})$ and the two ordinary one-sided CM families through $\eta_1^\sigma,\eta_2^\sigma$. The prime-to-$p$ character twist in Hsieh's projector sends $\bar\Pi$ to the function-side $\Pi$ and its unit root to $\alpha$. On the common principal wild diagonal the critical twisting operator on the second leg is $[k]$: each weight-one nebentypus has $p$-component $\nu^2$, and the inverse half product is $\nu^{-2}$. The tame branch is chosen to give the trivial twist at its origin.

In Hsieh, *Hida families and $p$-adic triple product $L$-functions*, §3.4–3.6, the local conductor exponents at $2$ are $(5,2,2)$ and at $137$ they are $(1,1,1)$. Thus $2\in\Sigma_f^{\max}$, there are no type IIb corrections, and $(d_f,d_g,d_h)=(1,8,1)$ by (3.3). The tame trace is at identical levels, since $N=N_f=4384$. Definitions 3.3 and 3.5 give $g^\star=V_8g,\ h^\star=h,\ H^{\rm aux}=H$. Consequently $I_{\sigma,p}$ is the specialization of that unbalanced $p$-adic $L$-function divided by the single chosen congruence generator for the first family, on the ordinary branches where the construction applies. Castella, *Generalised Kato classes on CM elliptic curves of rank 2*, Proposition 3.3.1 and its proof, records the removal of the square-free common-level condition when the two weight-one legs are principal series at their ramified places. Here $137$ splits and at $2$ the unramified Gaussian characters extend by the norm, giving principal series. At large ordinary $p$ with $r(\mathfrak p)\ne1$ the weight-one residual roots are distinct. The target second constituent is exactly $\lambda_0\lambda_1^c\lambda_2^c=\rho(\chi_{137}\circ N)$, the rank-two $E_{137}$ character. Its central complex $L$-value vanishes. The other three, rank-zero companion factors have nonzero central values by R149 and the nonzero $E_1$ value. These companion statements do not assert that the target generalized Kato class is nonzero.

All the $E_{\sigma,p}$ are $p$-units outside $O(\sqrt X\log X)$ split primes $p\le X$. A bad numerator or denominator forces $\alpha^{68}=1\bmod p$; the exponent $68$ includes $\chi_{137}(p)=-1$. Since $\alpha$ is a signed one of $\pi,\bar\pi$, reduction gives $\alpha=\pm a_p(E_1)\bmod p$. The nonzero even CM trace $a_p(E_1)$ satisfies $|a_p(E_1)|\le2\sqrt X$. Each possible trace contributes only $O(\log X)$ prime divisors of its nonzero $68$th power minus one. This estimate concerns the individual displayed Euler factors. Formula (1) retains the $\sigma$-dependent corrections inside the trace. Its old sum and the congruence generator still enter the comparison with an integral generalized Kato class.

## Sources and verification

The original signed tables, actual ray trace and fixed companion values are R108, R147 (including its four supplements), R149 and R150 in this session. This calculation uses their original normalization throughout. The external formulas used above were checked in [Hsieh, sections 3.3–3.6, (3.3), Definitions 3.3/3.5 and (3.17)](https://www.math.ntu.edu.tw/~mlhsieh/research/TRIPLE3.pdf), [Brunault–Neururer, Theorem 5.3 and its normalized partial Atkin–Lehner matrices](https://perso.ens-lyon.fr/francois.brunault/recherche/Fourier_expansions.pdf), and [Castella, Proposition 3.3.1 and its proof](https://arxiv.org/pdf/2204.09608). In (3.17) the present weights give $m=(2-1-1)/2=0$, so no additional differential operator is present. Root and global review independently checked the local phases, the two surviving dyadic translates, the conjugate first family, and the whole-isotypic removal of $\Delta_{137}$. This supplement proves the displayed normalization and density estimate. It does not prove a nonzero augmentation derivative or a new usual Tate–Shafarevich primary finiteness statement.
