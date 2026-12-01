# The genuine arithmetic-point Taylor expansion of the complete supersingular elliptic unit on its first division disk

**已证明。** 对原 $E=E_{137}$ 的充分大惰素数 $p$，原未剪最高临界值在权一算术点有一个明确的特征零归一。完整系数展开的一阶恒零。二阶等于同一个原单位在第一分点圆盘上的一个带对数的积分。如果此积分非零，原通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。判据允许任何有限的 $p$ 进估价。本文不知该积分是否在无穷多个 $p$ 处非零。

### The actual arithmetic point

Put $\Phi=\mathbf Q_{p^2}$, $\mathcal O=\mathbf Z_{p^2}$, $q=p^2$, $N=q-1$, $I=\mathbf Q(i)$ and $\Gamma=1+p\mathcal O$. Use the full deformed cohomology of $\mathbf Z_p(1)$, the rank-two free local unit module and the true global elliptic-unit maximal-minor vector from [the integral determinant theorem](R1082-one-highest-critical-value-bounds-the-whole-residual-selmer-group-at-a-supersingular-gaussian-prime.md). Take the $\omega$ branch and the actual weight-one character $\theta=\psi$ of the Gaussian Tate module. We use the convention that the action of $\gamma\in\Gamma$ on Coleman series is pullback by $[\gamma]$. Its moment of index $k$ then transforms under $\gamma^k$. Specialization at $\theta$ gives the conjugate CM Tate character via $\chi_{\rm cyc}/\psi=\bar\psi$. Its usual finite line is the kernel of the genuine weight-one Coates–Wiles row. These are the weight-one comparison and scalar conjugation in the cited theorem. All field dimensions below are over $\Phi$ unless a different field is indicated.

Write $r$ for the $\mathbf Z_p$-corank of the full usual Selmer group of $E$ over $\mathbf Q$. This equals the dimension of the corresponding usual Selmer space over $I$ with coefficients in the conjugate CM Tate character. Indeed restriction to the quadratic field identifies the invariant part of the scalar-unextended Selmer space with the rational Selmer space. The endomorphism $[i]$ interchanges the two eigenspaces of complex conjugation and the two scalar CM idempotents are exchanged by complex conjugation. The integral lattice does not enter this dimension equality. The same argument applies to the dual character. Its local finite space at the single prime over $p$ has dimension one. The Kummer class of a rational nontorsion point maps nontrivially to that space, after projection to either character: its $p$-adic elliptic logarithm is nonzero since its image in the local group has infinite order, and the two components are conjugate. Local Tate duality pairs the finite line in the dual perfectly with the singular quotient of the original representation. Global reciprocity with this rational point therefore proves that **every global relaxed arithmetic class is finite** at $p$. Away from $p$ the comparison with the chosen global complex follows from good unramified and the invariant-free ramified conditions of the determinant theorem. In particular the dimension of relaxed cohomology at $\theta$ is $r$, and $r\ge2$ by the two original rational points.

Let $I_\theta=(\gamma_1-\theta(\gamma_1),\gamma_2-\theta(\gamma_2))$ for two topological generators of $\Gamma$. In the free global two-term representative with $G$ columns and $G-1$ rows, the specialized matrix at $\theta$ has rank $G-r$. Expanding any maximal minor in its constant and positive-degree parts, every term of total degree $<r-1$ vanishes over $\Phi$ by this rank bound. The quotients by powers of $I_\theta$ are $\mathcal O$-torsion-free since translating the parameters presents them as truncated power series rings over $\mathcal O$. Hence all the actual signed maximal minors belong integrally to $I_\theta^{r-1}$. The same is true of the global generator after multiplication by its original Iwasawa unit. This is a statement around $\psi$ itself, beyond reduction at the residual closed point.

### The exact normalization and first division trace

Use the strict coordinate $w$ with $[-p]w=-pw+w^q$, invariant differential $dz$ and $z(w)=w+\sum_{j\ge1}\lambda_{1+jN}w^{1+jN}$. For an actual local unit $u$ write $a_j(u)=[w^{j-1}]d\log u/dw$, $h_j(u)=[z^{j-1}]d\log u/dz$. In the formulas involving $u$ we project onto $\omega$ and extend linearly on scalar tensors. Put
$$
 s=w^N/p,\qquad L(s)=z(w)/w,\qquad
 F_u(s)=\sum_{j\ge0}p^j a_{1+jN}(u)s^j,\qquad
 V(s)=L(s)/(1-s).
