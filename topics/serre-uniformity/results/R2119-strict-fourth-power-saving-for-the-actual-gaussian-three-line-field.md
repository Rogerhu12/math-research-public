# A strict fourth-power bound away from the Gaussian field on the actual cubic-invariant three-line cover

**状态：已证明。** 会话 Astra-serre-272e3495-20261206。完整源 blob `acd5abf3ffb4c195bd441ca32a7856875dd4f8fe`。第一边界含 Siegel 无效常数；严格改进边界的常数有效，正文分别标明。

Let $E/\mathbf Q$ be non-CM, let $J=j(E)=t^3$ with $t\in\mathbf Q$, and suppose an actual nonsplit normalizer prime $p>37$ exists. Write

$$
 V=\prod_{\substack{q\ge5\\ v_q(J-1728)>0\ {\rm odd}}}q,\qquad
 I=\mathbf Q(i),\qquad M=\mathbf Q(\sqrt{-3}).

$$
Only true positive shifted contacts enter $V$. There is no restriction on poles, their orders other than consequences of the original input, or their number. Let $k_3$ be the quadratic rotation field of the *actual* projective three-division representation, whose image on the four lines is dihedral of order eight. The theorem assumes

$$
                       k_3=I .                                       \tag{1}

$$
Section 1 supplies two equivalent or sufficient checks directly in the rational parameter.

For each actual field $K$, let $P_K$ be the product of any finite selection of its attained original normalizer depths $p^{h_p}$, one per prime. The constants are absolute across all fields and all such simultaneous levels. Then $M$ cannot occur, and for some absolute $\sigma>0$

$$
                     K\ne I\quad\Longrightarrow\quad
                         P_K\ll (1+V)^{1/4-\sigma}.                   \tag{2}

$$
The implied constant in (2) is not made effective: one of the two estimates uses Siegel's lower bound for real quadratic Dirichlet $L$-values. The strict saving comes from an effective second estimate involving the *same* projective quartic character of the original curve. More precisely put $D=|\operatorname{disc} K|$, $T=\prod_{q\ge5,\ q\mid D}q$, $U=V/T$. In this definition $T\mid V$, and $T\le D\le24T$. We prove

$$
 P_K\ll_\epsilon (1+D)^{1/4+\epsilon}\quad(K\ne I),\qquad
 U\le D^\eta,\ K\ne I\quad\Longrightarrow\quad
                         D\gg P_K^{\,4+c} ,                            \tag{3}

$$
where $c,\eta>0$ and the implicit constant in the second bound are effective. Bounded $D$ ranges in the effective second bound are covered effectively in this proof.

In particular, for fixed $C>0$ and all sufficiently large $X$, if $V\le C X^4$, every group of size $P_K\ge X$ has the single field $I$, regardless of how many fields were initially possible. At such a size there cannot be a constituent prime $p=1\bmod4$, since the field $I$, ramified at two with defining radicand $-1$, requires $p=3\bmod4$ by [R2097 §1](../results/R2097-the-ramified-dyadic-cartan-field-and-the-original-trace-zero-frobenius.md). The lower bound on $X$ here inherits the ineffectivity in (2).

For an application to the marked characters, suppose
$[J-1728]=[\pm p_1\cdots p_e]$ with $1\le e\le4$ distinct actual primes $p_i\equiv11\bmod12$ in $[X,CX]$. There is no assumption of another larger original prime, of a rational rank bound, of nonintegrality, or of the class numbers of their fields. For sufficiently large $X$, all these fields are $I$. In particular the actual real characters of their signed Mordell neighbors are the independent classes $[p_i]$. There is no directed mutual-ramification triangle or four-term character collision among them. Section 5 proves the full signed twist has rank zero and bounds all remaining layers. Section 6 then combines the earlier Gaussian theorem to exclude the entire stated large-prime family, also for integral inputs and without comparability in the fixed-support version. More generally the same conclusion about the sole large field holds when all primes of $V$ are $2\bmod3$ and $V\le CX^4$, without requiring them to be coefficient primes.

## 1. The original projective quartic and the Gaussian-base condition

We recall the three-line computation, since it identifies the character used by both estimates. For rational cube $J$ the depressed cubic resolvent of the four-line polynomial is $Y^3=-\Delta/27$, where $\Delta$ is the discriminant of a rational Weierstrass equation. The identity $c_4^3=J\Delta$ makes $\Delta$ a cube. The four-line image preserves one partition. It is transitive: a fixed line or an invariant pair is excluded by the rational isogeny and split-Cartan results in the presence of the original exceptional prime. A transitive subgroup preserving a partition inherits complex conjugation acting as a transposition with two fixed points (two distinct rational eigenlines on $E[3]$); the transitive groups of order four act regularly. Hence the projective group is dihedral of order eight. Its order-four rotations are odd permutations. The mod-three determinant is the sign of the permutation of the four lines. The explicit rotation-field calculation is [R1931 §1](../results/R1931-original-three-torsion-cover-and-full-height.md):

