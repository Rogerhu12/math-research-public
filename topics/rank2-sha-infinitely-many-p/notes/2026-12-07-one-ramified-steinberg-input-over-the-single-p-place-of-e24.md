# An independent ramified first input over the single $p$-place of the original $E_{24}$ field

Fix $K=\mathbf Q(\omega)$, $\delta=1+2\omega$, $E':y^2=x^3-648$, $A=E'[72]$, $W=y^2/x^3$, and $m=\operatorname{div}U$ as in [the two-mark identity](2026-12-07-two-independent-steinberg-marks-for-the-native-e24-tame-pairing.md). The function $U$ is rational over $\mathbf Q$, $m_{-T}=-m_T$, $U(O)=1$, and the traces of its divisor and the norms of its function by either $E'[2]$ or $E'[\delta]$ vanish additively and equal $1$ multiplicatively. The $432$-point orbit and all six rotations are retained. Write $[f](P)=\prod_T f(P-T)^{m_T}$ and $U_R(P)=\prod_{\epsilon\in\mu_6}U(P-\epsilon R)$ where $R$ is the transform of $(6,18)$ on $E_{108}$ to $E'$. Its six-point fibre has $W=3/2$ and is defined over $\mathbf Q$.

## Return with a second mark of conductor $72$

For two independent elliptic variables there is one rational-function identity
$$
 \prod_T\left(1-\frac{W(X-T)-r}{W(Y)-r}\right)^{m_T}
     =U(X)^3\prod_{\epsilon\in\mu_6}U(X-\epsilon Y).                \tag{1}
$$
The factors depending only on $Y$ cancel. The zero divisor of the difference comes from the six graphs of $\epsilon$ under the quotient map $W$; the $X$-pole contributes $3m$ by the $\delta$-trace. These divisor computations hold on the two-dimensional product, including where the graphs meet. At $X=O$ and generic $Y$, opposite marks on the left and opposite $\epsilon$ on the right give constant one.

Let $p$ be a good inert prime, $q=p^2$, $M=q-1$, and let $P_m$ be a primitive $\mathcal O_K/p^m$-generator. For a primitive $Q\in A$ and fixed $a\in(\mathcal O_K/p^m)^\times$ put $Y=[a]P_m+Q$. Evaluate $X=[c]P_m+d+Z$ with $d\in A$, $c\in\mathcal O_K/p^m$ and independent variable $Z$. For each $c,d$, applying the Steinberg relation term by term gives
$$
 \sum_Tm_T\left\{W(X-T)-r,\;1-\frac{W(X-T)-r}{W(Y)-r}\right\}
 =\left(3+\sum_{\epsilon}\tau_{(\epsilon a,\epsilon Q)}\right) C(c,d), \tag{2}
$$
where $C(c,d)=\{W(Y)-r,U([c]P_m+d+Z)\}$ and translations subtract their index. This identity uses each actual argument before taking the sum.

The operator on the right of (2) is invertible on this **whole native array** integrally at every sufficiently large $p$. To see this, extend coefficients by the prime-to-$p$ roots of unity for $A$. In the additive character $\vartheta$ of $A$, the augmentation on the $p$-group coordinate is
$$
 3+\sum_{\epsilon}\vartheta(\epsilon Q)
     =(1+u+v)(1+u^{-1}+v^{-1}),
 \qquad u=\vartheta(Q),\quad v=\vartheta(-\omega Q).
$$
Indeed the differences of $0,Q,-\omega Q$ give all six rotations. Over the complex numbers the vanishing condition is $\{u,v\}=\{\omega,\omega^2\}$. Since $Q,-\omega Q$ are an integral basis modulo $72$, such a $\vartheta$ has order three. These components are absent: the full sum over translations by $E'[2]$ of $C$ is zero by the exact norm of $U$. Every remaining augmentation is a nonzero fixed algebraic integer, hence a unit for all but finitely many $p$. In the group algebra of the remaining finite additive $p$-group, a unit augmentation gives an integral inverse by reduction modulo $p$ and nilpotence. The sum of the good idempotents and the inverse there descend under Galois. This procedure allows $Q$ on the original primitive conductor where the unrestricted positive average over $E'[72]$ would kill the native divisor.

One may specialize at $Z=O$ after the inversion. If an intermediate entry has a zero or pole, take its leading unit for a single local parameter. This is a multiplicative specialization on symbols: when $h$ has a pole, the resulting Steinberg relation is $\{u,-u\}=0$; otherwise one obtains an ordinary Steinberg relation or a slot $1$. At the desired indices $d=O$ and $c=p^{m-1}$ no regularization of $U$ is needed. Taking the independent sum over primitive $Q$ with coefficients $m_Q$ now gives $\{[W-r]([a]P_m),U([p^{m-1}]P_m)\}$; reversing all the $Q$ in (2) or changing the overall signs implements the convention $P-Q$. The choices $r=3/2$ and $r=0$ have $[W-3/2]=U^3U_R$ and $[W]=U$ by the [rank-one fibre](2026-12-07-the-rank-one-steinberg-fibre-and-its-primitive-valuations-for-e24.md). Subtraction leaves **precisely**
$$
               \{U_R([a]P_m),U([p^{m-1}]P_m)\}.                    \tag{3}
