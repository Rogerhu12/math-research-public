# R1082：原反圆分Mellin与全部实际层的Honda整系数

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

接[原Mellin固定序列](R1082-fixed-taylor-original-bdp-mellin.md)及[E137全p幂整除](R1081-cm137-all-power-integral-second-division.md)。这里独立比较真正局部点塔和原测度，对每个j给出全部实际层的等价条件；在E137上回收坏通常Sha⇒原三阶零。未证明原低阶项对无穷p非零。

Let $K=\mathbb Q(\sqrt{-7})$, let every prime of $N$ split in $K$, and fix the actual conductor-one point $x_0$ on $X_0(N)$ with its chosen $\mathfrak N$-orientation. Let $\phi:X_0(N)\to E$ be the rational modular parametrization, normalized by a fixed multiple so that $\phi(x_0)=O$. The cases here are $389{\rm a}1$ and $y^2=x^3-137^2x$. Fix a sufficiently large good supersingular $p$ for $E$, split in $K$, with $a_p(E)=0$. Use the geometric Néron logarithm and the chosen local embedding $K\hookrightarrow\mathbb Q_p$; the normalization $\phi^*\omega=c_\phi f(q)dq/q$ has $c_\phi$ a unit away from a fixed finite set. Put $L_n$ for the local pro-$p$ ring-class layer of conductor $p^{n+1}$ and degree $p^n$. Write $\Delta=\mu_{p-1}$ for the full tame group. Let
$$
 P_n=\operatorname{Tr}_\Delta \phi(x_{p^{n+1}})\ \in\widehat E(L_n)
$$
with the actual compatible descending branch defined below. The reduction is the conductor-one center and maps to $O$. The norm relation gives $\operatorname{Tr}_{n/n-1}P_n=-P_{n-2}$ for $n\ge2$. The full first trace is $(a_p-2)\phi(x_0)=O$, because both horizontal isogenies return to the oriented class-number-one point. The next trace is a multiple of $\phi(x_0)$, hence also zero. This proves $\operatorname{Tr}_{n/0}P_n=0$ for all $n$. At residue characteristic $p$ the canonical quotient preserves the complete transported tame level.

Let $\mathcal W=W(\overline{\mathbb F}_p)$, $\Gamma=\operatorname{Gal}(L_\infty/\mathbb Q_p)$, $\Lambda=\mathbb Z_p[[\Gamma]]$, $X=\gamma-1$ for a topological generator. Normalize $\sigma_b\in\Gamma$ for $b\in\mathbb Z_p^\times$ by the action $\zeta\mapsto\zeta^b$ of inertia after unramified base change, factoring out $\Delta$. One may instead use inverse local reciprocity provided the group variable is inverted in every formula. For the original bounded Serre–Tate transform $B$ on the physical chart, write
$$
 A(\chi)=\int_{\mathbb Z_p^\times}\chi(\sigma_b)\,dB(b).
 \tag{1}
$$
In the convention of the central Taylor comparison, the BDP square root is $c_\phi^{-1}\kappa^{-1}[\sigma_\kappa] A$ with $\kappa=1/\sqrt{-7}$. If local reciprocity is inverse to the convention in (1), apply the group involution. These factors are units. The measure $B$ is the true bounded primitive
$$
 B(t)=G_0(t)+p^{-1}G_2(t^{p^2}),
 \qquad G_i(t)=\int_{x_i}^{x(t)}\phi^*\omega .
$$
The first chart is at $x_0$, and the second canonical quotient is evaluated with the induced Igusa frame. In particular the second summand is constant on each orbit of the top $p$-group at $t=\zeta_{p^{n+1}}^b$, $n\ge1$. Its primitive twisted sum is zero, with the denominator retained. These definitions use the original amplitude, including all tame residues, and the unit-axis Mellin variable. They follow either from the fixed Taylor comparison or directly from Katz, *Serre–Tate local moduli*, Theorem 2.1 and (3.7.2), and Castella–Hsieh, *Heegner cycles and $p$-adic $L$-functions*, §3.1, (3.8), Definition 3.7. https://web.math.princeton.edu/~nmk/old/serretatelocmod.pdf and https://arxiv.org/pdf/1505.08165

## The two actual towers and their common generator in the residue disk

