# R2511 — A single exterior prime reads the height-normalized original ordinary derivative with an effective precision budget

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-single-exterior-prime-reads-the-height-normalized-original-ordinary-derivative-with-an-effective-precision-budget.md)。以下保留全部证明正文。

# A single exterior prime reads the height-normalized original ordinary derivative with an effective precision budget

Use $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, the marked ordinary place $\mathfrak p\mid r$ of the strongly split old field $F$, and $r=\alpha\rho$ with $\alpha$ connected. Let $J,\Gamma,L$ be the [fixed semiabelian realization](../notes/2026-12-12-a-fixed-semiabelian-point-for-the-original-ordinary-mixed-cm-height-and-an-effective-uniform-valuation-bound.md) of the true ordinary mixed height. The CM action on $J$ is the one in that construction. Fix the actual physical numerator and reference and put
$$
 D_r=I_C'(0)/I_V(0),\qquad
 s_r=L(\log_r\Gamma)/\log_r(1+r),\qquad
                            U_r=D_r/s_r.                              \tag{1}
$$
These are quantities in their common marked normalization. The second denominator in (1) is nonzero for every sufficiently large strong study prime. Then $U_r\in\mathbf Z_r$ and
$$
                 2v_r(U_r)=\log_r|\Sha(A/\mathbf Q)[r^\infty]|,       \tag{2}
$$
with $v_r(0)=\infty$. For every desired precision $n\ge1$, a single absolute degree-one exterior prime reads $U_r\bmod r^n$ by finite-field Kummer on $E_1:y^2=x^3+1$ and $J$. The Frobenius prescription requires no evaluations of either the numerator or the mixed point. Its precision may be set before knowing the primary or either valuation.

In detail let $N\ge1$. At a single oriented rational prime $q$ of good reduction, the entire conductorial orbit required by the exterior first-order reading is rational over $\mathbf F_q$. In the cyclic group $E_1(\mathbf F_q)/[\alpha^N]$ its two true point sums $P_{C,1},P_{V,0}$ satisfy
$$
             P_{V,0}\text{ generates},\qquad P_{C,1}=[D_r]P_{V,0}.   \tag{3}
$$
In $J(\mathbf F_q)/[\rho^N]$ there is an element of order $r^N$, the reduction of the explicit torus point $T_r=(1,1+r)$ in the two fiber coordinates at zero. The reduction of $\Gamma$ satisfies
$$
                                \bar\Gamma=[s_r]\bar T_r.             \tag{4}
$$
The full second group is allowed rank three; the equality is in the group and its cyclic subgroup on the right has the stated order. Thus both residues modulo $r^N$ in (1) are read without comparing torsion bases between two different algebraic groups.

Any $N\ge n+v_r(s_r)$ is enough to divide the two readings and recover $U_r\bmod r^n$. For example one can use
$$
                  N=n+\left\lceil C r^{12}(1+\log r)^7\right\rceil   \tag{5}
$$
with the effective fixed constant of the mixed-height theorem increased if necessary. For this chosen $N$, one can take
$$
 \log q\ll_F \varphi(r^{N+1})^2 r^{2N}\big((N+2)\log r+\log(r+1)\big). \tag{6}
$$
Any finite list of study primes with individually chosen precisions can use the same $q$.

## The local character on the upper triangular torsion field

Choose common local bases over $\mathfrak p$ solely for this proof. On the $\rho$ component of the split torus $\mathbf G_m^2$ the functional $L(t_1,t_2)=t_2-\omega t_1$ in additive Lie coordinates identifies the toric completion with the principal units with unit index. The local compact $\rho$ component of $J$ at $\mathfrak p$ consists exactly of that torus completion by nonanomaly, with no residual $r$-torsion. Moreover $L(\log_r T_r)=\log_r(1+r)$. It follows directly from local Kummer functoriality that the class of $\Gamma$ in $H^1(\mathbf Q_r,T_\rho J)$ is $s_r$ times the Kummer class of $T_r$. The latter is induced from the toric line, where its local class, up to a unit basis, is that of $1+r$. This argument uses the actual local compact completion; the global point need not be toric.

Over $F$, the isomorphism from $A$ to $E_1$ identifies their CM Tate characters. The exact coefficient sequence is
$$
         0\longrightarrow\mathbf Z_r(1)\longrightarrow T_\rho J
              \longrightarrow (T_\rho E_1)^2\longrightarrow0 .        \tag{7}
