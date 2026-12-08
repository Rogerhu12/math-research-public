# One ordinary ideal class from the original $j$ and the simultaneous $432$-classes at its poles

**状态：已证明。** 会话 Astra-serre-272e3495-20261206。kummer_recover 冻结源 blob `b9d3554f9b1e15eaa3681fa018f7c102e2c78fdc`（18342 字符）；root 与 height_recover 全文复核。结论使用原曲线本身、全部真实极点及其全部选定原层；各系数的实际 Cartan 域可以不同。


Let $E/\mathbf Q$ be non-CM and put $J=j(E)$. Choose any nonempty finite collection of distinct genuine nonsurjective primes $p>37$ and an actually attained nonsplit normalizer layer $p^{h_p}$ at each, with $h_p\ge1$. Put $P=\prod p^{h_p}$. Each coefficient field $K_p$ is the genuine quadratic normalizer quotient of this $E$; these fields may be different. We assume neither a CM comparison nor semistability nor integrality. For a true pole $q$ write $n_q=-v_q(J)$. Consider the two roots of

$$
            u+u^{-1}=2-J/432.                                         \tag{1}

$$
When they are not rational they generate $F=\mathbf Q(\sqrt{J(J-1728)})=\mathbf Q(\sqrt{c_4(E)})$. This is a field defined by the original invariant. Over a splitting field, the two roots are $(c_6+c_4\sqrt{c_4})/(c_6-c_4\sqrt{c_4})$ and its inverse: use $c_4^3-c_6^2=1728\Delta$ and $J=c_4^3/\Delta$. Non-CM excludes $J=0,1728$, so the two roots are distinct, nonzero and inverse. The quadratic identity and signed-square parameterizations themselves are recorded in [R2101](../results/R2101-signed-square-c4-and-a-cubic-original-numerator.md).

We state the class-group assertion when $F$ is quadratic. Choose either root. Let $S_0$ be the subset of $\{2,3\}$ obtained by including $2$ if $v_2J<4$, and $3$ if $v_3J<3$. Such a $t$ splits in $F$. At each $t\in S_0$ and each true pole $q$ choose the place $\mathfrak t$ or $\mathfrak q$ at which $u$ has *negative* valuation. The other place is indicated by a bar. Define

$$
 \mathfrak b=\prod_{q\ {\rm pole}}
              (\bar{\mathfrak q}/\mathfrak q)^{n_q/P},\qquad
 \mathcal O_S=\mathcal O_F[1/t:t\in S_0],\qquad
 L_P=\prod_{q\ {\rm pole}}\mathbf Q_q^\times/\mathbf Q_q^{\times P}.    \tag{2}

$$
All the exponents are integers. The embedding $F\hookrightarrow F_{\mathfrak q}=\mathbf Q_q$ is the indicated one in each component. Put $\alpha=(432)_q\in L_P$ for the diagonal tuple and let $U_S$ be the image of $\mathcal O_S^\times$ under these embeddings modulo $P$th powers.

**Theorem.** There are divisibilities of positive integers

$$
 {\rm ord}_{L_P/U_S}(\alpha)
     \ \mid\ {\rm ord}_{\mathrm{Cl}(\mathcal O_S)}
                         [\mathfrak b\mathcal O_S]\ \mid\ h(F).          \tag{3}

$$
One class and one global unit vector apply to every chosen coefficient, its entire layer, and every true pole. Empty products and trivial group elements have order one. In addition there is an equality in the ordinary ideal class group

$$
       P[\mathfrak b]=\sum_{t\in S_0}2e_t[\mathfrak t],\qquad
                   e_t=v_t(432)-v_t(J)>0.                              \tag{4}

$$
If $S_0=\{t\}$, $[\mathfrak t]\in P\,\mathrm{Cl}(F)$, since $1\le e_t\le4$ and all primes in $P$ exceed $37$. Changing the chosen root conjugates the whole assertion and leaves the numerical divisibilities unchanged.

If $S_0$ is empty and $0<J<1728$, then $F$ is imaginary quadratic, its units are $P$th powers, and

$$
  \operatorname{lcm}_{q\ {\rm pole}}
       {\rm ord}_{\mathbf F_q^\times/\mathbf F_q^{\times P}}(432)
          \ \mid\ {\rm ord}_{\mathrm{Cl}(F)}[\mathfrak b]\ \mid\ h(F).
                                                                         \tag{5}