$$
Both slots in (3) are in $L_m=K(E'[p^m])$. This field has one place over $p$: on inert good CM reduction inertia already supplies the full Lubin–Tate units modulo $p^m$. The intermediate labels are justified over the fixed tame splitting extension. To descend the identities of symbols, restrict and corestrict; the degree of the added tame field divides a fixed integer and is a $p$-unit for the primes in question. At level $m$ choose independent Teichmüller reindexings in $a$ and $c$ to project to $(e_p,e_1)$, where $e_j=M^{-1}\sum_\zeta\widetilde\zeta^{-j}\sigma_\zeta$. In particular there is no extraneous character at an auxiliary split conductor and no sum over extra $p$-places.

## A fixed nonzero first coefficient

The following nonzero algebraic number occurs before any variation of $p$:
$$
                         (D\log U_R)(O)\ne0.                         \tag{4}
$$
Indeed $(D\log U)(O)=0$ by the original $E_{24}$ central mass. On the normalized $E_1$ frame of [R1257](../results/R1257-one-native-e24-weight-and-four-complete-partial-fourier-comparisons.md), differentiating $[W-3/2]$ at $O$ and summing the six rotations gives
$$
 (D\log[W-3/2])(O)=72\sum_{T\in\mathcal P}\frac{y_T}{x_T(2-x_T^3)} .
$$
Here $W'= -6y/x^4$, the argument of the logarithmic derivative is $-T$, and $\sum_{j=0}^5m_j\epsilon^{-j}=6$. The original nonzero change of Néron tangent in passing to $E'$ does not affect (4). The [finite certificate](../scripts/e24-rank-one-full-derivative.js) uses the same $432$ points as R1257. At $71$ it finds no vanishing denominator, and the sum **before** multiplication by $72$ is $5+10\omega\ne0$. The fixed fibre calculation and this one reduction prove (4) in characteristic zero.

## What the fixed ramified input sees at every higher layer

Write $\Phi=K_p$, $\Phi_m=(L_m)_p$, use the strict Lubin–Tate parameter $[-p]Y=Y^q-pY$ and choose compatible $\pi_m$ with $[-p]\pi_m=\pi_{m-1}$. At the first layer $\pi_1^M=p$. A different primitive generator acts by a unit on the indicated graded lines; fix the same one in all formulas, using $S=[(-p)^{m-1}]P_m$ if necessary (the sign only changes the odd second slot). At every sufficiently large inert $p$, (4) gives a nonzero grade-one entry of $e_pU_R(P_m)$ after the external unramified scalar extension $\mathcal O=\mathbf Z_{p^2}$. More precisely, in $k\otimes_{\mathbf F_p}\mathbf F_{p^2}$, $k=\mathbf F_q$, the identity evaluation of the external coefficients kills the physical $\pi_m$ term of $e_p$, while their Frobenius evaluation retains it. Its coefficient is the reduction of $(D\log U_R)(O)$ in the chosen strict tangent. This is also immediate from the $e_1$ grade-one reading by applying Frobenius **only to the external coefficients**.

The norm to the first layer preserves this nonzero grade-one term. Indeed a step down has monic equation $Y^q-pY-\pi_{i-1}$. Modulo $\pi_{i-1}^2$ the norm of an integral series $1+cY+\cdots$ is $1+c^q\pi_{i-1}$. This follows by taking its resultant with $Y^q-\pi_{i-1}$ in the characteristic-$p$ quotient: all terms of degree at least two go to zero. Equivalently apply the same computation to the convergent factorization in factors $1+c_jY^j$. Iteration raises coefficients to $q$-powers, preserving $k$ and respecting both external coefficient embeddings.

Consequently, suppose for some $k_0\ge1$ that $e_1U(S)=p^{k_0-1}v$ in the local completed group with coefficients, and that the reduction of $v$ is nonzero in the deep Kummer line of [R1252](../results/R1252-an-exact-selmer-bound-from-the-native-tame-coordinates.md). For every $m\ge k_0$ one then has the **actual nonzero symbol**
$$
           (e_pU_R(P_m),e_1U(S))_{p^{k_0},\Phi_m}\ne1.              \tag{5}
$$
Here $p^{k_0-1}$ denotes a power on units, and the finite symbols are extended bilinearly to $\mathcal O/p^{k_0}$. Indeed the left side reduces to the mod-$p$ symbol of $(e_pU_R(P_m),v)$ by the compatibility of Hilbert symbols. The norm formula just proved reduces this to the first-layer pairing. In the latter the deep line has unit-filtration degree $p(p+1)-1=M+p$ and its Kummer character has break one. Thus it defines a nonzero functional on the grade-one quotient. Local duality and inertia equivariance put its dual on exactly the $e_p$ grade-one line, of dimension one over $k$. In terms of the two embeddings the deep $e_1$ at physical degree $M+p$ is in the Frobenius component (the physical action is $\zeta^p$), as is the grade-one $e_p$ in (4). The two contributing components therefore agree. This proves (5) without asserting that the unextended physical $e_p$ fixes the $\pi_m$ coefficient. The assumption on $v$ is substantive; (5) detects that original digit if present.

For all $m\ge k_0$ the field $L_m$ contains $\mu_{p^{k_0}}$ by the Weil pairing. Global reciprocity therefore equates the local invariant in (5) with minus the sum at non-$p$ places of the **same two global arguments**. One includes all primes dividing the numerator or denominator of $U_R([a]P_m)$, with their multiplicities and projected coefficients. At every good place away from $p$ the original $U(S)$ is a unit: its $p$-primary reduction misses all primitive $72$-marks. At primes over $2,3$ pass to fixed potential good reduction. Supersingularity collapses the whole $8$-part or $9$-part; every fibre of the surviving component has total signed multiplicity zero by the top-conductor primitivity of both $w,w^{-1}$. No mark reduces to $O$, so $U(O)=1$ fixes the constant reduction to one. Hence $U(S)$ there is $p$-divisible at every depth, including before the fixed prime-to-$p$ descent. Finitely many other primes of vertical coefficients may simply be included in the sum. A primitive divisor theorem locates ramification of the first slot; the formula for a tame Hilbert symbol still requires the residue of the original second slot there. Neither (4) nor reciprocity alone proves that this sum is nonzero for infinitely many varying $p$.
