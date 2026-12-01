# One complete supersingular critical value bounds the full usual Selmer group at every prescribed integral depth

**已证明。** 原 $E_{137}$ 在每个充分大的惰素数 $p$、每个 $B\ge1$ 上，都有一个具名的原始临界值，归一后估价至少为 $\log_p|\operatorname{Sel}_{p^B}(E_{137}/\mathbf Q)|$。相对秩二的代价恰可写成原 $\Sha[p^B]$ 的全阶下界。证明的整输入是每条真实局部列在第一分点公式中都与算术行模 $p^B$ 相同。特别在权 $p^2$，估价三也足以得原整个通常 $\Sha[p^\infty]=0$。无穷素数门仍开着。

Use $q=p^2$, $N=q-1$, $B=a+1$, $m=p^a$ with $a\ge0$, and $k=1+Nm$. Keep the full marked odd unit $g$, original differential, strict coordinate and local/global modules of [the arithmetic-point formula](R1082-the-genuine-arithmetic-point-taylor-expansion-of-the-complete-supersingular-elliptic-unit-on-its-first-division-disk.md). With $h_k=[z^{k-1}]d\log g/dz$, set
$$
 A_m(g)=\frac{p^{m-1}h_k}{\binom{qm-1}{m-1}}.
$$
The result is
$$
 v_p A_m(g)\ \ge\ \log_p |\operatorname{Sel}_{p^B}(E/\mathbf Q)|
     = 2B+\log_p |\Sha(E/\mathbf Q)[p^B]|.                         \tag{1}
$$
The asserted valuation is finite: the exact smoothed Hecke formula for $h_k$ has nonzero smoothing factor and a nonzero absolutely convergent Euler product at these $k$. Its binomial divisor is a $p$-unit; this is also true when $m=1$.

### Congruence of the whole local rows

For every actual local norm-coherent column $u$ on the $\omega$ branch we have
$$
 A_m(u)\equiv (p+1)a_1(u)\pmod {p^B}.                            \tag{2}
$$
Here $a_1(u)$ is the arithmetic weight-one Coates--Wiles row. In the notation of the linked first-division proof, $F_u(1)=(p+1)a_1(u)$, $V(0)=V(1)=1$, and
$$
 b_j(m)=[s^j]F_u(s)V(s)^{-1-Nm},\qquad
 P_{j-1}(m)=\prod_{1\le h<j}\frac{1-m/h}{1-qm/h}.
$$
The nonconstant coefficients of $V$ in degree $j$ have valuation at least $(j+1)/2$. The same is true of its displayed negative integral power, by the binomial series with integral binomial coefficients: each product contributing to degree $j$ has valuation at least $(j+1)/2$. The coefficients of $F_u$ in degree $j$ are in $p^j\mathcal O$. Hence $v_p b_j(m)\ge\lceil(j+1)/2\rceil$ for $j\ge1$, uniformly across positive integral $m$. The exact coefficient identity for $p A_m$ in the first-division proof also holds for $m=1$: the same binomial comparison then has only $q b_0+b_1$. Subtract the *complete endpoint sum at the same $m$*. Since $b_0=a_1$ and $\sum_{j\ge0}b_j(m)=F_u(1)$, this gives
$$
 p\{A_m(u)-(p+1)a_1(u)\}
 =\sum_{2\le j\le m}b_j(m)(P_{j-1}(m)-1)-\sum_{j>m}b_j(m).
$$
For $2\le j\le m$, every multiplicative factor in $P_{j-1}$ is $1$ modulo $p^{a-\lfloor\log_p(j-1)\rfloor}$. This follows by subtracting $1$ in each factor and observing that both $m/h$ and $qm/h$ have positive valuation. For $p\ge7$ and $j\ge2$,
$$
 \lceil(j+1)/2\rceil\ge 2+\lfloor\log_p(j-1)\rfloor.
$$
For log floor zero use $j\ge2$; for floor $t\ge1$ use $j\ge p^t+1$ and $p^t\ge2t+2$. For $j>m$ the same coefficient bound is at least $a+2$, including $m=1$. Each term of the last identity thus belongs to $p^{a+2}\mathcal O$. This proves (2) and integrality of the full row. Projection and extension on the scalar factor preserve this linear congruence.

### Integral comparison with the original usual group

Take the two-term free global complex of the $\omega$ branch, with its $t$ by $t+1$ matrix $D$ and its actual chain localization $U$ to the rank-two free local unit module. The signed maximal-minor vector of $D$ equals the physical global unit vector up to a common Iwasawa unit, by the [integral determinant and original Kummer comparison](R1082-one-highest-critical-value-bounds-the-whole-residual-selmer-group-at-a-supersingular-gaussian-prime.md) and its scalar conjugation to this branch. Thus at the character $\theta^k$, $\theta=\psi$, append to $D(\theta^k)$ the actual localized numerical row $A_m U(\theta^k)$, taking the two coordinates of $A_m$ on the same fixed local free basis. Expansion by the last row gives $A_m(g)$ up to a $p$-adic unit. Denote this square matrix by $M_k$. At $\theta$, append to $D(\theta)$ the row $(p+1)a_1 U(\theta)$ and denote the matrix by $M_1$.

For each principal-unit Galois generator $\gamma$, $\theta(\gamma)\in1+p\mathcal O$ and $\theta(\gamma)^{Np^a}\equiv1\bmod p^{a+1}$. The tame character is unchanged since $N\mid k-1$. All entries of $D$ and $U$ at the two characters therefore agree modulo $p^B$. Together with (2) this proves $M_k\equiv M_1\bmod p^B$ on the entire global and local complexes.