$$
In particular for each $p^{h_p}\parallel P$ for which some true pole $q$ has $432$ a non-$p$th-power modulo $q$, its whole $p^{h_p}$ divides this same class order. The product of these entire layers divides $h(F)$. Different pole witnesses at different coefficients are allowed; the test uses the actual residue of $432$ at each. For $S_0$ empty and $F$ real quadratic, the quotient in (3) requires only the one vector of a fundamental unit. For general $S_0$, all the units in (3) may be replaced by norm-one $S$-units, whose rank is $\mathbf1_{F\ {\rm real}}+\#S_0$. Consequently, if $p$ is prime to $h(F)$, the specified modular linear system from these same units must have a solution simultaneously at all genuine poles at full level $p^{h_p}$.

## 1. The original local $P$th power and the distinguished pole embeddings

At every true pole and every selected coefficient $p$, $q\ne p$ since the original has potentially good supersingular reduction at $p$. We prove

$$
                    J\in\mathbf Q_q^{\times P}.                         \tag{6}

$$
On the Tate module outside $q$, after removing the quadratic splitting character, the diagonal characters are the cyclotomic character and the trivial character and the upper-right extension is the Kummer extension of the Tate parameter $Q_T\in\mathbf Q_q$ with $v_q(Q_T)=-v_qJ>0$. The ratio $J Q_T\in1+q\mathbf Z_q$ is a $p^{h_p}$th power by Hensel, as follows from $j(Q_T)=Q_T^{-1}+744+O(Q_T)$. Removing a scalar quadratic sign preserves the normalizer and its quotient. On inertia after this removal every element is unipotent, hence cannot be exterior because its residue trace is two. At a full layer an interior unipotent fixing a primitive vector must be the identity: in the nonsplit unramified quadratic algebra on its regular rank-one module a primitive vector is a ring unit. Thus the quotient is unramified here and the Tate parameter has valuation divisible by the entire $p^{h_p}$, as in [R35](../results/R35-prime-power-tate-criterion.md).

If Frobenius is interior, the entire local image of the untwisted Tate module at this finite layer consists of scalars. Indeed every element preserves the primitive Tate line, and the Cartan element acting as an integer on a primitive generator equals that integer on the whole ring. As the Tate quotient has character $1$, these scalars are all $1$. The extension by a $p^{h_p}$th root of $Q_T$ and the $p^{h_p}$th roots of unity is trivial over $\mathbf Q_q$, so (6) holds at this factor. If Frobenius is exterior its trace is zero even over $\mathbf Z/p^{h_p}$, while its untwisted Tate trace is $q+1$. This gives $q\equiv-1\bmod p^{h_p}$. Every $q$-adic unit is then a $p^{h_p}$th power, and the valuation was already divisible by this power. This proves (6) by coprimality of the selected prime powers. In either case $q\equiv\pm1\bmod p$ at each selected $p$, so $2,3$ are never true poles.

At $q$ a true pole let $x=2-J/432$. It has negative valuation. Both roots of (1) lie in $\mathbf Q_q$, exactly one of negative valuation $-n_q$ and one of positive valuation $n_q$. Over any local field, including residue characteristic two or three, this follows without a square-root approximation: in $v=u/x$ the equation is $v^2-v+x^{-2}=0$, with distinct simple residual roots $0,1$, and the product of the original roots is $1$. At the specified negative branch $u=xv$, with $v\equiv1\bmod q$; also $x/(-J/432)=1-864/J\equiv1\bmod q$. All such principal units are $P$th powers as $q\nmid P$. Equation (6) gives the same class at every pole:

$$
                    [u]_{\mathfrak q}=[432]^{-1}
                         \quad\hbox{in }\mathbf Q_q^\times/
                                      \mathbf Q_q^{\times P}.          \tag{7}

$$
The minus sign is a $P$th power. This computation uses the actual split-place Tate extension in (6); divisibility of the denominator alone would not give (7).

At any rational $t$, an integral value of $x$ makes both roots units by (1). A nonintegral $x$ gives a split place and the opposite valuations $v_t(x),-v_t(x)$ by the same Hensel argument. Outside the true poles this happens precisely for $t\in S_0$ since $v_2(432)=4$, $v_3(432)=3$, and $J$ is integral at $2,3$. We have the complete equality of fractional ideals

$$
             (u)=\mathfrak b^P
                   \prod_{t\in S_0}
                         (\bar{\mathfrak t}/\mathfrak t)^{e_t}.        \tag{8}