Let $\lambda$ generate $\mathfrak p$ with $v_p(\lambda)=1$, and put $\rho=\lambda/\bar\lambda=p u$, $u\in\mathbb Z_p^\times$. Since $h_K=1$, the ring-class quotient at $p$ is the ratio $(a,b)\mapsto a/b$ of the two split unit axes, modulo the appropriate principal congruence; $\{\pm1\}$ is diagonal. In particular the local pro-$p$ inertia maps onto $\Gamma$. In the full idelic description the principal idele $\lambda$ has components $\lambda,\bar\lambda$ at these two places, and units elsewhere. The diagonal unit $\bar\lambda$ is in the kernel. Thus local $\rho$ is in the universal norm group of the pro-$p$ tower. Write $u=\omega(u)\langle u\rangle$. The full local extension $k_\infty=L_\infty(\mu_p)$ of Iovita–Pollack has norm generator of valuation one
$$
 \pi=\rho/\omega(u)=p\langle u\rangle .
 \tag{2}
$$
Indeed $\rho/\omega(u)$ remains in the pro-$p$ norm kernel and belongs to the cyclotomic tame norm kernel, and the norms on units into $\Gamma\times\Delta$ have trivial joint kernel. This also explains why the actual tame global ring-class field need not be identified with $L_\infty(\mu_p)$: their tame traces below are done on their own fields, and are compared over the completed maximal unramified extension.

On the marked conductor-one curve the branch quotient by the connected $p$-kernel specializes to multiplication by $\lambda$, followed by the fixed principal identification. This endomorphism preserves the full $\Gamma_0(N)$ subgroup since that subgroup is $\mathcal O_K$-stable and prime to $\lambda$. The Katz lifting equation for source and target ST pairings is $q_B(\lambda_{\rm et}P,Q^\vee)=q_A(P,\bar\lambda_{\rm et}Q^\vee)$. Here the étale scalars of $\lambda,\bar\lambda$ are respectively $\bar\lambda,\lambda$, giving the self-chart up map $t_B=t_A^\rho$. Fix primitive $\zeta_{p^m}$ compatible under $p$th powers. Then $t_m=\zeta_{p^m}^{u^{-m}}$ gives the chosen genuine compatible conductor-$p^m$ path: the canonical quotient of level $m$ has coordinate $t_{m-1}$. Indeed the endomorphisms lifting to an ordinary ST deformation of parameter of exact order $p^m$ are precisely those whose two coordinates are equal modulo $p^m$. All primitive deformations comprise the complete ring-class orbit, and the true top $p$ reverse images are all included. A fixed change of coherent initial labeling multiplies the full formula by one group element.

Iovita and Pollack, *Iwasawa theory of elliptic curves at supersingular primes over $\mathbb Z_p$-extensions of number fields*, §4.1, Lemma 4.1, §4.2 Theorem 4.5, Lemma 4.6, Propositions 4.9 and 4.11, and the construction in the proof of Theorem 4.5, apply to this possibly noncyclotomic $L_\infty/\mathbb Q_p$. https://math.bu.edu/people/rpollack/Papers/Iwasawa_theory_of_elliptic_curves_at_ss_primes_over_number_fields.pdf

Take their good lift $f_\pi$ and height-one group $F_{f_\pi}$. By Lemma 4.1 its special fiber is the multiplicative formal group in the displayed coordinate. Height-one Lubin–Tate deformation theory over the complete unramified ring gives an integral formal isomorphism $\iota:\widehat{\mathbb G}_m\longrightarrow F_{f_\pi}$ over $\mathcal W$, intertwining the $\mathbb Z_p$ actions, with $\iota'(0)$ a unit. One can take one reducing to the identity, since the height-one universal deformation ring of a fixed framed group is $\mathcal W$ with no parameters. More generally its reduction is $(1+U)^d-1$ for some $d\in\mathbb Z_p^\times$, by the endomorphism ring of the multiplicative formal group. Put
$$
 e_m=\iota\!\left(\zeta_{p^m}^{\langle u\rangle^{-m}}-1\right).
$$
These are actual primitive $\pi^m$-division points, in $k_m$, and $f_\pi(e_m)=e_{m-1}$ because $[\pi]$ on the multiplicative source has exponent $p\langle u\rangle$. The root entering $e_m$ divided in exponent by the root entering $t_m$ differs by the Teichmüller multiplier $\omega(u)^m$. It gives exactly the same full tame twisted sum for every character of $\Gamma$. There is no principal-unit phase growing with $m$.

The Honda coordinates of Iovita–Pollack give one sequence $d_n\in\widehat E(L_n)$ with
$$
 d_n=\operatorname{Tr}_{k_{n+1}/L_n}c_{n+1},\qquad
 \log_E c_m=C\left\{\frac p{p+1}
       +e_m-\frac {e_{m-2}}p+\frac {e_{m-4}}{p^2}-\cdots\right\},
 \tag{3}