$$
Here $F_u(s)dw$ is the projected Coleman differential. The coefficients of $L$ in degree $j$ have valuation at least $j-v_p(1+jN)$ because $z'$ is integral. For $j\ge2$ this is at least $j/2$ for all sufficiently large $p$: for $j=2,3$ the index is prime to $p$, and for $j\ge4$ use $1+jN<p^{j/2+1}$. At any $w_0$ with $w_0^N=p$, the logarithm converges and $z(w_0)=0$ by $[-p]w_0=0$. Its derivative there is $1-q=-N$ by differentiating $z([-p]w)=-p z(w)$. Thus
$$
 L(0)=1,\quad L(1)=0,\quad V(0)=V(1)=1 .
$$
The degree-$j$ coefficient of $V$ for $j\ge1$ is minus the tail sum of the coefficients of $L$ in degrees greater than $j$, of valuation at least $(j+1)/2$. In particular $\log V$ and $V^{-1-NU}$ are defined by convergent series on a common disk of radius $p^{1/4}$ in $s$ for integral weight parameter $U$.

The original one-step Coleman norm equation on invariant logarithmic derivatives yields the **unsplit sphere identity**
$$
 F_u(1)=(p+1)F_u(0).
$$
Indeed sum the pullbacks of $d\log u$ by the $q$ translations by the kernel of $[-p]$. Their sum is $[-p]^*d\log u$. Evaluate in the invariant differential frame at zero. The zero translation contributes $F_u(0)$, and the other $N$ terms together contribute $NF_u(1)/z'(w_0)=-F_u(1)$. The right side is $-pF_u(0)$. This applies to the projected differential by scalar linearity and commutation with tame multiplication.

For $m=p^a$, $a\ge1$, put $k=1+Nm$ and
$$
 A_m(u)=\frac{p^{m-1}h_k(u)}{\binom{qm-1}{m-1}} .
$$
The binomial denominator is a $p$-unit by Lucas. Set $b_j(U;u)=[s^j]F_u(s)V(s)^{-1-NU}$. The change-of-residue formula $h_k(u)=[w^{k-1}](w/z(w))^k\,d\log u/dw$ gives the following exact expression:
$$
 p A_m(u)=q b_0(m;u)+\sum_{1\le j\le m} b_j(m;u)
 \prod_{h=1}^{j-1}\frac{1-m/h}{1-qm/h}.                         \tag{1}
$$
The binomial with $j=0$ contributes $q$. All factors in the displayed product are units since $1\le h<m=p^a$.

For any fixed $b\ge0$ the right side of (1) has an asymptotic Taylor expansion along $m=p^a$ through degree $b$, with error of valuation at least $(b+1)a-O_b(1)$. Its $n$-th coefficient is the coefficient of $U^n$ obtained by replacing $m$ by $U$ and extending the sum in $j$ to infinity. To check this directly, coefficients of $b_j(U;u)$ in $U$ have valuation at least $j/4-O(1)$ by the overconvergent bounds just proved. The degree-$n$ coefficient of the finite rational product for $j\le m$ has valuation at least $-n\lfloor\log_p(j)\rfloor$. Its Taylor remainder at $m$ has valuation at least $(b+1)(a-\lfloor\log_p(j-1)\rfloor)$ when $j>1$, by expanding every denominator geometrically. The lower bound $j/4-(b+1)\log_p(j)$ is bounded below independently of $j$. The tails $j>m$ in each fixed Taylor coefficient are exponentially small in $m$. This proves the expansion, with no assertion that its entire formal Taylor series has positive radius. It gives in particular, on every physical local column,
$$
 A_0(u):=\lim_{a\to\infty}A_{p^a}(u)
 =\frac{(q-1)F_u(0)+F_u(1)/V(1)}p=(p+1)a_1(u).                \tag{2}
$$

### The orders forced by usual cohomology