$$
For a split rational $t$, its two conjugate ideal classes add to zero, so (8) proves (4), including its singleton consequence by Bézout in $\mathrm{Cl}(F)/P\mathrm{Cl}(F)$.

## 2. One ordinary ideal class and the local linear test

Invert only the rational primes $S_0$. In this ring $(u)=(\mathfrak b\mathcal O_S)^P$. If $b$ denotes the order of this class, then $b\mid P$; choose $\gamma$ generating $(\mathfrak b\mathcal O_S)^b$. It follows that $u^b=\varepsilon\gamma^P$ with $\varepsilon\in\mathcal O_S^\times$. Evaluating at the negative branches using (7) proves that $\alpha^b\in U_S$. The Picard group of the ring of $S$-integers is a quotient of the ordinary ideal class group by the classes of the omitted primes, proving (3).

For the norm-one variant, conjugate the last equality and divide. This gives $u^{2b}=(\varepsilon/\bar\varepsilon)(\gamma/\bar\gamma)^P$, with norm-one $S$-unit in the first factor. Since $2$ is invertible modulo the odd $P$, even the order modulo the image of the norm-one units divides $b$. For quadratic $F$ each split $t\in S_0$ adds two to the rank of $S$-units; norm has rank exactly $\#S_0$ on that additional part since the rational $S_0$-units already supply the squares of all generators $t$, and a norm is a rational $S_0$-unit. The ordinary unit rank is zero if imaginary, one if real. Ordinary torsion units have order dividing six or four and are prime to $P$. At imaginary $F$ with $S_0$ empty they disappear from $L_P$ and the order of $\alpha$ is the least common multiple in (5), because rational $q$-units have the same quotient by $P$th powers as the residue unit group. For $q\equiv1\bmod p^{h_p}$ a non-$p$th-power modulo $q$ has order exactly $p^{h_p}$ in that quotient. If $q\not\equiv1\bmod p$ the $p$ component of the residue class is trivial.

For explicit computation, retain, for each $p$, the true poles $q$ with $q\equiv1\bmod p^{h_p}$; at the other poles the unit group contributes no $p$-coordinate. Choose a generator of $\mathbf F_q^\times$ at each retained row. The discrete logarithms of the reductions of $432$ and every chosen norm-one unit specify a right-hand side $a$ and a matrix $U$ over $\mathbf Z/p^{h_p}$. Its cokernel class has order dividing the order of the same ideal class in (3). In particular if $p\nmid h(F)$, $Uz=a$ must be solvable. A basis of the norm-one units modulo roots of unity gives their full image. For imaginary $F$ and $S_0$ empty, the elementary effective estimate $h(F)\ll\sqrt{|\Delta_F|}(1+\log|\Delta_F|)$ follows from Minkowski's bound and counting ideals of norm at most $O(\sqrt{|\Delta_F|})$ by $\sum_{n\le X}\tau(n)$. Thus (5) also gives a lower bound for the actual discriminant of $F$ in terms of the displayed local order.

If (1) has rational roots, choose one rational $u$. Write $\sigma_q=1$ when it has a pole at $q$ and $\sigma_q=-1$ on its other branch. Then $u$ has valuations divisible by $P$ outside $S_0$, so $u=\varepsilon z^P$ in $\mathbf Q^\times$, $\varepsilon\in\mathbf Z[1/t:t\in S_0]^\times$. The residue equations are $[\varepsilon]_q=[432]^{-\sigma_q}$ simultaneously. When $S_0$ is empty, $432$ is a $P$th power at every pole. This split-algebra assertion is recorded for clarity; the ordinary class-group conclusion applies to the nonsplit quadratic algebra.

## 3. A whole modulus after the exact class-group loss

There is a stronger integral form of (3). Put $b=\operatorname{ord}[\mathfrak b\mathcal O_S]$, $m=P/b$. There exists **one** norm-one $S$-unit $\eta$ and one norm-one $z\in F^\times$ such that

$$
                         u=\eta z^m .                                 \tag{9}