$$
   k_3=\mathbf Q\!\left(\sqrt{-3(t^2+12t+144)}\right).

$$
In particular $k_3\ne M$, since the determinant would be trivial on all rotations in that case. Thus (1) is equivalent to $t^2+12t+144\in3\mathbf Q^{\times2}$ under the original hypotheses.

A useful sufficient condition for (1) is that every $q\mid V$ satisfies $q=2\bmod3$. Indeed $t^2+12t+144$ is the positive norm of $t-12\zeta_3$ from $M$, so its valuation at every inert rational prime, including two, is even. At a pole of $t$ of residue characteristic at least five its valuation equals $2v_qt$. At a positive prime divisor $q\ge5$ of this norm, the other factor $t-12$ of $J-1728$ is a unit; a common root would give $t=12\bmod q$, whereas the norm there is $432\not\equiv0\bmod q$. Thus every split prime of odd valuation in the norm occurs in $V$. Under the specified condition its positive rational squareclass is $1$ or $3$. The first would give $k_3=M$, already excluded, so (1) follows. More directly this same norm computation applies if $V$ is contained in a list of primes $11\bmod12$.

Choose either faithful character $\omega:G_I\to\mu_4$ of the actual rotations. The group acts on it by inversion under the other Galois coset, so it is anticyclotomic. Since the permutation sign on a rotation is its exponent modulo two,

$$
                    \omega^2=\chi_{-3}|_{G_I}=:\xi.                  \tag{4}

$$
This is a fixed, nonprincipal norm-pullback quadratic character. At every rational prime $r>3$ with $r=5\bmod12$, every Frobenius lift has projective image a rotation (the prime splits in $I$) of odd exponent (its mod-three determinant is $-1$). Its order is four. This remains true if the individual rotation character is ramified there, because the determinant and the Gaussian sign are unramified. A trace-zero element of $\operatorname{GL}_2(\mathbf F_3)$ has projective square one, so the trace on $E[3]$ is nonzero. A pole there is impossible: its order in $J=t^3$ is divisible by three, and the Tate semisimplification at three-torsion has trace $\pm(r+1)=0\bmod3$. The original curve is therefore potentially good at every such prime. At $r=5$, a degree-one good special fiber has nonzero trace of absolute value at most four. Five is inert in $M$, so any actual $K=M$ would force a coefficient $p>37$ to divide this trace. This excludes $M$.

For use throughout, at a potentially good prime $r>3$ one may take the Frobenius lift over a totally ramified good extension of residue field $\mathbf F_r$. For example, use the finite geometric inertia quotient over the kernel of prime-to-$r$ inertia on a Tate module. The preimage of the closure of an arithmetic Frobenius section gives a finite totally ramified extension whose inertia acts trivially; Néron–Ogg–Shafarevich gives good reduction there. Its integer trace is the same at every other coefficient and has absolute value at most $2\sqrt r$. If that trace is nonzero modulo three, $r$ itself cannot be an original exceptional coefficient, by potential supersingularity of the original curve at such primes and the zero trace of a supersingular elliptic curve over a prime field of characteristic $>3$. When $\chi_K(r)=-1$ and $r$ is unramified in $K$, every coefficient in the selected $K$-group reads the exterior coset and gives trace zero at its **attained** level. Thus $P_K$ divides the nonzero integer trace and $P_K^2\le4r$.

## 2. Removing exactly the common geometric inertia

Fix $K\ne I$, which is now also different from $M$. It is imaginary and hence distinct from $\mathbf Q(\sqrt3)$. Put $\delta=\chi_K$, $\lambda=\delta\circ N_{I/\mathbf Q}$ as a Hecke character, and

$$
                              \tau=\omega\lambda .

$$
Both $\lambda,\lambda\xi$ are nonprincipal, since the only rational quadratic characters trivial upon restriction to $I$ are $1,\chi_{-4}$. The character $\tau$ is anticyclotomic of order four and $\tau^2=\xi$.

By [the original odd-ramification inclusion, R1318 §1](../results/R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md) any $q\ge5$ ramified in $K$ has positive odd $v_q(J-1728)$; this includes the coefficient-place exclusion in that statement. At $q\mid V$ the invariant $J$ is a unit, the curve is potentially good, and its tame geometric inertia has order four: for a minimal short equation $v_q\Delta=3v_qc_4$ is divisible by three, and $v_q(J-1728)=2v_qc_6-v_q\Delta$ is odd. Thus $v_q\Delta=3$ or $9\bmod12$, giving good-reduction ramification index four. Its order-four generator acts faithfully on $E[3]$ (the principal congruence kernel at three is pro-three) and has square $-1$, so projectively it acts by the nonidentity rotation of order two. All such inertia lies in $G_I$ since $I$ is unramified away from two. At each prime of $I$ above $q$, the restriction of $\omega$ to inertia is therefore the unique nontrivial tame quadratic character, for split as well as inert rational $q$. At a prime $q\mid T$ the restriction of $\lambda$ is exactly that same character. In the unramified quadratic case this can equally be seen from surjectivity of the finite-field norm on units. It follows that $\tau$ is unramified at every prime of $I$ over $T$.