$$
where $e_j=0$ for $j\le0$ and $C\in\mathbb Z_p^\times$ is the linear coefficient of the fixed integral Honda coordinate isomorphism for the chosen Néron logarithm. Theorem 4.5 gives $\operatorname{Tr}_{n/n-1}d_n=-d_{n-2}$, $\operatorname{Tr}_{1/0}d_1=c\,d_0$ with $c\in\mathbb Z_p^\times$, and $\widehat E(L_n)=\mathbb Z_p[\Gamma_n]d_n+\mathbb Z_p[\Gamma_n]d_{n-1}$; $d_0$ generates $\widehat E(\mathbb Q_p)$. The torsion-freeness and logarithmic injectivity used below are Lemma 4.6 and Corollary 4.7.

## Integral coefficients on the two parities

For $\epsilon\in\{0,1\}$, $n\equiv\epsilon\bmod2$, put
$$
 U_n(X)=X\prod_{\substack{1\le i\le n\\i\equiv\epsilon\bmod2}}
                    \Phi_{p^i}(1+X).
 \tag{4}
$$
In the rational group representation $\widehat E(L_n)\otimes\mathbb Q_p\simeq L_n$, the support of $d_n$ is precisely the trivial constituent and the primitive levels of parity $n$. The recursion kills all other components: at $n=1$ only trivial and level one can occur, and for $n\ge2$ the projection onto level $n-1$ is zero. All indicated components are nonzero by recursion, the unit base trace, and Proposition 4.9 at the top. Equivalently the top survives by generation since $d_{n-1}$ cannot supply it. Each constituent occurs once by the normal basis theorem.

The intersection of this rational parity space with the full integral group is exactly $\Lambda d_n$. Indeed write an integral element as $g d_n+h d_{n-1}$ using Theorem 4.5. The opposite-parity term then belongs rationally to the trivial component; as an integral invariant formal point it belongs to $\widehat E(\mathbb Q_p)=\mathbb Z_p d_0$. By repeated trace and the unit base trace, $d_0\in\Lambda d_n$. Formula (4) is exactly the annihilator of $d_n$ in $\Lambda$; monic division, or the finite free group-ring quotient, recovers the integral assertion from this rational square-free polynomial.

More generally any sequence $V_n\in\widehat E(L_n)$ with $\operatorname{Tr}_{n/n-1}V_n=-V_{n-2}$ has only the allowed parity components. For either parity, $V_n=v_n d_n$ with $v_n$ unique modulo $U_n$. Tracing through one step gives $v_n\equiv v_{n-2}\pmod{U_{n-2}}$. The two nested families of compact coefficient cosets in $\Lambda$ therefore give unique $v_0^{\rm par},v_1^{\rm par}\in\Lambda$. Uniqueness follows since a nonzero series over the DVR $\mathbb Z_p$ has only finitely many torsion zeros by Weierstrass preparation. In particular write $P_n=v_\epsilon d_n$. This step has no Selmer hypothesis.

## The actual multiplicative Fourier transform at primitive characters

Let $H\in\mathcal W[[\Gamma]]$ be the push-forward under $b\mapsto\sigma_b$ of the restriction to $\mathbb Z_p^\times$ of the additive Amice measure of $\iota(t-1)$. Since $\iota(t-1)\bmod p=t^d-1$, the reduced measure is $\delta_d-\delta_0$, and the reduced unit-axis push-forward has augmentation $1$. Hence $H$ is an Iwasawa unit. This uses the bounded integral isomorphism and the full tame sum. A primitive projection of the logarithm alone does not supply its normalization.

For a primitive character $\chi$ of $\Gamma$ of order $p^n$, $n\ge1$, inflate $\chi$ to $(\mathbb Z/p^{n+1})^\times$. Its multiplicative conductor is exactly $p^{n+1}$. For any integral additive Amice transform $F$ and primitive $\zeta=\zeta_{p^{n+1}}$ one has
$$
 \sum_{b\ \mathrm{unit}\bmod p^{n+1}}\chi(b)^{-1} F(\zeta^{vb})
 =\chi(v)\tau(\chi^{-1})
       \int_{\mathbb Z_p^\times}\chi(x)\,dF(x),
 \quad \tau(\chi^{-1})=\sum_b\chi(b)^{-1}\zeta^b
 \tag{5}
$$
for every unit $v$. This follows first on Dirac measures, including the zero sum for $p\mid x$ by primitivity, then by finite evaluation. The Gauss factor is nonzero and is the same on the two sides below.