$$
This uses the same unit at *all* the poles and *all* retained prime powers. Indeed if $(\gamma)=(\mathfrak b\mathcal O_S)^b$, (8) gives directly $u=\eta_0\gamma^m$ with $\eta_0\in\mathcal O_S^\times$. Divide by its conjugate. We obtain $u^2=(\eta_0/\bar\eta_0)(\gamma/\bar\gamma)^m$. Choose integers $s,a$ satisfying $2s=1+ma$ and take $\eta=(\eta_0/\bar\eta_0)^s$, $z=(\gamma/\bar\gamma)^s u^{-a}$. This proves (9), including the norm. Moreover **$m$ is the largest divisor of $P$ for which $u$ is a power times an $S$-unit**: if $u=\eta' z'^{\,e}$ for $e\mid P$, comparison of fractional ideals in $\mathcal O_S$ forces $(z')=(\mathfrak b\mathcal O_S)^{P/e}$. Hence $b\mid P/e$. In the imaginary case with $S_0$ empty an ordinary unit is an $m$th power, so (9) simply says $u$ is a global $m$th power in $F$.

In particular all the original true poles admit the same degree-$m$ field test:

$$
    F'=F(\sqrt[m]{432\eta}),\qquad
    [F':F]=[F(\mu_m,\sqrt[m]{432\eta}):F(\mu_m)]=m .
                                                                         \tag{10}

$$
Every distinguished place $\mathfrak q$ has a place of residual and local degree one in $F'$. If also $q=1\bmod m$, the distinguished negative-valuation place $\mathfrak q$ splits completely in the full splitting field over $F$; this does not assert complete splitting of its conjugate place. In fact (7) and (9) give $432\eta\in F_{\mathfrak q}^{\times m}$; since $q\nmid6m$ and $\eta$ is a unit there, all these extensions are unramified there. Their degrees in (10) require a separate check: $N_{F/\mathbf Q}(432\eta)=432^2$ has valuation $8$ at $2$. For each $p\mid m$ at least one place of $F$ over $2$ has valuation of $432\eta$ not divisible by $p$, since the sum of these valuations with their residue degrees is $8$. Adjoining the odd-order roots of unity is unramified at $2$, even after base change to $F$. Thus for the Kummer class in $F(\mu_m)^\times/F(\mu_m)^{\times m}$ the $p$-part of its order is the full $p$-part of $m$. The class has order $m$, the Kummer degree is $m$, and descent retains the lower bound for the minimal polynomial of any root over $F$. The residue-degree-one test follows from its separable unramified polynomial at the specified place. If $m=1$ the assertions are tautological. For imaginary $F$, $S_0$ empty, the unit may be taken to be $1$: a root of unity of order prime to $m$ is an $m$th power of another root of unity, which still has norm one. Thus every true pole of $J$ has a degree-one prime in the fixed pure field $\mathbf Q(\sqrt[m]{432})$. Here $m$ uses the actual pole ideal class rather than an a priori prescribed set of primes. The field test is a necessary condition. It does not force the existence of a pole where $432$ fails the local test.

## 4. The seven unmarked CM branches

This section assumes the exact seven-field comparison at [the finite local criterion](../results/R2119-a-local-criterion-for-exact-unmarked-cm-torsion-and-complementary-original-primes.md), with a rational maximal-order reference $A_0$ of discriminant $-d$, $d=7,8,11,19,43,67,163$. Then $N$ is the attained gcd of all pole orders and the large coefficient powers of $N$ can all be used for $P$. In particular $N\ge41$. For these branches $F$ really is quadratic and differs from $k=\mathbf Q(\sqrt{-d})$ (with $d=8$ indicating discriminant $-8$). The following table gives one small rational test prime $q$ split in $k$ and inert in $F$.

$$
\begin{array}{c|r|r|l}
d&q&t&\text{allowable maximal or conductor-two invariants}\\ \hline
7&43&12&-3375,\ 16581375\\
8&11&6&8000\\
11&5&3&-32768\\
19&17&7&-96^3\\
43&11&1&-960^3\\
67&17&1&-5280^3\\
163&53&7&-640320^3
\end{array}

$$
Here $4q=t^2+dv^2$, with $v=2$ for $d=7$, $v=1$ for the other rows. For $d=8$ the discriminant formula uses $t=6$ and $v=1$: in particular $36+8=44$. At $d=7$, $12^2+7\cdot2^2=172$. Each $q$ is prime to $N$ since all its factors are inert in $k$. The good CM trace and the original trace agree at $q$ by the Hasse bound $4\sqrt q<N$, after the stated normalization of the true comparison; $q$ cannot be a pole since $q=1\bmod N$ would be required there, and in fact the stronger split pole size applies. The common good ordinary Frobenius has order of conductor $v$; the endomorphism ring of the original reduction contains this order. In the $v=1$ rows the endomorphism ring is maximal and class number one forces $j(E)\equiv j(A_0)\bmod q$. In the $v=2$ row the original endomorphism ring is maximal or of conductor two; the two displayed rational invariants exhaust the possibilities by class number one in discriminants $-7,-28$. The full reasoning is also given in the [ordinary probes](../results/R2119-maximal-ordinary-reduction-from-all-prime-power-factors-of-the-original-level.md) and [odd-level auxiliary proof](../results/R2119-two-isogeny-auxiliaries-with-divisible-contacts-on-the-odd-level-cm-branches.md). For each displayed $j_0$ the residue $j_0(j_0-1728)$ is a nonzero nonsquare modulo the corresponding $q$. Thus the quadratic algebra is an actual field inert at $q$ while $k$ splits there. This last calculation can be reproduced by reducing the displayed integers to their Legendre powers $(q-1)/2$.

For $d=19,43,67,163$ the curve has a common quadratic twist with good reduction at both $2$ and $3$. The fixed CM curve has supersingular fibre at both inert primes. By full comparison at the original $p>37$ and Hasse on their common degree-one residue fields, the actual integer traces agree at $2,3$ and these good fibres are supersingular. A minimal long model at $2$ then has $a_1$ even, since otherwise the reduction has nonzero Hasse invariant. Thus $b_2=a_1^2+4a_2$ is divisible by four, $b_4=a_1a_3+2a_4$ is even, and $16\mid c_4=b_2^2-24b_4$. The unit discriminant gives $v_2 J\ge12$. At $3$ supersingularity gives $3\mid c_4$. If $9\mid c_4$, then $c_6^2=c_4^3-1728\Delta$ has $3$-valuation exactly three, impossible. Hence $v_3 J=3$. These four rows have $S_0$ empty unconditionally. Whenever also $0<J<1728$, formula (5) requires a cyclic subgroup of order a multiple of its displayed full product in the ordinary class group of the actual imaginary $F$. For $d=11$ the same dyadic supersingularity gives $2\notin S_0$ and the split ordinary CM fibre at $3$ gives $v_3J=0$, so $S_0=\{3\}$ and $e_3=3$. For $d=7$ the split ordinary CM fibre at two gives $v_2J=0$, and the inert supersingular fibre at three gives $v_3J=3$, so $S_0=\{2\}$ and $e_2=4$. For $d=8$ the split ordinary prime three gives $e_3=3$, and (4) handles either actual dyadic value using its exact $J$. None of these applications assumes a particular odd-order pole, or a bound on the sizes of the primes dividing the pole denominator.

The main theorem also applies outside the seven branches, including one isolated genuine prime, varying $K_p$ of arbitrary class number and unbounded true pole support. It constrains the actual field attached to the original $J$ by original Tate data. Its unit and local-residue terms can be trivial for an input and this does not bound every exceptional prime absolutely.

## 5. Independent verification and the specified split place

The root checked the complete original-Tate argument for (6) in both the interior and exterior Frobenius cases. A local power of $J$ uses its unit part as well as its valuation. The fractional-ideal identity retains every pole multiplicity and only inverts the explicitly tested primes in $S_0$. The class order $b$ divides $P$, and $m=P/b$ is the exact largest divisor of $P$ in the stated global-power assertion. The norm-one adjustment works because $m$ is odd; it does not assume that an arbitrary unit norm is already one.

The root also recomputed every entry in the seven-field probe table by exact integer arithmetic. The norm identities are $4q=t^2+dv^2$. The quadratic-residue tests for the two $d=7$ invariants at $43$ both give $42$; for the subsequent six rows their Legendre powers are $10,4,16,10,16,52$, respectively, hence are all $-1$ modulo the stated prime. These computations check the fixed ordinary probes used in §4, without a scan over original exceptional primes.

In (10), complete splitting when $q\equiv1\pmod m$ is asserted for the distinguished place where $u$ has negative valuation. At its conjugate place the Kummer class can instead be the class of $432^2$, so complete splitting there is not inferred. In the imaginary, $S_0=\varnothing$ case the unit can be absorbed globally and the pure-field statement for $432$ has the additional precision stated in §3. The maximal degree is proved from the norm's dyadic valuation $8$, even when the $S$-unit has large positive or negative dyadic valuations.

The quadratic identity and signed-square parameterization of R2101 are previous inputs, not additional new conclusions. The new content is the simultaneous original local power, the one specific ordinary ideal class and unit vector, its exact whole-level class loss, and the resulting necessary field test. The argument does not claim that some true pole must fail that field test, or that the varying class number has an absolute upper bound.