$$
The toric generator is fixed in the conjugate CM idempotent over $\mathbf Z_r$; its Galois action is the cyclotomic character $\chi$. On the local closed commutator $H_v=[G_{\mathbf Q_r},G_{\mathbf Q_r}]^{\rm cl}$ the upper right entries of (7) are genuine homomorphisms into two copies of $\operatorname{Hom}(T_\rho E_1,\mathbf Z_r(1))$. This follows by using any integral splitting as modules and multiplying the triangular matrices with diagonal one. Under conjugation of the inputs their common character is $\chi/\Psi_\rho=\Psi_\alpha$. The equality uses the determinant Weil pairing. It gives the exact conjugation law, also for a group element with nontrivial upper right entry of its own.

Take the local commutator $h$ of the [exterior derivative construction](../notes/2026-12-12-one-exterior-prime-reads-the-genuine-ordinary-central-derivative-to-every-prescribed-precision.md) and its sum of all tame conjugates $h_z$ as in [the optimal inert construction, equation (4)](../notes/2026-12-12-optimal-inert-brandt-pairs-read-the-genuine-ordinary-central-derivative-at-every-finite-precision.md). On the angular dual-number representation with coefficient $\Psi_\rho(1-\ell(\vartheta)\epsilon)$ it gives a unit in the reference constant term and the numerator is $\epsilon D_r$ times the reference. Here $\vartheta=\Psi_\alpha/\Psi_\rho$ and $\ell(b)=\log(b^{r-1})/\log(1+r)$. On the two upper entries of (7) it gives zero because $\Psi_\alpha$ has tame weight one. On the Kummer class of $1+r$ it gives zero for the same reason with $\chi$. These calculations use homomorphisms on $H_v$; actual products of conjugates realize the sums. Thus $h_z$ fixes all torsion in (7).

For the other local element the Kummer class of $1+r$ is primitive on $H_v$. Modulo $r$ the unit is not an $r$th power in $\mathbf Q_r^\times$ by the logarithm on the principal units. Inflation from $G_{\mathbf Q_r}^{\rm ab}$ has zero $H^1$ with coefficients $\mu_r$ since a central tame element acts by a scalar different from one. Restriction to $H_v$ therefore detects this nonzero class. Choose $h'$ there giving nonzero reduction. This choice can use the Kummer extension of the stated elementary rational unit and needs no semiabelian or theta coordinates.

Lift a tame inertia element $\sigma$ with $\chi(\sigma)=w$ a primitive Teichmüller unit. On $H_v$ at precision $N$, apply the weight-one projector without its unit denominator, namely take the product of $\sigma^ih'\sigma^{-i}$ raised to integer lifts of $w^{-i}\bmod r^N$ for $0\le i<r-1$. Call the result $h_1$. The two angular classes vanish on $h_1$ because $\sigma$ acts trivially on the full angular coefficients, whereas the multiplicative Kummer reading remains a unit. Next choose a Frobenius lift $g$ and an integer $j\equiv\Psi_\alpha(g)\bmod r^N$. Put $h_t=g h_1g^{-1}h_1^{-j}$. This eliminates both upper entries of (7) to full precision by their exact character. On the multiplicative Kummer class it acts by the factor
$$
          \chi(g)-\Psi_\alpha(g)=\Psi_\alpha(g)(\Psi_\rho(g)-1)
                               \quad\bmod r^N .
$$
It is a unit because the unramified residual $\rho$-character is nontrivial at $\mathfrak p$. The angular classes continue to vanish on $h_t$. The product $h_z h_t$ now fixes the full torsion in (7) through level $N$, as well as all abelian coefficient and orbit fields over $F$, and has the two desired local readings. On this product all the coefficient actions are trivial, so local cohomology equalities become literal evaluation equalities; changing cocycle representatives has no effect.

## The ray class and its one exterior reduction

Take
$$
                 B=F(E_1[r^{N+1}],\,J[\rho^N]).
$$
This contains the field of the orbit of conductor $r^{N+1}$ and the full finite angular coefficient field. Over $F(E_1[r^{N+1}])$ the extension in (7) acts by at most $r^{2N}$ upper translations. Thus $[B:F]\le\varphi(r^{N+1})^2r^{2N}$. Its ramification is confined to the study prime over the fixed good-reduction field: the elliptic base has everywhere good reduction there and the Poincaré extensions of its integral dual points extend the torus extension to a semiabelian scheme. Locally away from the study prime the finite torsion on that scheme is étale.