Expand the primitive $\chi^{-1}$-weighted orbit of $\log_E P_n$ over the full units via its actual $\Delta$ trace. By (5), it equals $\chi(u^{-(n+1)})\tau(\chi^{-1}) A(\chi)$: the term $p^{-1}G_2(t^{p^2})$ in $B$ drops precisely at this primitive character. Do the same with (3). Its constant and every lower $e_{m-2j}$ vanish by primitivity, independently of their denominators. Its primitive orbit equals $C\chi(\langle u\rangle^{-(n+1)})\tau(\chi^{-1})H(\chi)$. The two displayed rotations agree since $\chi$ is tame-trivial. Since $P_n=v_\epsilon d_n$, applying $\sum\chi^{-1}(b)\sigma_b$ gives $v_\epsilon(\chi)$ times the second orbit. Thus
$$
 A(\chi)=C\,v_\epsilon(\chi)\,H(\chi).
$$
Both sides are values of bounded series over the complete discrete valuation ring $\mathcal W$. For each parity there are infinitely many distinct such characters. Weierstrass preparation gives the full equalities
$$
 A=C H v_0^{\rm par}=C H v_1^{\rm par}\qquad\text{in }\mathcal W[[\Gamma]].
 \tag{6}
$$
In particular the two integral signed coefficients agree over $\mathbb Z_p$, and the common factor $CH$ is a unit, for the stated choice of compatible descending points. The same formula under a global relabeling has the corresponding group-unit correction.

## The local divisibility test and its global application

For each integer $j\ge1$, (6) and faithful flatness over $\mathbb Z_p$ give
$$
 \operatorname{ord}_X A\ge j
 \quad\Longleftrightarrow\quad
 P_n\in X^{j-1}\ker\!\big(\operatorname{Tr}_{n/0}:\widehat E(L_n)\to
 \widehat E(\mathbb Q_p)\big)\quad\text{for every }n .
 \tag{7}
$$
The forward implication follows by taking $X$ times the remaining coefficient of $d_n$ as a trace-zero preimage. Conversely $X^{j-1}$ is injective on the trace-zero subspace in characteristic zero when $j>1$, hence on its integral subgroup. The witnessing points $Q_n$ are unique there, are supported on the same parity, and have $\operatorname{Tr}_{n/n-1}Q_n=-Q_{n-2}$ by uniqueness. When $j=1$ take $Q_n=P_n$. Their coefficient $q_\epsilon$ exists integrally by (4), and $q_\epsilon(0)=0$ since $\operatorname{Tr}_{n/0}d_n$ is nonzero in the torsion-free base. Consequently $X^j\mid v_\epsilon$. This proves both directions in the actual local group, with no global Mordell–Weil converse assumed.

For the fixed CM target $E_{137}$ and $p\equiv3\bmod4$ split in $K$, the full toric finite–singular argument at level $m=p^a$ supplies $P_a\in X^2\ker N$ in the global completed Mordell–Weil lattice under infinite usual $\operatorname{Sha}(E/\mathbb Q)[p^\infty]$. The compatible local maps carry these points and norms into (7) since $\#E(\mathbb F_p)=p+1$. Hence $X^3\mid A$ under that hypothesis. This implication uses the all-level physical finite–singular input, not an extrapolation from conductor $p^2$. Formula (7) is also an exact finite-layer test for failure of third-order vanishing: some single actual layer violating this divisibility suffices. The argument provides no unconditional infinite-prime nonvanishing of the two low coefficients.

## Normalization check and the meaning of the two coefficients

The root read Iovita–Pollack §4.1 and Theorem 4.5, Lemma 4.6, Propositions 4.9 and 4.11 in the [authors' paper](https://rpollack9974.github.io/web/Papers/Iwasawa_theory_of_elliptic_curves_at_ss_primes_over_number_fields.pdf). Their actual Honda logarithm has leading primitive term \(+e_m\) at every level. Powers of \(-p\) occur when taking traces down to the bottom; they are not additional primitive-character normalizations.

The coefficients \(v_0^{\rm par},v_1^{\rm par}\) in (6) multiply the actual generators \(d_n\) satisfying \(\operatorname{Tr}d_n=-d_{n-2}\). They are not the two Coleman maps or two differently normalized signed \(p\)-adic \(L\)-functions. Thus (6) asserts equality of these two direct point coefficients in this precise normalization.

At level \(m=n+1\), the physical coordinate rotation is \(u^{-m}\), while the Lubin–Tate rotation is \(\langle u\rangle^{-m}\). Their quotient is a Teichmüller element. The full tame trace makes every primitive character under discussion trivial on that quotient. Both sides of the comparison consequently have the same nonzero Gauss sum, the same fixed Honda scalar \(C\) and the same unit \(H\). This checks the full-level identity rather than just its value on a selected tame line.

For the reverse direction in (7), the norm-zero preimages are unique because \(X\) is invertible on every nontrivial rational constituent and the norm-zero subspace contains no invariant constituent. Their actual trace recursion then follows before passing to the coefficient limit. This uniqueness, not an assumed compatibility of arbitrary choices, is what makes the all-layer criterion exact.
