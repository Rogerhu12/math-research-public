# R2791 — Five integer sums of linearly bounded Hecke indices and a common rational projector with controlled height

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-five-integer-sums-of-linearly-bounded-hecke-indices-and-a-common-rational-projector-with-controlled-height.md)。以下保留全部证明正文。

# Five integer sums of linearly bounded Hecke indices and a common rational projector with controlled height

Use the fine rows $X\le q\le2X$, the original old $K$-CM space $V_q$, and its rational complement $W_q$ from [the five-prime projection theorem](../notes/2026-12-12-five-good-primes-and-one-integer-hecke-denominator-for-every-native-row-in-a-moving-window.md), with $K=\mathbf Q(\sqrt{-3})$. Write $e=\dim V_q=O_N(1)$ and $d=\dim W_q=O_N(q)$. A pair $(q,t)$ requires $t\mid q-1$ and $a_q(B)\not\equiv\pm2\bmod t$ for $B=E_{2025}$. At sufficiently large $t$ its true original summand of $F_q$ is given by [the residual CM isolation theorem](../notes/2026-12-12-a-single-residual-cm-condition-isolates-the-original-row-at-eighty-nine-and-gives-nonuniform-prime-limits-at-every-depth.md). Here $t$ may itself occur as a good **modular Hecke index**, since $t\nmid Nq$.

There is a constant $C_N$ and a set of five integer coefficient arrays on the pool
$$
       \mathcal J_X=\{r^j:\ r\text{ prime},\ r\nmid N,\ j=1,2,\ r^j\le 2C_NX\},
$$
where the bound is imposed on each index retained, with the following properties. Each entry has absolute value at most $\lceil2X\rceil$. At row $q$ omit its own level prime and any of its multiples from the pool. Form
$$
       S_{j,q}=\sum_{n\in\mathcal J_X,\ q\nmid n} z_{j,n}T_n
                     \qquad (1\le j\le5).
$$
For all pairs at once with $t\ge X^{2/5+\epsilon}$ these five sums separate **every** embedded complementary eigenpacket from **every** embedded old $K$-CM eigenpacket modulo $t$. Uniform independent integer entries from $1$ through $\lceil2X\rceil$ achieve this with probability $1-O_{N,\epsilon}(X^{-5\epsilon})$. Thus the testing indices have a deterministic linear size bound without requiring estimates for least primes in the complementary representation fields. The arrays are shared by the whole window, with just the indicated omission at the row level. The number of individual prime indices in each array is allowed to grow with $X$.

For each row where the separation holds, a nonzero integer $g_q$ and an integer polynomial $P_q$ in its permitted operators satisfy
$$
       P_q|_{W_q}=0,\qquad P_q|_{V_q}=g_q I,\qquad
               t\nmid g_q\quad\text{at every stated pair}.
$$
They can be taken with
$$
       \deg P_q\le de,\qquad
       \log\max(2,g_q,\|P_q\|_1)\ll_N q\log(2X),                         \tag{1}
$$
where $\|P_q\|_1$ is the sum of absolute values of its integer coefficients **after** expanding the five sums into the individual $T_n$. The rational operator $P_q/g_q$ is the exact old $K$-CM projector. At a pair also satisfying $t\nmid a_q(B)$, the old trace formula gives the original self reading
$$
      d_q=-\frac{D_q}{a_q(B)g_q}\,a_1(P_qF_q)\pmod {t^h},
                     \qquad t^h\mid q-1.                                \tag{2}
$$
The projection uses only correspondences away from $Nq$. On translating their products to Fourier coefficients for arbitrary old nebentypus, the fixed old diamond operators in the Hecke relations must be retained.

## A separating index of size at most $C_Nq$

Let $f$ be a normalized primitive constituent of $V_q$, hence old at $q$, and $g$ one of $W_q$, possibly new at $q$. Select the coefficient embeddings above $t$. They cannot have isomorphic residual systems at an eligible pair: the former is irreducibly induced from $K$, the latter is not. Normalized primitive forms may be used also in the presence of degeneracies, since their eigenvalues at good indices are unchanged.