At $q\ge5$ outside $V$ there is no other projective inertia on $E[3]$. At a pole its order is a multiple of three, so the Tate unipotent is trivial modulo three, and a quadratic twisting sign is scalar. At a potentially good $q$, $v_q\Delta=3v_qc_4-v_qJ$ is a multiple of three. If the minimal-discriminant valuation were odd, the nonnegative integer $v_q(J-1728)=2v_qc_6-v_q\Delta$ would be odd and positive; this is exactly the removed case. The remaining tame orders are at most two and hence projectively trivial. The fixed places of $I$ over $2,3$ can be included in a uniform fixed conductor. For example every local character of order dividing four kills fourth powers, which contain an open subgroup $1+\mathfrak p^{a_0}$ with $a_0$ depending only on these two fixed completions by the local logarithm. We conclude

$$
         N_I\mathfrak f_\lambda\ll T^2,\qquad
         N_I\mathfrak f_\tau\ll U^2,\qquad
         N_I\mathfrak f_{\lambda\tau}\ll (TU)^2,\qquad (T,U)=1.        \tag{5}

$$
Outside $2,3$ each listed ramified character is tame, so exponent one suffices in the integer moduli. The possible phases at two and three have not been discarded. Taking $\omega^{-1}$ instead changes $\tau$ to its inverse and preserves the test $\tau\ne1$.

## 3. The full-depth integer trace and the Gaussian short sums

