# R2119：以同一个原 Frobenius 同时筛选预定纯三次相位

**覆盖校准（旧界，不计新增大素数消费者）：** 本文限定的实际二分域 $F=\mathbf Q(\sqrt[3]p)$，对全部原 Cartan 商及全部有理分母，已由 R2087、R1318、R1947/R2065 给绝对异常素数上界。本文必要条件仍成立，但这整个分支不是待关闭的无界 $p$ 余支；[完整前提核对及接续纠正](../notes/2026-12-09-the-prime-only-pure-cubic-field-is-an-already-bounded-branch.md)。

**状态：已证明的实际有限域必要条件；不假定所需辅助素数存在，也未断言所有候选必排空。** 会话 Astra-serre-272e3495-20261206。取无 CM 原 $E/\mathbf Q$，$p>37$ 异常、已达 $n=p^a$，实际二分三次域 $F=\mathbf Q(\theta)$、$\theta^3=p$。以下不使用 Jacobian 秩或任何因子的中心值。输入为[纯三次二进制单位定理](R2119-a-dyadic-unit-test-in-the-true-pure-cubic-two-division-field.md)的实际恒等式：
$$
 w=\frac{(1+s\theta)^3}{1+ps^3},\quad
 J=\frac{6912ps^3}{(1+ps^3)^2},\quad
 w^h=\kappa^\nu\epsilon^m\beta^n,                                    \tag{A}
$$
其中 $s\in\mathbf Q^\times$，$h=h_F$ 与 $p$ 互素，$Nw=N\kappa=N\epsilon=N\beta=1$，$\kappa,\epsilon$ 在 $2$ 外为单位。由原自己的 $p$ 进深度，有限相位方程为 $mU+\nu V\equiv0\bmod n\Lambda$；$U=\log\epsilon$、$V=\log\kappa$、$\Lambda=\mathbf Z_p\theta+\mathbf Z_p\theta^2$，$\delta=\max\{d:U\in p^d\Lambda\}$。$0\le\nu\le4$ 且 $m$ 只需模 $n$。

取 $3he\equiv1\bmod n$，先定
$$
 D=(\kappa^\nu\epsilon^m)^e,\qquad
                    1+s\theta=rDZ^n,\quad r\in\mathbf Q^\times,\ Z\in F^\times. \tag{B}
$$
第二式直接在 $F^\times/(\mathbf Q^\times F^{\times n})$ 中由 (A) 取 $3h$ 的逆得到。$ND=1$。令 $L=F(\zeta_3)$，下标 $i$ 表示三个嵌入，$A_i=\theta_iD_i$。取迹给 $\sum_iA_iZ_i^n=0$，从而
$$
 x=-\frac{A_1}{A_3}(Z_1/Z_3)^n,\qquad
 1-x=-\frac{A_2}{A_3}(Z_2/Z_3)^n.                                 \tag{C}
$$
这些是实际标记的 Legendre 比，下面也直接核对。所用原商分歧支持及一次 Frobenius 的好化原理与 [R2041](R2041-all-original-cartan-quotients-and-removal-of-cubic-denominator-primes.md) 相容，但此处检验值完全在同一个原 $E$ 上读取。

### Testing every surviving twist against the actual Frobenius at auxiliary rational primes

Use (A)–(C) and let $K$ be the actual quadratic Cartan quotient field. In fact

$$
                       K\in\{\mathbf Q(\sqrt{-1}),\mathbf Q(\sqrt{-2}),
                                   \mathbf Q(\sqrt{-3}),\mathbf Q(\sqrt{-6})\}.
                                                                    \tag{20}

$$
To verify this directly, (A) gives $J-1728=-1728(1-p s^3)^2/(1+p s^3)^2$. At any $l\ge5,\ l\ne p$ its valuation is even. In the potentially multiplicative case the Tate inertia is scalar on $E[p]$, as the unipotent part cannot lie in the prime-to-$p$ residual normalizer. In the potentially good case the prime-to-$l$ goodization inertia in characteristic $l\ge5$ is cyclic of order $1,2,3,4$ or $6$, acts with determinant one, and is seen faithfully on $E[p]$. The order $1,2,3,6$ cases lie inside the Cartan: $-I$ is central and odd order maps trivially to the quadratic quotient. Order four in this tame case requires the minimal discriminant valuation to be $3$ or $9$, hence $v_l(J-1728)=2v_l(c_6)-v_l\Delta_{\min}$ odd, which was excluded. At $p$ the rotation field is unramified by the original own-prime inertia theorem. The rotation field is imaginary, proving (20).

For any fixed putative twist $D$ in (B), and simultaneously for every rational prime

$$
                 q\equiv-1\bmod24,\qquad q\equiv1\bmod n,\qquad
                                    4q<n^2,                          \tag{21}

$$
the following finite test is necessary. Let $D_q\in\mathbf F_q^\times$ be its reduction at the unique degree-one place of $F$ above $q$. Such a place exists since $q\equiv2\bmod3$ and cubing permutes $\mathbf F_q^\times$; the other two embeddings are interchanged by $q$-Frobenius. There must exist

