# R1082：mixed普通首格的真旧迹和单边属符号

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**本条结论已核清，主目标未完成。** K−3真实mixed两q旧迹为½ind(β/α)(Tq−2)P0；admissible q杀此首格，P0左trivial toric另由L(E,1)=0消。右属单位不足。仅模形式恒等式，不扩充原Selmer源。

[原完整本原格](R1082-one-faithful-ray-character-at-precision-p2.md)；本文K−3固定导子扩展不作为原Marannino Selmer定理的既付假设。

This computation concerns the modular form in the explicit reciprocity law. It fixes its two actual old traces at $q$. It does not perform an integral comparison between the Bloch--Kato logarithm and the first ring-class derivative.

Let $D=389$, $K=\mathbf Q(\sqrt{-3})$, and $p\equiv5\bmod24$ in the ray with $(D/p)=1$. Take $j=(p+1)/2$, $h=j-1$, $k=p+1$, $l=m=h+2$, $\delta=\sqrt{-3}$, and $\psi((a))=\epsilon_\delta(a)a^j$ on ideals prime to $\delta$, where $\epsilon_\delta$ is the sign of $a\bmod\delta$ in $\mathbf F_3^\times$. It is unchanged by conjugation. Its value on units compensates $u^j$. The primitive theta series has weight $l$ and level $9$. In the computation choose a split $q=\mathfrak q\bar{\mathfrak q}$ as in the first-derivative criterion, with $q=1\bmod p$ and the true $q$ Frobenius of $E$ having trace $2\bmod p$. Fix the faithful $\rho$ on the $\mathfrak q$-ray corresponding to one generator of its order-$p$ quotient, and use $\rho^{-c}$ on the $\bar{\mathfrak q}$-ray. Fix $v$ above $p$, put $\zeta=\zeta_p$, $\varpi=\zeta-1$, and denote by $L$ the discrete logarithm of $\mathbf F_q^\times$ supplied by this choice of generator. We apply it to elements reduced at $\mathfrak q$. In particular $L(-1)=0$. A choice of generator of the ideal $\bar{\mathfrak q}$ does not affect its logarithm because the six units have order prime to $p$.