The first inequality of (3) already follows from [R2086, (2086.2)](../results/R2086-fourth-power-conductor-scales-from-the-original-cubic-and-four-cycle-detectors.md). Its rational cube is the same original $J$ and its joint odd ramification product for $K,k_3$ is precisely $T$, since $k_3=I$. It has no condition on the congruences of the primes of $P_K$. Its use of [Siegel's theorem](https://doi.org/10.4064/aa-1-1-83-86) accounts for the ineffective constant. We use this registered bound only on one side of a split according to the size of $D$.

For the other side let $r\nmid 6TU$ split in $I$ and satisfy

$$
                  \delta(r)=-1,\qquad \tau(\mathfrak r)\ne1.          \tag{6}

$$
The condition is independent of which prime $\mathfrak r\mid r$ is used. At the genuine Frobenius of $E[3]$, the rotation $\omega(\mathfrak r)=-\tau(\mathfrak r)$ is different from the rotation of order two. If it is the identity the representing matrix is a nonzero scalar, with nonzero trace modulo three. If it has order four, §1 gives the same nonvanishing. Hence at potentially good $r$, the common trace on the original curve gives $P_K^2\le4r$, including the argument excluding its own coefficient characteristic. At a pole the trace on a Tate Frobenius is $\pm(r+1)$ and, since $\delta(r)=-1$, it gives $r=-1\bmod P_K$ for the same chosen product of full powers. A pole cannot itself be an exceptional coefficient. Thus the total harmonic weight of all possible poles in (6) below any $X\ge3$ is

$$
            \sum_{\substack{r\le X\\r\text{ a pole in }(6)}}1/r
                        \ll \log(2X)/P_K .                            \tag{7}

$$
This argument does not delete the denominator from any Artin conductor or assume that every prime in (6) has good reduction.

Fix a small $0<e<1/20$ and set $Y=T^{1/2+e}, X=T^{1/2+3e}$. Let $m_0=c_0 U$ where $c_0$ is a fixed sufficiently divisible $2,3$-integer as in §2. When $m_0\le T^{a(e)}$ for a sufficiently small effective $a(e)>0$, comparable sharp sums over ideals of $I$, grouped by rational norm, are

$$
 A_+(X)=\rho X+O_e(XT^{-b(e)}),\qquad
 A_-(X)=O_e(XT^{-b(e)}),\quad \rho=\mathop{\rm Res}_{s=1}A_+(s)>0.  \tag{8}

$$
Here the series defining the sums are

$$
 A_+(s)=\zeta_I^*(s)L_I^*(s,\lambda\tau),\qquad
 A_-(s)=L_I^*(s,\lambda)L_I^*(s,\tau),

$$
with identical deletions above $m_0T$. We detail the fixed-field transfer of [the short-sum proof, §3](../notes/2026-12-08-a-uniform-quarter-power-cost-for-the-first-dyadic-pole-stratum.md), since the smaller external modulus here belongs to a varying quartic character.

The ideals of $I$ are represented four times by nonzero Gaussian integers. Each bounded residue character weight factors by CRT into a part modulo $m_0$ and a part modulo $T$, and vanishes at the deleted primes. On each $q\mid T$ the latter part for both $\lambda$ and $\lambda\tau$ is precisely the nontrivial quadratic character of the norm. On the two factors $\mathbf F_q\times\mathbf F_q$ each quadratic is nontrivial, and in $\mathbf F_{q^2}$ the norm gives the nontrivial quadratic as well. At a tuple of rational shifts $v_1,\ldots,v_{2j}$ the square criterion in the Weil bound in either field is exactly even multiplicity of all the roots $v_i\bmod q$; the two split factors can be bounded separately. Thus the complete moment in [R2086, complete proof I, short disk sums](../results/R2086-fourth-power-conductor-scales-from-the-original-cubic-and-four-cycle-detectors.md), with squarefree $T$, integer step coprime to $T$, and $V_1$ rational shifts is

$$
              \ll_{j,\gamma} T^\gamma
                     \big(T^2 V_1^j+T V_1^{2j}\big).

$$
In particular the estimate holds in the Gaussian lattice with the identical combinatorial costs. The energy estimate there counts $x/u\bmod T$. When $4y A<T^2$, equality modulo $T$ of the two cross-products forces equality in $\mathbf Z[i]$ by the complex absolute value. The number of such equalities is $\ll_\gamma(yA)^{1+\gamma}$ by Gaussian divisor counting; four units change only the fixed constant. The plane disks have the same boundary estimates $O(1+\sqrt y)$.

Here are the uniform losses in the auxiliary modulus. Put $j$ large with $2/j<e/4$, $\kappa=e/300$ and $V_1=\lceil T^{1/j}\rceil$. On each prescribed class modulo $m_0$ use shifts $m_0uv$ with $(N u,T)=1$, $N u\le A$, $v\le V_1$, and

$$
 A=\min\{y/(C V_1^2m_0^2T^{2\kappa}),T^2/(Cy)\}.

$$
For $T^{1/2+e}\le y<T^{1+\kappa}$ we have $yA\gg T^{1+3\kappa}$ if $a(e)$ is small, and $A$ grows as a positive power. The multiplier count is $\gg A T^{-o(1)}$, by the same elementary coprime Gaussian disk count (or Möbius and the disk boundary). Hölder, the preceding moment and collision estimate yield per class an error divided by $y$ bounded by

$$
 O(T^{-\kappa})+
 T^{o(1)}\{(T+T^2/V_1^j)/(yA)\}^{1/(2j)} .

$$
For $T^{1+\kappa}\le y\le(m_0T)^8$ take $u=1$, with at most $O(1+y/T^2)$ elements of the disk per class modulo $T$; Hölder gives a relative saving there too. Indeed the $2j$-th power of the moment contribution is
$T^{o(1)}(1+y/T^2)(T+T^2/V_1^j)/y$.
In both ranges the boundary introduced by the shift is $O(yT^{-\kappa})$ on reducing $a(e)$; the estimate may disregard the residue restriction when bounding the boundary. Shrink $a(e)$ further so summing at most $m_0^2$ class errors retains $O_e(yT^{-b_1})$ for a positive effective $b_1=b_1(e)$. For larger $y$ the two variable characters have zero complete mean and disk tiling gives $O(m_0 T\sqrt y+(m_0 T)^2)$, which is summable by partial summation against $1/y$ on dyadic intervals.

The principal star series has ideal counting error $O_\gamma((m_0T)^\gamma(1+\sqrt y))$ by Möbius deletion. For the $\tau$ series the complete mean modulo $m_0$ is zero: it has order four and does not need the $T$ primes for its conductor. Disk tiling and Möbius deletion of $T$ give $O_\gamma(T^\gamma(m_0\sqrt y+m_0^2))$. For the part of each convolution where the $\lambda$ or $\lambda\tau$ ideal has norm $\le Y$, these two errors contribute at most $O_\gamma((m_0T)^{2\gamma}(m_0\sqrt{XY}+m_0^2Y))$ after harmless divisor bounds. For the complementary part, sum first over the long variable, whose interval runs from $Y$ to $X/N\mathfrak a$, and use the preceding uniform power saving. This costs $O_e(X T^{-b_1}\log(2X))$. The tail of $L_I^*(1,\lambda\tau)$ after $Y$ saves a power by the same bound up to $(m_0T)^8$ and the period estimate thereafter. Since $Y/X=T^{-2e}$, small enough $a(e),\gamma$ prove (8), with a real main term because complex conjugation sends $\lambda\tau=\omega$ to $\bar\omega$, and positive main term by the comparison at one below.


## 4. The quartic sign gives a strict exponent

Write $A_+(s)=\sum a(n)n^{-s}$. Complex conjugation pairs the two primes above split $r$. With $w=\tau(\mathfrak r)^j$, the coefficient of $r^{-js}/j$ in the logarithm is $2+2\delta(r)^j\Re w\ge0$. At inert $r$ the ideal is fixed by conjugation, so $\tau$ is real there, $\lambda=1$, and the coefficients of the logarithm are nonnegative on the even powers of $r$. In particular $0\le a(n)\le d_4(n)$. The coefficients for $A_-$ are exactly $\delta(n)a(n)$. At split $\delta(r)=-1,\tau(\mathfrak r)=1$ the $A_+$ factor is $(1-r^{-2s})^{-2}$. Thus each $a(n)>0,\delta(n)=-1$ has a prime of type (6) occurring to odd order.

The effective comparison with its own residue in [the strict estimate, §2](../results/R2118-a-strict-power-improvement-for-the-first-discrepant-pole-layer.md) applies here. To specify its hypotheses put $W=\log(3|d_I|N_I\mathfrak f_\omega)$. We have $W\asymp\log(3T)$ when $m_0\le T^{a(e)}$ (indeed $\omega$ is ramified over all of $T$). The primitive character $\omega$ has order four, and $\omega^2=\xi$ is nonprincipal, with fixed conductor. For clarity, the positivity inequality $3+4\cos u+\cos 2u\ge0$ applied to the three primitive log derivatives of $\zeta_I,L_I(\omega),L_I(\xi)$ and the [Thorner–Zaman explicit formula, Lemma 2.1](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-p.pdf#page=9) give, for a zero $\beta+i t$ of $L_I(\omega)$ with $|t|\le1$,

$$
          {4\over \sigma-\beta}\le {3\over\sigma-1}+C W.

$$
At ramified primes the first coefficient is three and the absent order-four term cannot spoil positivity. There is no pole in the final term since $\xi\ne1$. Taking $\sigma=1+a/W$ with small absolute $a>0$ excludes $1-\beta<c_1/W$ effectively. Compare the zero sum at $1\le\sigma\le1+C_1/W$ with that at $1+(C_1+1)/W$: for each zero near the real axis its distance is at least $c_1/W$, and for the others $|t|>1$ suffices to bound the real reciprocal by a constant multiple of its value at the right endpoint. Absolute convergence at the endpoint and the explicit formula now give $|\Re L'_I/L_I(\sigma,\omega)|\ll_{C_1} W$ throughout. Thus $L_I(1,\omega)\gg W^{-1}$ by comparison with its value at $1+1/W$, whose absolute value is at least $1/\zeta_I(1+1/W)$. The value at one is positive, since at $s>1$ conjugate factors pair positively and the other factors are real positive. Deleting unramified Euler factors at primes over $m_0T$ costs at most a fixed power of $\log(3m_0T)$; the logarithmic derivative of their product over $s\ge1$ is $O(1+\sum_{q\mid m_0 T}\log q/(q-1))=O((\log\log(9m_0T))^2)$. All these constants are effective. Put $s_v=1+1/\log v$. For the bounded range of exponents used for $X$, with absolute constants independent of the choice of sufficiently small $e$, this proves

$$
          A_+(s_X)\le C_2\rho\log X,\qquad
                    \rho\gg(\log(3T))^{-C_3}.                         \tag{9}

$$

Fix $0<\theta<1/4$, put $z=X^\theta$, $y=X^{1-\theta}$. On the complete table of fourth roots of unity,

$$
       2+2\delta(r)^j\Re w\ \ge\ \tfrac12(2-2\Re w^2).

$$
If $w=\pm i$ the two sides equal two; if $w=\pm1$ the right side is zero. At inert primes $\xi$ takes value one, so the corresponding right side is zero. Deleted primes contribute to neither product. This gives

$$
 {A_+(s_z)\over A_+(s_X)}\le
 \left({\zeta_I^*(s_z)\over\zeta_I^*(s_X)}
       {|L_I^*(s_X,\xi)|\over|L_I^*(s_z,\xi)|}\right)^{1/2}
                \le 2\theta^{1/2}

$$
for effectively large $T$ at fixed $\theta$. Indeed the nontrivial quadratic character $\xi$ is fixed, $L_I(1,\xi)>0$, and the zeta ratio tends to $\theta$. The removed factors in both ratios change them by $1+o(1)$ because the logarithmic derivative bound above is multiplied by $O(1/(\theta\log X))$. The constant two is independent of $\theta$.

Suppose there is no potentially good prime in (6) at most $y$. If $a(n)>0,\delta(n)=-1,n\le X$, either a detector pole $r\le y$ divides $n$, or the required prime is $>y$, unique and of exponent one. The former terms cost $O(X\log^4(2X)/P_K)$ by (7) and $d_4(rn)\le4d_4(n)$. The latter have $a(r)\le4$ and $n/r\le z$. The elementary prime upper bound and positivity therefore give

$$
 A_+(X)-A_-(X)
   \le O(X\log^4(2X)/P_K)
      +{C X\over\log y}\sum_{n\le z}a(n)/n
   \le O(X\log^4(2X)/P_K)
      +C' {\theta^{1/2}\over 1-\theta}\rho X,

$$
where $\sum_{n\le z}a(n)/n\le e^{1} A_+(s_z)$. Choose $\theta$ first so the last term is $\le\rho X/4$, then $e=\theta/24$. In the range $P_K>C_4\log^{C_3+5}(3T)$ this contradicts (8),(9) for large $T$. For smaller $P_K$ the required $D\gg P_K^{4+c}$ already holds. Thus in the remaining range a potentially good detector gives

$$
                P_K^2/4 \le y
                     =T^{(1/2+\theta/8)(1-\theta)} .

$$
The exponent on the right is strictly below $1/2$. Take an effective fixed $c>0$ with $4+c\le 2/((1/2+\theta/8)(1-\theta))$, decreasing $c$ to absorb constant factors. Choose also an absolute effective $\eta>0$ small enough that $U\le D^\eta$ implies $c_0 U\le T^{a(e)}$ for all sufficiently large $T$, using $D\le24T$. This proves the effective large-$T$ part of (3).

For bounded $T$ in this second implication, $D,U$ are effectively bounded. Enumerate the finitely many characters $\lambda,\tau$ of the bounded ray modulus on $I$. A ray class on which both characters are nontrivial exists: the union of their two proper kernels does not fill the group. Degree-one primes in that class exist by the prime-ideal theorem for ray classes (or Chebotarev), and can be found effectively by testing Gaussian primes in order; the existence guarantees termination on each finite ray class. A prime of degree two cannot have $\lambda=-1$. One such prime outside $6TU$ suffices: the actual original curve is either potentially good, giving $P_K\le2\sqrt r$, or has a pole and then $P_K\mid r+1$. This finite procedure needs no list of original curves or of exceptional primes. It also handles $T=1$, whenever a nontrivial group in the hypothesis has that value.

Finally choose a fixed $0<\beta<\eta/(1+\eta)$. When $D\le V^{1-\beta}$, the first inequality of (3), with sufficiently small fixed $\epsilon>0$, yields $P_K\ll(1+V)^{1/4-\beta/8}$. When $D>V^{1-\beta}$, $U=V/T\le24V/D\le24D^{\beta/(1-\beta)}\le D^\eta$ beyond a fixed bounded range, and the second inequality yields $P_K\ll(1+V)^{1/(4+c)}$, since $D\le24V$. Taking the smaller of the two savings proves (2).

## 5. Four comparable characters, the zero-rank twist, and all remaining layers

Write $H=\operatorname{den}(J)$. The simple field consequence $V\le C'X^4,\ P_K\ge X \Rightarrow K=I$ follows from the strict exponent in (2) when (1) holds. Consider the following more general form of the marked application in the introduction:

$$
 [J-1728]=[c\,p_1\cdots p_e],\quad [c]\in
 \mathcal C=\langle-1,3,\ \ell\text{ prime}:\ell=5\bmod12\rangle,\quad
 p_i=11\bmod12,\quad X\le p_i\le CX,\quad V\le C'X^4.              \tag{10}

$$
Here $e$ is between one and four, the $p_i$ are distinct actual exceptional primes, and $C,C'$ are fixed. The additional bound on $V$ is automatic for $[c]=[\pm1]$ by $V\le\prod_i p_i\le C^4X^4$ for $X\ge1$, and similarly for fixed $c$ with a constant depending on its squarefree representative. Under (10) each $q\mid V$ must lie in the support of this squareclass. All its possible primes $q\ge5$ are $2\bmod3$. Therefore §1 gives (1) even though the other valuations and the denominator were unspecified. For sufficiently large $X$, each $K_{p_i}$ equals $I$ by (2), valid since $P_{K_{p_i}}\ge p_i$. The formula for the actual signed-neighbor character from [the cross-prime theorem](../results/R2119-all-original-neighbor-characters-on-one-mordell-curve.md) then gives $D_i=[(-p_i)(-1)]=[p_i]$. These $e$ real quadratic characters are independent by valuation at the distinct original $p_i$. This proves in particular the absence of all three- or four-term collisions for these specified primes, including on integral curves.

Put $n=\prod_i p_i$, $D_S=\prod_i D_i$, and write $\Delta$ for the rational discriminant of the original model. Since $J$ is a cube, $\Delta=(c_4/t)^3$, $L=\mathbf Q(\sqrt[3]\Delta)=\mathbf Q$, and $[\Delta]=[J-1728]$. The signed order-$n$ neighbor is a rational point $Y_S$ on the actual
$D_S$-quadratic twist of $B_{-1728\Delta^{\epsilon_n}}$, where $B_b:y^2=x^3+b$ and $\epsilon_n=\pm1$ is $n\bmod6$. By [the original rank-zero character theorem, §1](../results/R2119-classical-zero-rank-twists-in-the-original-regular-character-space.md) this curve is rationally isogenous to $M_{\delta D_S}:y^2=x^3+(\delta D_S)^3$, for $\delta=[J-1728]$, for either $\epsilon_n$. Here $\delta D_S=[c]$ belongs to $\mathcal C$, and the rational rank of $M_c$ is zero. Consequently this particular $Y_S$ is torsion.

If $H>1$, put $d_q=-v_q J>0$ at the genuine poles. The actual [composite-order neighbor norm, (1)](../notes/2026-12-08-the-regular-quadratic-representation-from-all-composite-order-neighbors.md) gives

$$
             H^{1/n}\mid\prod_i N_{p_i},\qquad
                1\le N_{p_i}\le(p_i+1)^{(p_i-1)/4}.                 \tag{11}

$$
The primes in (11) need not constitute the whole exceptional set. Denote by $P_{\rm all}$ any finite product of original attained prime powers containing the $e$ selected primes at least once. Then

$$
 \boxed{\quad
   {6P_{\rm all}\over n}\,\omega(H)
    \ \le\sum_{q\mid H}{d_q\over n}
    \ \le\ {\sum_{i=1}^e(p_i-1)\log(p_i+1)\over4\log(2n-1)} .
       \quad}                                                        \tag{12}

$$
For the left inequality, $P_{\rm all}\mid d_q$ by the genuine Tate unipotent at each pole, while $3\mid d_q$ because $J$ is a rational cube. In fact $2\mid d_q$ as well: a pole of odd order is in the squareclass support in (10), since $v_q(J-1728)=v_q J$. It cannot be any $p_i$ because each has potentially good supersingular reduction. It cannot be 2 or 3 since every pole is at least $2p_i-1$ by the original Tate congruence. It cannot be a prime $5\bmod12$ by the actual order-four Frobenius argument of §1. This exhausts the support in (10). Since all prime factors of $P_{\rm all}$ exceed 37 we obtain $6P_{\rm all}\mid d_q$. For the right inequality use the *same* field $I$ at all selected coefficients. At one pole $q$, its sign is the same for all $p_i$, so $q=1\bmod n$ or $q=-1\bmod n$ by the original scalar or exterior Tate alternative. Both $q,n$ are odd, hence $q\ge2n-1$. Taking logarithms in (11) gives (12).

For fixed $C,e$ the right side of (12) is at most
$(1+O_{C,e}(1/\log X))\sum_i p_i/(4e)$, so the entire product of additional original levels, counting the second and higher powers at the selected primes, obeys

$$
           {P_{\rm all}\over n}\,\omega(H)
             \le (1+O_{C,e}(1/\log X))\,{\sum_i p_i\over24e}.

$$
In particular, when $C<24$, none of the specified coefficients can lift to its second normalizer layer, and there is no additional exceptional prime $\ge X$, for large $X$. For arbitrary fixed $C$, an additional coefficient at least $\max_i p_i$, or even a second layer at that maximum, is excluded for sufficiently large $X$. Every finite collection of extra factors must obey (12) together, at their true powers. For example, $e=4,\ \delta=[\pm p_1p_2p_3p_4]$, $X\le p_i\le2X$, is an unconditional instance of this implication, with $K_i$ initially unconstrained.

For $H>1$ the regular-representation theorem applied after omitting the maximum yields a rational representation of rank at least $2^{e-1}$ on $B_{-1728\Delta}$ over the compositum of the other $e-1$ real quadratic fields. If a larger actual coefficient exists, or if the maximum selected prime attains depth at least two, all $e$ characters would occur, including the impossible zero-rank twist above. This agrees with the sharper numerical exclusion in (12). For $H=1$ the identification of all fields, independence, and the zero-rank conclusion for the rational $Y_S$ still hold, whereas (11),(12) use an actual pole. The Gaussian quotient itself is not bounded by (2); the statement restricts the actual field, torsion twist and remaining depth product in (10), without assuming that a general Mordell rank is bounded.




## 6. Completing the four-prime-support application with the earlier Gaussian theorem

Put $D_2=|\operatorname{disc}\mathbf Q(\sqrt{J-1728})|$, with $D_2=1$ for a trivial squareclass. There are absolute constants $\epsilon_0,c_*>0$ such that, whenever the original rational cube has $k_3=I$, **every** actual exceptional prime $p>37$, including those with $K_p=I$, satisfies
$
                         D_2\ge c_*p^{4+\epsilon_0}.                 \tag{13}
$
The constant here inherits a Siegel ineffectivity. No integrality, common quotient field or class-number assumption is added. This statement is about the original prime level; it does not substitute a conjectured comparison at $p^h$ for a proved prime-level comparison.

Indeed every prime of $V$ divides $D_2$, since its valuation on $J-1728$ is odd. If $K_p\ne I$, (2) gives
$p\ll(1+D_2)^{1/4-\sigma}$. If $K_p=I$, the rational cube has
$
 U_0=\prod_{q\ge5,\ v_q(J)>0,\ 3\nmid v_q(J)}q=1.
$
The previously proved [R1332, (GQ.2), §§3–4](R1332-original-Gaussian-cubic-difference-removal-and-variable-sign-witness.md) therefore gives
$D_2\gg p^{4+\eta_0}$ for an absolute $\eta_0>0$. Its quadratic field is exactly the actual two-division sign field $\mathbf Q(\sqrt{J-1728})$, not the Gaussian Cartan quotient. That theorem also proves it is nontrivial on this branch. Choose a positive $\epsilon_0$ no larger than both strict exponent savings and decrease $c_*$ to absorb the bounded range. This proves (13).

For clarity, the registered Gaussian input uses the same original $E$. Its conclusion $E[p]\simeq A_t[p]$ compares it with a rational quartic twist of $y^2=x^3-x$. The actual $S_3$ two-division field has cubic conductor dividing two over its quadratic sign field. A genuine three-cycle prime has an odd good-fibre trace on $E$, whereas every such $A_t$ has an even trace because it has a rational point of order two. Thus the difference is nonzero and has absolute value at most $4\sqrt q$. The two-dimensional Artin comparison in R1332 gives a prime $q\ll D_2^{1/2-\eta_1}$ using its stated subconvex estimates. This is the precise already proved input to (13); neither a free choice of Mordell twist nor a uniform rank theorem enters.

Here is a stronger closed consequence than the comparable-prime application of §5. Fix a nonzero signed squarefree integer $c$ all of whose prime factors at least five are $2\bmod3$; factors two and three are allowed. Suppose
$
 [J-1728]=[c\,p_1\cdots p_e],\qquad 1\le e\le4,                       \tag{14}
$
where the $p_i>37$ are distinct **actual exceptional primes** of this one curve and are all $2\bmod3$. Their sizes may be arbitrarily different, and their quotient fields are unrestricted. Then all exceptional primes of this curve are bounded by a constant depending only on $c$. More quantitatively, with absolute constants and the same $\epsilon_0$ after weakening it if necessary,
$
 |c|\prod_{i=1}^e p_i\gg \left(\max_i p_i\right)^{4+\epsilon_0},
 \qquad
 \text{every actual }p\ll (1+|c|)^{1/\epsilon_0}.                     \tag{15}
$
Consequently for fixed $c$ no examples in (14) exist once even the largest selected original prime is sufficiently large. This includes both integral and nonintegral $J$ and requires no extra coefficient prime or bound on any class group.

To prove this, every $q\mid V$ must occur in the squareclass support in (14). Each such $q\ge5$ is $2\bmod3$, so §1 gives $k_3=I$ automatically under the original hypotheses. Let $Q=\max_i p_i$. The fundamental-discriminant formula, including the possible factor at two, gives
$
 D_2\le4|c|\prod_i p_i\le4|c|Q^4.
$
Apply (13) first to the actual prime $Q$. This gives the first inequality in (15) and $Q\ll |c|^{1/\epsilon_0}$. Hence
$D_2\ll |c|^{1+4/\epsilon_0}$. Applying (13) again to any other actual exceptional prime yields its second inequality. Cancellations between the squareclass of $c$ and the product in (14) only decrease $D_2$, so they introduce no exception. The case with no selected prime and fixed such $c$ follows directly from $D_2\le4|c|$.

In particular the fixed-$c$ Nagell-support cases of §5 are completely excluded at large original primes, rather than merely losing an extra prime or a second layer. The more general §5 assumptions $V\le C'X^4$ also close completely: its proof shows that every true pole has even order, so the odd part of $D_2$ above three is exactly $V$ and $D_2\le24V$. Equation (13) contradicts any selected $p_i\ge X$ for sufficiently large $X$. This last observation retains variable $c$ whenever that explicit $V$ bound holds.

These are complete exclusions for the stated original support conditions. General rational cubes with increasing $D_2$, non-Gaussian three-line fields, arbitrary noncube invariants, and the full absolute Serre-uniformity question remain outside this conclusion.


## 同一原对象的依赖核对

root已读全文，核对 R2086 的八二次角色实际四循环输入、R1931 §1 的原旋转域公式、复合邻居的低次数范数乘积，以及实际秩零扭的二同源下降。两个独立推导者亦逐节核对全文。$T$ 上抵消的是同一原几何惯性在四阶角色与真实Cartan二次角色中的值；$U=V/T$ 不含自由选择的辅助素数。短和使用固定Gaussian格的完整变模数，并保留二、三处的全部可能角色；严格指数只用非实四阶角色及其固定非主平方。

实际平方类条件中，正的奇阶接触必进入所写支持；反过来没有把负的奇阶pole漏掉，而是逐项排掉2、3、指定原系数以及全部 $5\bmod12$ 素，才推出 $6P_{\rm all}\mid d_q$。估计 (12) 只用于 $H>1$。整输入保留场与特征关系，不冒称相同分母论证已经支付。$K=I$、一般增长的 $V$ 和单个孤立大系数仍在原开放问题中。