Write $R_B=\mathcal O/p^B$. The kernel of $M_1$ over $R_B$ is the full usual Selmer group over $I=\mathbf Q(i)$ with the weight-one dual CM coefficient reduced modulo $p^B$. Indeed the global two-term complex computes the actual cohomology after derived base change and has no degree zero. At the unique $p$-adic place, the integral row $a_1$ is onto with kernel the weight-one elliptic Kummer lattice. For completeness, the primitivity is established on an actual norm-coherent local unit: in the strict coordinate choose $\beta^N=1+p$, $\beta\equiv1\pmod p$. Then $[-p]\beta=\beta$, the Coleman series $\beta-w$ is norm-fixed, and $a_1=-1/\beta$ is a unit. The nonzero reciprocity comparison identifies the kernel; this unit computes its integral saturation directly. The weight-one comparison used here is Jonathan Dee, *Selmer Groups of Hecke Characters and Chow Groups of Self Products of CM Elliptic Curves* (1999), Propositions 4.1.2, 4.1.4 and Theorem 4.2.2 ([original paper](https://arxiv.org/pdf/math/9901155)), at weight one. Reduction of integral cohomology is all local $H^1$ because local $H^2$ vanishes by duality and absence of residual dual invariants. The local Kummer exact sequence identifies the image of that lattice modulo $p^B$ with $E(I_p)/p^BE(I_p)$ in the relevant CM realization. Equivalently, local points have a finitely generated $p$-adic completion and reduce onto that point quotient. Surjectivity of the row gives exactly this kernel after reduction, at every $B$. At the bad places the full residual $H^1$ is zero by nontrivial inertia on both the representation and its dual, as in the cited comparison. Induction in $B$ gives the same vanishing with $R_B$ coefficients. At good places outside $p$ the global unramified condition is precisely the usual Kummer condition. The factor $p+1$ is a unit.

The weight-one coefficient $\chi_{\rm cyc}\psi^{-1}=\bar\psi$ gives the underlying elliptic Tate module over $I$ after scalar conjugation, preserving these point conditions. For odd $p$, restriction identifies the invariants of the complete Selmer group over $I$ with $\operatorname{Sel}_{p^B}(E/\mathbf Q)$, including the local conditions by restriction and norm. Complex conjugation gives plus and minus summands on the underlying abelian group, and $[i]$ interchanges them isomorphically. Since the residue field of $\mathcal O$ has size $p^2$, we get
$$
 \operatorname{length}_{\mathcal O}\ker(M_1\bmod p^B)
       = \log_p |\operatorname{Sel}_{p^B}(E/\mathbf Q)|.
$$
A Smith entry of $M_k$ of valuation $v$ contributes $\min(v,B)$ to the length of its kernel modulo $p^B$ and $v$ to its determinant valuation. The matrix congruence proves the inequality in (1). The equality there follows from the rational Kummer sequence, exact rank two and absence of rational $p$-torsion.

In particular for some $B$ at a given $p$, $v_p A_{p^{B-1}}(g)<4B$ proves finiteness of the whole usual $\Sha[p^\infty]$. Indeed the usual corank is even by the $p$-parity theorem and the root number $+1$ (also following by parity at 2 from the known exact rank and trivial 2-primary part). If the divisible part of $\Sha[p^\infty]$ is positive its corank is therefore at least two and $\log_p|\Sha[p^B]|\ge2B$. Here cofiniteness makes corank zero equivalent to finiteness. Moreover $v_p A_{p^{B-1}}(g)\le2B+1$ forces $\Sha[p^\infty]=0$: when the divisible part is zero, the finite usual $p$-group has perfect alternating Cassels--Tate pairing, so a nonzero group already contributes at least two dimensions at level $p$. In particular the single original weight $p^2$ has $A_1(g)=h_{p^2}$ and both valuations two and three prove full vanishing. The [quadratic first-digit comparison](R1082-the-value-of-weight-p-squared-and-the-leading-digit-of-the-true-arithmetic-point-second-derivative.md) detected valuation two. Bound (1) uses no first-digit nonvanishing and gives no infinite set of primes satisfying either threshold. For parity see T. and V. Dokchitser, *On the Birch--Swinnerton-Dyer quotients modulo squares*, Annals of Mathematics **172** (2010), Theorem 1.4 ([published paper](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf)).

There is also an order bound for the entire finite usual group directly in terms of the genuine second derivative. Let $C_2=pM_g''(0)/2$ in the normalization of [the primitive Mellin moment](R1082-the-primitive-supersingular-mellin-moment-and-the-finite-order-of-the-original-arithmetic-zero.md). If $C_2\ne0$, the order-of-vanishing comparison in that theorem gives usual corank two and finiteness of $S=\Sha(E/\mathbf Q)[p^\infty]$. Moreover $A_{p^a}(g)/p^{2a}\to C_2$ in the valued field. Since $C_2\ne0$, these quotients have valuation exactly $v_p(C_2)$ for all sufficiently large $a$. Choose any such $a$ also large enough that $p^{a+1}$ kills $S$. Applying (1) at this same $a$ gives
$$
        \log_p |\Sha(E/\mathbf Q)[p^\infty]|\le v_p(C_2)-2 .
$$
Both the shift by two and the absence of any additive constant use the original period and sphere normalization of (2). The finite $S$ has square order by its perfect alternating pairing, so $v_p(C_2)=2$ or $3$ forces $S=0$. No unit assumption on $C_2/p^2$ enters the general bound.