Deplete both forms at every old prime dividing $N$, an operation of bounded old level independent of $q$. Concretely the deletion of all coefficients of indices divisible by $\ell$ is $1-V_\ell U_\ell$ after adding $\ell$ to the level if necessary. These forms have a common level $\Gamma_1(N')\cap\Gamma_0(q)$ for a fixed $N'$ supported on the old primes, upon using the old degeneracy if necessary. Their coefficients at indices prime to $N$ are unchanged. Denote them by $f^\circ,g^\circ$. Take a weight-two Sturm bound $B_q\le C_N q$ at the common level. For large $q$ it satisfies $B_q<q^2$. Compare $g^\circ$ with
$$
                  f^\circ+(a_q(g)-a_q(f))V_q f^\circ .
$$
The two forms can be compared on the stated common subgroup since $f$ is old at $q$ and its primitive level omits $q$.

Suppose the eigenvalues agree on every prime and prime-square index at most $B_q$ coprime to $Nq$. They then agree at every integer $n\le B_q$ prime to $Nq$. Use multiplicativity and the prime-power recurrence. When $r^2\le B_q$, the two first values determine the recursion coefficient $r\varepsilon(r)=a_r^2-a_{r^2}$ modulo $t$, including $r=t$. When $r^2>B_q$ only the first value at $r$ can enter. At $n=qu\le B_q$, $q\nmid u$ and $u<q$. The prime-to-$N$ coefficients of both forms in the comparison now equal $a_q(g)a_u(g)\equiv a_q(g)a_u(f)$. Indices with an old prime divisor are zero on both sides. Sturm gives congruence of the two entire forms, even if their original nebentypus differed. At every good prime away from $Nqt$ this gives equal residual Frobenius traces, contradicting the distinct semisimple systems by Chebotarev and Brauer–Nesbitt (determinants also follow from traces of squares in odd characteristic). This proves the existence of a separating pool index for each pair of embedded packets. In particular the bound avoids testing the unknown self coefficient at $q$ or any of its multiples.

## Five bounded integer combinations

Fix a complementary and a target residual tuple at one pair $(q,t)$, and a separating index from the preceding argument. Condition on all coefficients of one random sum except the integer at that index. Equality of the two resulting eigenvalues imposes at most one residue on this integer modulo $t$, even if the eigenvalues lie in an extension field. Since $t\le q-1\le2X$, its probability is at most $2/t$. Five independent arrays cost at most $(2/t)^5$. There are $de=O_N(q)$ pairs of embedded eigenpackets, counting degeneracies if desired. Each $q$ in the window has at most two prime factors of $q-1$ larger than $X^{2/5+\epsilon}$. Hence the total number of tuple pairs to consider is $O_N(X^2)$ and the union bound proves the probability estimate. Only finitely many fixed old exceptions are omitted by increasing $X$.

## A single integer for all residual tests

Use formal variables $Y_1,\ldots,Y_5$ and put $S(Y)=\sum_jY_j S_{j,q}$. The two characteristic polynomials on $W_q$ and $V_q$ belong to $\mathbf Z[\mathbf Y,U]$, by rationality and invariant integral lattices for the good operators. Set
$$
 K(Y,U)=\det\nolimits_{W_q}(U I-S(Y)),\qquad
 R(Y)=\det\nolimits_{V_q} K(Y,S(Y)).
$$
Thus $R$ is homogeneous of degree $de$ in $Y$, and is, up to the convention for sign, the resultant of the two characteristic polynomials. Over a common splitting field
$$
        R(Y)=\prod_{\beta\in V_q,\ \nu\in W_q}
                     \left(\sum_jY_j(s_j(\beta)-s_j(\nu))\right),
$$
where the indexing is by simultaneous embedded eigensystems with multiplicity, and $s_j$ is the eigenvalue of the $j$th sum. The gcd $g_q$ of its integer coefficients, chosen nonnegative, is divisible by $t$ exactly when at least one pair agrees on all five sums after reduction. This uses factorization as a formal polynomial over the algebraic closure, independent of the number of elements in the residue field. In particular $g_q>0$ and is a unit at every separated pair. A row with no stated pair need not satisfy the separation conclusion.

To obtain the operator itself, let $E_j(Y)$ be the $j$th elementary symmetric function of the eigenvalues of $K(Y,S(Y))$ on $V_q$; $E_0=1$, $E_e=R$. These are integer polynomials. Write $U_0=K(Y,S(Y))$ as an operator on the full space. It vanishes on $W_q$, and Cayley–Hamilton on $V_q$ gives
$$
      U_0 \sum_{j=0}^{e-1}(-1)^j E_{e-1-j}(Y)U_0^j
                               = R(Y) I\quad\text{on }V_q .
$$
It is zero on $W_q$. Each coefficient on the left is an integer polynomial in the individual permitted Hecke operators of degree at most $de$. Taking a Bézout combination of the coefficients of $R$ and the matching combination on the left proves the projector assertion. If the complement is empty the identity projector suffices.

For the height let $H=C'_N(2X)^{5/2}$ with a sufficiently large constant. The coefficient norm in the $Y$ variables of each eigenvalue of $S(Y)$ at any archimedean embedding is at most $H$. Indeed each integer entry is $O(X)$, $|a_r|\le2\sqrt r$, $|a_{r^2}|\le3r$, and $\sum_{r\le C_N2X}\sqrt r=O_N(X^{3/2})$, while $\sum_{r^2\le C_N2X}r=O_N(X)$. The formal $S(Y)$ itself as a polynomial in the Hecke operator variables and $Y$ has coefficient norm $O_N(X^2)\le H$. By the eigenvalue factorization $K(Y,S(Y))$ has coefficient norm at most $(2H)^d$ in those variables. The bound follows by applying the triangle inequality to $\prod_\nu (S(Y)-s_\nu(Y))$ in any splitting embedding. Similarly $\|E_j\|_1\le\binom ej(2H)^{dj}$. The entire left side of the Cayley–Hamilton identity has coefficient norm at most $2^e(2H)^{de}$, and $\|R\|_1\le(2H)^{de}$.

There are at most $\binom{de+4}{4}$ coefficients of $R$. For integers $b_1,\ldots,b_M$ of size at most $H_0$ with nonzero gcd, choose a nonzero $b_1$. Modulo $|b_1|$ the gcd belongs to the subgroup generated by the others. Choose their Bézout multipliers centered modulo $|b_1|$ and solve for the multiplier of $b_1$ exactly. Every multiplier then has absolute value at most $1+MH_0$, including when $|b_1|=1$. With $H_0=(2H)^{de}$ this gives (1), since $e$ is bounded and $d=O_N(q)$.

The actual modular correspondences in a monomial of this polynomial have product of indices at most $(2C_NX)^{de}$. The standard Hecke product formula may introduce an old diamond factor; one can equivalently evaluate on the finitely many old nebentypus components before applying (2). The estimate concerns the height and prime-index sizes of an exact integral spectral separation. It does not imply that the projected value on the particular angular form is nonzero.