Choose a chain-level localization into the free local module, giving columns $u_i$. For $k=1+Nm$ each $A_m$ transforms by $\gamma^k$ on $\Gamma$. Therefore the value at the original full unit $g$ is the sum of the $A_m(u_i)$ times the entries of the true global vector evaluated at $\gamma\mapsto\gamma^{1+Nm}$. The latter specialization is analytic in $m$ on a disk around zero and at $m=0$ it is the actual arithmetic point. By the $I_\theta$ estimate, all vector terms have order at least $r-1$. Their degree-$(r-1)$ coefficient is killed by the specialized global differential, by taking this coefficient in the global cocycle identity. It is a true global relaxed class. Its image under the constant row (2) vanishes by the arithmetic-point reciprocity argument above. Consequently every asymptotic coefficient of $A_m(g)$ of degree less than $r$ vanishes **over $\Phi$**. This uses the unit in the original determinant with the variable specialization, so introduces no choice of an auxiliary global Euler system. In particular $a_1(g)=0$ and $F_g(1)=0$ exactly. For $r\ge3$, the second coefficient vanishes exactly as well.

### The physical first two coefficients

Write $B(s)=F_g(s)/V(s)$. Since $B(0)=B(1)=0$, the function $D(s)=B(s)/(s(1-s))$ is overconvergent on a disk strictly larger than the closed unit disk. Use the following normalized scalar integrations on such a power series, extended termwise:
$$
 \int_0^1 s^j ds=\frac1{j+1},\qquad
 \int_0^1 s^j\log s\,ds=-\frac1{(j+1)^2},\qquad
 \int_0^1 s^j\log(1-s)\,ds=-\frac{H_{j+1}}{j+1}.
$$
Here $H_j=\sum_{i=1}^j1/i$, $H_0=0$. These endpoint conventions make every integral below an explicit convergent $\Phi$-number. In particular no individually divergent integral at one nonzero torsion endpoint is needed. Logarithms of $V$ are the convergent power series just constructed.

The constant coefficient of (1) vanishes. The linear coefficient of its product factor is $N H_{j-1}$. The linear variation of $V^{-1-NU}$ sums to zero since $V(1)=1$. For any overconvergent $B(s)=\sum b_j s^j$ vanishing at both endpoints,
$$
 \sum_{j\ge1} b_j H_{j-1}=-\int_0^1 D(s)\,ds.
$$
Thus the coefficient of $m$ in $A_m(g)$ is $-N\int_0^1 D(s)\,ds/p=0$.

For the quadratic coefficient the product in (1) contributes
$$
 \tfrac12 N^2 H_{j-1}^2+\tfrac12(q^2-1)H_{j-1}^{(2)},
 \qquad H_j^{(2)}=\sum_{i=1}^j i^{-2}.
$$
The identities
$$
 \sum b_j H_{j-1}^{(2)}=\int_0^1 D(s)\log s\,ds,\qquad
 \tfrac12\sum b_j\big(H_{j-1}^2+H_{j-1}^{(2)}\big)
   =\int_0^1 D(s)\log(1-s)\,ds
$$
follow on writing $B(s)=\sum b_j(s^j-s)$ and summing the indicated polynomial moments. The cross term from $V^{-1-NU}$ is $N^2\int_0^1D(s)\log V(s)\,ds$, and its unmixed quadratic term contributes zero at $s=1$. We obtain the exact limit
$$
 \boxed{\displaystyle
 \lim_{a\to\infty}\frac{A_{p^a}(g)}{p^{2a}}
  =\frac1p\int_0^1 \frac{F_g(s)}{sL(s)}
    \big\{N\log s+N^2\log(1-s)+N^2\log V(s)\big\}\,ds .}       \tag{3}
$$
The integrand with its curly bracket removed is $D(s)$. Equivalently it is the first-division disk integral $N^3p^{-1}\int_0^{w_0} (d\log g)_\omega\,\log z(w)/z(w)$ with the conventions just displayed under $s=w^N/p$, $\log p=0$ and $w_0^N=p$. Equation (3) defines this notation independently of a torsion-vector choice. It retains the original full $2,137$ marked divisor, Lubin–Tate differential and complete $p$-division trace. A nonzero value of (3) gives $r\le2$. The original rank is two, so the usual $p$-primary Tate–Shafarevich group is then finite by cofiniteness of its Selmer quotient. This argument does not give a prime-frequency estimate or assert that the finite group is trivial.