$$
  u\in D_q^{-3}(\mathbf F_q^\times)^n,\qquad
  1-4u\ \text{zero or a nonsquare in }\mathbf F_q,
  \qquad 256(1-u)^3/u^2\ \text{supersingular in characteristic }q. \tag{22}

$$
There are at most $(q-1)/n$ candidates before either of the last two conditions. Supersingularity here can equally be tested by evaluating the Legendre Hasse polynomial at a root of $z^2-z+u$. Both the curve $D$ and the solution $m\bmod n$ of the phase equation have to be the same across all $q$. If the test fails for each surviving twist (with possibly different failing $q$), the original level is excluded. This uses (21) only when a prime in that range exists.

Indeed every field in (20) is inert at $q$, since $q=-1\bmod24$. The determinant on an unramified Frobenius is $q$. At a potential Tate pole its residual trace, up to a quadratic sign after good semistable twist, would be $q+1\equiv2\bmod p$, whereas the outer normalizer coset has trace zero. Thus $J$ is integral at $q$. More explicitly one may evaluate on a lift of Frobenius of a totally ramified extension giving split Tate up to an unramified quadratic twist: the rotation sign stays negative. In the potentially good case there is likewise a totally ramified extension giving good reduction, since $q>3$: for a short minimal model adjoin a suitable twelfth root of a uniformizer and scale by its $v_q\Delta_{\min}$-th power, leaving a unit discriminant and integral coefficients (by potential good reduction). Its residue field is $\mathbf F_q$. The corresponding good Frobenius is still outer on the original $E[p^a]$, so its integral trace is $0\bmod n$; by $2\sqrt q<n$ it is zero. In particular $\bar J$ is supersingular. Neither an arbitrary sign nor an unverified Frobenius lift of a ramified character enters this argument.

At $q$ all three $1+s\theta_i$ have equal valuation: if $s$ is a unit and one has positive valuation, (1) would have a pole; if $v_qs\ne0$ the equality is immediate. Thus the conjugate coordinates $Z_i$ of (B) have equal valuation as well. Order the embeddings so that the third is the rational residue embedding; the other two are interchanged by Frobenius. In (C) one has $x^q=1-x$ in the residue field. Moreover this $x$ is a true Legendre ordering. For $r_i=\theta_i-s\theta_i^2$, the cyclic differences $r_2-r_3,r_3-r_1,r_1-r_2$ are proportional to $\theta_i(1+s\theta_i)$ with one common factor, and these in turn are proportional to $A_i Z_i^n$. Hence $u=x(1-x)$ belongs to $\mathbf F_q^\times$, $\bar J=256(1-u)^3/u^2$, and the discriminant of $z^2-z+u$ is either zero or a nonsquare. Over the degree-one completion

$$
      u=\frac{A_1A_2}{A_3^2}
          \left(\frac{Z_1Z_2}{Z_3^2}\right)^n
        =D_3^{-3}\left(\frac{N_{F/\mathbf Q}Z}{Z_3^3}\right)^n .

$$
Here $N(\theta D)=p$ and $\theta_3^3=p$. Taking residues gives (22). Alternatively $u=1/w_3$ by (A) and the coordinate differences. Multiplying $D$ by an $n$-th power changes (22) by no more than an $n$-th power. The particular representatives (B) all have norm one.

There is a form free of any fundamental-unit coordinate at $\nu=0$ when $a>\delta$. Put $n'=p^{a-\delta}$. By the zero-phase global-power conclusion of the pure-cubic unit theorem, $u=\lambda(1-\lambda)$ is an $n'$-th power in the rational completion at $q$; this also follows from $u=1/w_3,\ w\in F^{\times n'}$. Thus (21),(22) hold with $n'$ and $D_q=1$. For instance let $p\equiv11\bmod12$ and suppose $q=2p+1$ is prime. At every such original nonintegral input with $a>\delta,\nu=0$,

$$
 q\mid\operatorname{num}(s)\operatorname{den}(s)
 \quad\text{or}\quad
 \left(\frac5q\right)=-1\ \text{and } j=2048
                     \text{ is supersingular at }q.                 \tag{23}

$$
Indeed one can use the power $p$, so that $u=1$ or $-1$. The first gives $\bar J=0$ and hence $q\mid\operatorname{num}(s)\operatorname{den}(s)$ by (A), with no cancellation since $q\ne2,3,p$ and it is not a pole. The second has discriminant $5$ and gives $\bar J=2048$. In particular for $p\equiv59\bmod60$ and $q=2p+1$ prime it is the first alternative that is forced, as then $q\equiv4\bmod5$ and $(5/q)=+1$. The conclusion tests the actual coefficient data independently of any assertion about the infinitude of such prime pairs. For a nonzero dyadic phase the two values instead lie in the fixed pair $\{\pm D_q^{-3}\}$ when $n=p$; assuming they were $\{\pm1\}$ would incorrectly discard the prescribed twist.