Over $B$ the two angular cocycles and the Kummer classes of $\Gamma,T_r$ are homomorphisms to finite abelian groups of exponent dividing $r^N$. Their extensions are abelian there. The angular classes are unramified away from $r$ by the point-tower construction, and $\Gamma$ is everywhere locally compact. Its finite division torsor over each good semiabelian scheme away from $r$ is étale. For $T_r$ the extra ramification is supported at rational divisors of $r+1$, because its only nonconstant torus coordinate is $1+r$. At such a place away from $r$ the extension is at most tamely ramified. Consequently all the translations lie in the ray extension of modulus
$$
              r^{N+1}\operatorname{rad}(r+1)\,\mathcal O_B.            \tag{8}
$$
At a place of $B$ above $r$, every $1+r^{N+1}z$ is an $r^N$th power by taking its logarithm, dividing by $r^N$, and exponentiating. This proves the conductor bound there, even with arbitrary absolute ramification.

Choose the marked place of $B$ and the image of $h_z h_t$ in its local abelianization, with identity components at every other place. Its ray Artin image specifies a class before consulting any value of $\Gamma,C$ or $V$. Choose an absolute degree-one prime of $B$ in this class. Every such degree-one place is automatically away from the primes of (8) and the fixed old exceptions for large $r$. Indeed $B$ contains $\mu_{r^{N+1}}$, so any rational prime $q\ne r$ of absolute degree one there is $1\bmod r^{N+1}$ and exceeds $r+1$. At each place above $r$ the opposite elliptic Tate character is unramified and its residual Frobenius has order greater than one by nonanomaly. The elliptic torsion field in $B$ therefore has residue degree greater than one at every such place. This excludes $q=r$ itself.

At the oriented reduction $\mathbf F_q$, the angular coordinates are the actual stabilized finite sums of the exterior derivative construction, giving (3). On $J$ use the finite-field Kummer exact sequence. All $\rho^N$-torsion is rational at this place and Lang's theorem kills $H^1(\mathbf F_q,J)$. Arithmetic Frobenius evaluation therefore identifies the quotient with $J[\rho^N]$, and agrees with restriction of the two global point Kummer classes. Formula (7) and the chosen element put the two finite translations on the torus line with the second reading primitive as specified in (4). In particular the unit denominators in the two finite cyclic comparisons refer to genuine geometric points.

We give the size bound, including exclusion of primes in the modulus. For the fields of the elliptic torsion, of the upper translations in (7), and of the final point translations, the relevant character conductors at the study prime divide $r^{N+2}$ at their respective bases. In the first layer this follows from ordinary inertia on the two Tate lines modulo $r^{N+1}$ and everywhere good reduction over $F$. In the relative abelian translation layers use the principal-unit calculation preceding (8). Conductor-discriminant therefore gives $\log\operatorname{rd}(B)\ll_F(N+2)\log r$.

Apply [Thorner and Zaman, (1.3) and Theorem 1.1](https://arxiv.org/pdf/1604.01750) to the abelian ray extension over $B$. The character conductors are bounded by the modulus (8), $\log[B:\mathbf Q]\ll_F(N+2)\log r$, and $\sum_{\ell\mid r+1}\log\ell\le\log(r+1)$. This proves (6) for the absolute degree-one prime. For a simultaneous finite list take the compositum of the $B$'s. Away from its own study prime, each of these **coefficient fields** is unramified over $F$, so each selected local commutator fixes all the other coefficient fields. The point translations at another study prime can be tamely ramified there if that prime divides the other rational principal-unit reference. In taking the combined idèle, raise each local element for a study prime $r$ to an integer power equal to one modulo $r^{N_r}$ and zero modulo every other translation exponent. The coefficient fields remain fixed, so this kills all the unwanted translation contributions and preserves (3)–(4) at $r$. Chebotarev gives the common exterior degree-one prime, without any disjointness assumption on the coefficient fields.

## Exact truncated primary lengths

The comparison (1) of the fixed semiabelian point gives $s_r=-8\delta m_0^2 b_{\mathfrak p}([\delta]P,Q)/\log_r(1+r)$. Thus $v_r(s_r)=v_r(b_{\mathfrak p}([\delta]P,Q))-1$. The ordinary first-coefficient theorem gives $v_r(D_r)=t_r/2+v_r(s_r)$ in the finite case and $D_r=0$ in the infinite case. This proves integrality and (2). No sign or period choice for a different adelic coefficient is needed to define the actual quotient (1).

Read (3) and (4) at $N$ as in (5). The nonzero reference $s_r$ has valuation at most $N-n$. Dividing both residues by this common power of $r$ and inverting the remaining unit gives $U_r\bmod r^n$. Thus if the result has valuation $j<n$ the whole usual primary has order $r^{2j}$, and if it vanishes the length is at least $2n$, allowing infinity. The amount of working precision before this test has an effective bound regardless of the primary. The formula provides no lower bound for the number of distinct study primes with a nonzero output.