Write $G,H$ for the two primitive theta series and $G_0$ for the reduction at $\varpi=0$ of the first, including its actual stabilized $q$-coefficient. For $p\nmid n$ write $G(n)=G_0(n)+\varpi G'(n)\bmod\varpi^2$. The coefficients from the original unramified ring may here be reduced modulo $p$ since $p\in(\varpi^{p-1})$. Conjugating the indexing ideals gives exactly
$$
 H(n)=\left(\frac{n}{p}\right)(G_0(n)-\varpi G'(n))\pmod{\varpi^2}.
$$
Indeed $\bar a^j/a^j=(Na)^{(p-1)/2}$ in $\mathbf F_{p^2}$. At $q$, the two unweighted roots are equal modulo $p$ since $(q/p)=1$. Denote their common residue by $a$, which satisfies $a^2=1$. The base $G_0$ is $(1-aV_q)\theta_\psi\bmod p$, $V_qF(z)=F(qz)$, and its support away from $p$ has $(n/p)=1$. At $n=q^e n'$, $q\nmid n'$, this gives $G_0(n)=a^eG_0(n')$. For $(n/p)=1$, pair the two conjugate ideals of norm $n'$. Their residual $\psi$-coefficients agree and their logarithms sum to $L(n')$. The surviving $q$-factor in the first slot is $\bar{\mathfrak q}^e$. Thus
$$
 G'(n)=J_q(n)G_0(n),\qquad
 J_q(n)=\tfrac12 L(n')+e L(\bar\pi_q)
$$
where $\bar\pi_q$ generates $\bar{\mathfrak q}$. This does not assert the identity at norms of Legendre symbol $-1$.

For $\alpha,\beta\in\{1,D\}$ let $\Xi_{\alpha,\beta}=e_{\rm ord}(d^{-1}G^{[p]}(\alpha z)H(\beta z))$, where the inverse derivative is applied after the first degeneracy, so a coefficient at $\alpha u$ has factor $(\alpha u)^{-1}$. Let $P_{\alpha,\beta}, C_{\alpha,\beta}$ be the constant and first $\varpi$ coefficients. In all computations modulo $p$, $H$ may be replaced by its $p$-depletion because $a_p(H)=0$ and the $p^2$-multiple coefficients have a factor $p^{l-1}$. For all four frames $(-\alpha/\beta|p)=1$. In any coefficient extracted by $U_p$ at positive depth we have $\alpha u+\beta v=0\bmod p$. If either $G_0(u)$ or $G_0(v)$ is present, both norms have the positive Legendre symbol. Therefore the respective summands in $P_{\alpha,\beta},C_{\alpha,\beta}$ are
$$
 B(u,v)=\frac{G_0(u)G_0(v)}{\alpha u},\qquad
 B(u,v)(J_q(u)-J_q(v)).
 \tag{1}
$$
These expressions are for each positive-depth coefficient, prior to the ordinary idempotent limit. In particular $P_{\beta,\alpha}=-P_{\alpha,\beta}$ and $C_{\beta,\alpha}=C_{\alpha,\beta}$. When additionally $q\mid\alpha u+\beta v$, either $q\nmid uv$, in which case $J_q(u)-J_q(v)=\tfrac12 L(\beta/\alpha)$, or $q$ divides both. In the latter case remove one factor $q$ from both $u,v$. The two increments $L(\bar\pi_q)$ cancel and $a^2/q=1\bmod p$. This proves on the actual ordinary projections
$$
 U_q C_{\alpha,\beta}-C_{\alpha,\beta}
 =\tfrac12 L(\beta/\alpha)(U_q-1)P_{\alpha,\beta}.       \tag{2}
$$

For clarity the old-mark phase in the Atkin--Lehner action can be checked before reduction. At level $MDq$, $M=9$, take a common $W=\left(\begin{smallmatrix}q A&B\\ MDq C&q D' \end{smallmatrix}\right)$ of determinant $q$. Conjugating by $V_\alpha=\mathrm{diag}(\alpha,1)$ gives $W^\alpha$. Then $W^\alpha W^{-1}\in\Gamma_0(Mq)$ has bottom right $q A D'-MD BC/\alpha$, equal to $\alpha^{-1}\bmod q$ and $1\bmod M$. Thus the old maps contribute the single factor $\rho(\beta/\alpha)$. At $q$ the two normalized primitive theta forms are exchanged by normalized $W$ since twisting $\psi\rho$ by the inverse of the rational character $\rho\circ N$ gives precisely $\psi\rho^{-c}$, including the exchanged local newvector. The product of the two pseudoscalars equals the square of $W$ on the original slot. Its $q$-character at $-1$ is trivial, as is the fixed tame nebentypus. One may normalize $W$ so the remaining common factors are powers of $q$, all $1\bmod p$. The prime-to-$p$ weight normalization in commuting with $d^{-1}$ is also $1\bmod p$. For the present first coefficient this last assertion follows by realizing $d^{-1}$ on $p$-depleted $q$-expansions in characteristic $p$ as $\theta^{p-2}$ and using equivariance of the Katz operator with prime-to-$p$ isogenies, with the usual determinant weight. The resulting weight differs by a Hasse multiple, whose normalized factor does not change the reductions. Ordinary projection kills a total derivative since $U_p d=p d U_p$. Consequently exchanging the order of the two input forms contributes a minus sign. We obtain
$$
 W P_{\alpha,\beta}=P_{\alpha,\beta},\qquad
 W C_{\alpha,\beta}=-C_{\alpha,\beta}
                  +L(\beta/\alpha)P_{\alpha,\beta}.        \tag{3}
$$
The common scalar normalization of the original two old maps can be retained throughout. The relative phase displayed in (3) uses the slash convention $f|\gamma=\chi(d)f$.

The two genuine traces from the $q$-cyclic marking are $1+U_qW$ and $W+U_q$ at the indicated mod-$p$ weights and normalization, since $q=1\bmod p$. Equations (2) and (3) give for either trace
$$
 \pi_{i,*} C_{\alpha,\beta}
 =\tfrac12 L(\beta/\alpha)(P_{\alpha,\beta}
                              +U_qP_{\alpha,\beta}).       \tag{4}
$$
Write $P_{\alpha,\beta}^{\rm low}$ for the $q$-free ordinary product. Expanding each base input as $(1-aV_q)\theta_\psi$, the four true trace terms are $2P^{\rm low}$, $-2a^2P^{\rm low}$, $-2a^2P^{\rm low}$ and $a^2T_qP^{\rm low}$. For the mixed terms this follows by the projection formula and $T_q\theta_\psi=2a\theta_\psi\bmod p$, also for the depleted primitive after its weight shift since $q=1\bmod p$. The last term is the trace of the second old map in both slots. Thus
$$
 \pi_{i,*} C_{\alpha,\beta}
 =\tfrac12 L(\beta/\alpha)(T_q-2)P^{\rm low}_{\alpha,\beta}
 \pmod p .                                                  \tag{5}
$$
The original mod-$p$ $f$-functional has $T_q=2$. Tracing to its old map does not involve division by a Gram determinant. Equation (5) vanishes for that functional. It cannot be divided by $p$ to recover the next coefficient.

There is a separate constraint on $P^{\rm low}_{D,1}$. Set $B=K+KJ$, $J^2=-D$ and $Jt=\bar t J$, and take the order $R=\mathcal O_K+\mathcal O_K J$. Its reduced discriminant is $3D$, by the two trace blocks. The algebra is ramified precisely at $D$ and at infinity: $D$ is inert to odd order in $-D$, at $3$ the unit $-D$ is a square, and the other primes have no norm obstruction (at $2$ the quadratic extension is unramified). Write $x=b+aJ$ so $\mathrm{nrd}(x)=N b+D N a$. The original ideal sums have factor $1/36$ on element representatives; their actual signs at $\delta$ are $\epsilon_\delta(a)\epsilon_\delta(b)$, extended by zero. Both are retained.

At $p$ choose a unit $j_0\in\mathcal O_{K,p}$ of norm $-D$, so the action is $x(z)=bz+a j_0\bar z$. A primitive $x$ of norm divisible by $p$ has a unique kernel line modulo $p$. For a generator $z$ of this line, $z^{p-1}=-b/(a j_0)$ in $\mathbf F_{p^2}$. Using $2j=p+1$ gives
$$
 \frac{a^jb^j}{Na}=(b/a)^j
       =(-1)^j j_0^j\left(\frac{Nz}{p}\right)\pmod p .     \tag{6}
$$
The overall first degeneracy supplies the additional $1/D$. The sign in (6) is well-defined on the entire line. Left multiplication on $x$ by $\widehat{\mathcal O}_K^\times$ leaves the sign unchanged. At $3$ it multiplies the two $\epsilon_\delta$ factors by the square of one sign, so the full tame Schwartz weight is left invariant as well.

Here fixed tame level, rather than growing $p$-level eigenform congruences, suffices. For each $e\ge1$ express the coefficient of $U_p^e P^{\rm low}$ as a sum over all cyclic order-$p^e$ direct summands $\Lambda\subset(\mathbf Z/p^e)^2$ of the theta series of
$$
 I_\Lambda=\{x\in R:x\Lambda=0\bmod p^e\}
$$
with quadratic form $\mathrm{nrd}(x)/p^e$ and sign of the reduction of $\Lambda$. For a primitive $x$ exactly one summand occurs when $\mathrm{nrd}(x)$ is divisible by $p^e$, by Smith form. If $p\mid x$ and $e=1$, the sum of the quadratic sign over all lines is zero. For $e\ge2$, each admissible line at depth $e-1$ has $p$ lifts on which $x$ already vanishes and the sign is constant. Thus these extra contributions vanish modulo $p$. The $\delta$ characters at the unchanged marked prime, the unit mass and (6) are common to this identity. Locally $I_{\Lambda,p}=M_2(\mathbf Z_p)g_\Lambda$ with $v_p(\det g_\Lambda)=e$, so its scaled norm is a unimodular determinant form times a unit. At all other primes the level and the depths of the finite Schwartz weights have fixed bounds, since dividing the norm by $p^e$ there is multiplication by a unit. These quaternary series lie in weight two at a bounded level prime to $p$. In the similitude version of the theta kernel the additional scalar variable has support $p^{-e}\widehat{\mathbf Z}^{\,\times}$; this is stable under multiplying by norms of the left finite torus units and gives the indicated single rational norm normalization. At $p$, every $I_{\Lambda,p}$ is itself stable under left $M_2(\mathbf Z_p)^\times$.

In Shimizu's correspondence the $f_{389}$-projection of the weight-two quaternion theta kernel has both inputs in the definite transfer of $f_{389}$ (dualizing one). Each of these particular kernels at the left evaluation can be replaced by its full trivial toric integral: the imaginary quadratic class number is one, the left finite unit invariance has just been proved, and the archimedean weight-two definite representation is trivial on the compact torus modulo the real center. The toric integral in the $f_{389}$-representation vanishes by the trivial-character Waldspurger formula and $L(E/K,1)=L(E,1)L(E^{-3},1)=0$. This is independent of the actual right torus sign. The fixed tame weight-two space has an integral prime-to-$p$ Hecke projector onto the entire $f_{389}$ packet outside finitely many $p$, by its characteristic-zero Hecke decomposition. The corresponding residual projection can be compared at weight $p+1$ by multiplying by the Hasse invariant, which commutes modulo $p$ with the away-$p$ Hecke eigenpacket in these weights. This proves vanishing for the full residual $f$-readout of $P^{\rm low}_{D,1}$, including the ordinary projection. The other mixed order follows from antisymmetry. The quadratic genus on the right has discriminant factors $p,-3p$; the known units for those two twists alone give no nonzero left trivial toric period.

For the rational reciprocity law, Bertolini--Seveso--Venerucci, Theorem A, uses $c=(k+l+m-2)/2=k=p+1$. Its factorial is $(c-k)!=1$. The valuations of $\beta_f$, and of either refinement of either CM input, are $p$ and $(h+1)/2$, respectively. Each of the four terms $\beta_f\alpha_{g,*}\alpha_{h,*}/p^c$ has valuation $h>0$, and the two numerator Euler factors are units as well. The common tame level power is a $p$-unit. This controls that explicit scalar. The $q$-level integral modified diagonal has, separately, the $q-1$ normalization of Marannino, Remark 3.18; and the labeled Hodge--Tate weights of the relevant ordinary quotient at the inert prime are $-p,1$. The rational explicit reciprocity equality and the four unit Euler factors do not determine the integral Bloch--Kato logarithm lattice in this quotient. Nor do the calculations (1)--(6) prove vanishing of the original global derivative.

Primary sources: [Marannino, Sections 3.2, 5.1–5.3](https://link.springer.com/article/10.1007/s40687-026-00651-w). [Bertolini–Seveso–Venerucci, Theorem A, pp. 319–320](https://www.uni-muenster.de/FB10/mjm/vol_13/mjm_vol_13_09.pdf). [Yuan–Zhang–Zhang, Chapter II, the local and global Shimizu lift and the Waldspurger formula](https://doi.org/10.1515/9781400845644.28).
