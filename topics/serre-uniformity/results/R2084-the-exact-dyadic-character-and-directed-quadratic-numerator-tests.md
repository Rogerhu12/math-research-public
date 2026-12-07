# R2084 — 原二处字符的完整校准与反向分子的二次测试

2026-12-07（台北），Astra-serre-272e3495-20261206。完整冻结源 1165e779e8434b21251a7b3108ebb562333a8f06。root 全文审查并直接重核 R2052 的原标记接口，kummer 独审校准；本条保留两个结论各自不同的量词。

## A. 对全部原有理点消去一个未定位

设原非 CM \(E/\mathbf Q\) 在 \(p>37\) 异常，原 Cartan 商域
\(K=M=\mathbf Q(\sqrt{-3})\)，\(p\equiv11\pmod{24}\)。
写 \(J=m/n\) 既约、\(n>0\)，\(X=m-1728n\)。
[R2052 II](R2052-one-original-cm-marking-quartic-denominators-and-unbounded-cubic-support.md) 的同一原 CM 标记给真实二次角
\(\xi=\kappa^2=\nu^6\) 及几何 Weil 乘子号 \(s_T\)。则旧式中的二处位 \(a\) **恒为零**：
\[
 [\xi]=[3^c|X|],\qquad
 (-1)^c=d_3,\qquad
 s_T=-\left(\frac{\operatorname{sgn}(X)n}{p}\right),\qquad
 d_3=(-1)^{v_3X}
       \left(\frac{3^{-v_3X}|X|}{3}\right).                 \tag{2084.1}
\]
\(c\in\{0,1\}\)，方括号表示有理平方类。此结论容许任意分母、\(p\mid m\) 或 \(p\mid X\)，**没有三进立方或三处无三惯性的前提**。R2052 II 的每个原素数测试中的 \((-2/\ell)^a\) 因而都消失。

关键等价链为
\[
 \xi\text{ 在二分歧}
 \Longleftrightarrow v_2d\text{ 奇}
 \Longleftrightarrow e_2=4
 \Longleftrightarrow v_2\Delta_{\min}\text{ 奇}
 \Longleftrightarrow v_2X\text{ 奇}.
\]
第一步用原全局 Hilbert 恒等式 \((3,d)_2=1\)，而不是将偶赋值一律当未歧。
原 \(M_2\) 未歧使完整惯性落在循环 Cartan；几何循环阶只能 \(1,2,3,4,6\)，参考 \(\psi_1^6\) 在二惯性平。FK Proposition 6、Table 5 的两条 \(C_4\) 行给判别式赋值 \(9,15\)。因此 \(v_2d\equiv v_2X\pmod2\)，真正得到 \(a=0\)。

## B. 两个实际方向的支撑下界

现在取 \(p\equiv11\pmod{12}\)，并另假设：
\(J\in\mathbf Q_3^{\times3}\)，原三处几何惯性阶不被三整除。
可检验的充分输入包括
\[
 J\in\mathbf Q_3^{\times3},\ [J-1728]_3=[3],
 \quad\text{特别 }v_3J=3,\ J/27\equiv-1\pmod9;
\]
也包括 \(J=1728(1-s^2)\)、\(0\ne s\in9\mathbf Z_3\)。
后者用真实 Cardano 角 \((1-s)/(1+s)\) 的局部立方性支付三惯性。

活动分子素指 \(q\ge5,q\ne p,q\mid m,3\nmid v_qm\)。
用同一个原有理三扭 \(\gamma=[b^2]\) 定义“反向”：
\(v_q\gamma\equiv-v_qJ\pmod3\)。令 \(P_{\rm rev}\) 为这些素数之积，
\(P_{\rm pole}\) 为 \(q\ge5,q\mid n,3\nmid v_qn\) 的积。
对任意 \(\epsilon>0\)，充分大的原 \(p\) 满足
\[
 \boxed{P_{\rm pole}P_{\rm rev}>p^{3/4-\epsilon}},\qquad
 \boxed{n=1\Longrightarrow P_{\rm rev}>p^{1-\epsilon}}.       \tag{2084.2}
\]
另一个正向积也分别满足相同导子门。两方向由一个全局标架一次确定，
不能逐素换向。所有 \(X\) 的素因子以及正向分子积均可任意大。

两个满三初角 \(\Omega_\pm=\chi_J\rho^{\pm j}\) 在三处同时平，
其去 \(3p\) 导子分别相当于
\(P_{\rm pole}P_{\rm rev}\) 与 \(P_{\rm pole}P_{\rm for}\)。
用 [R2081 B](R2081-the-true-dyadic-sign-and-full-relative-three-primary-rotation.md)
的真实无二标源即得 (2084.2)；\(L=3\) 沿旧 R2070/2071，
相对角平凡时先由 R2054/2055 的同三域旧结论排去。
这里没有要求二挠符号未歧，也不付变化 \(X\) 的奇平方自由部。

## C. 可直接读原素数的条件

令 \(Q\) 是活动分子素中满足下表条件者的积。
在 B 的局部前提下，每个反向素必在 \(Q\) 中，
故可在 (2084.2) 中把 \(P_{\rm rev}\) 换为 \(Q\)。

| 原输入 | 每个反向 \(q\) 的必要条件 |
| --- | --- |
| \(p\equiv23\pmod{24}\)，任意分母 | \((q/p)=1\) |
| \(p\equiv11\pmod{24}\)，\(n=1,[X]_3=[3]\) | \((q/p)=(3/q)\) |
| \(p\equiv11\pmod{24}\)，\(n=1,[X]_3=[-3]\) | \((q/p)=1\) |
| \(p\equiv11\pmod{24}\)，任意分母 | \((q/p)\xi(q)\chi_{-3}(q)^{(1-s_T)/2}=1\)，用 (2084.1) 的确定值 |

分裂 \(q\) 的同一真 Frobenius 标记满足
\(z=\psi_1(\operatorname{Fr}_q)^{p-1}\)、\(z^6=\xi(q)\)、
\(z^{12}=1\)、\((q/p)=z^{(p+1)/2}\)。
惰性 \(q\) 用 FK Theorem 1(i) 的真实局部同构及同一个 \(s_T\)；
\(p\equiv23\) 时 \(s_T=1\)。这些等式解释了表的两种 \(p\) 剩余类。
已整且 \(Q=1\) 的原输入因而全被排去充分大 \(p\)，
其余活动素的乘积可以无限大；有分母时必须保留 \(P_{\rm pole}\)。

## 去重与核查

新增 A 是 R2052 II 在全部原输入的完整校准；
新增 B/C 改用真实三处平的两个完整相对角，允许原任意符号、
\(v_2J=4\)、\(p\mid J\)、增长 \(L\) 和任意大 \(X\) 支撑。
原 \(v_2J=4\)、平方分母、\([X]_3=[-3]\) 的空支
可直接从旧 Hilbert 恒等式推出，**不作为本条新增排除**。
FK Theorem 1(i)、Proposition 6/Table 5 均已主代理直接核原页。
R2052 II、III §4、IV、V 的原共同标记与 VI 的三惯性证明已重核；
以下保留完整新证明。一般三野输入、大反向积和全部原曲线的绝对界仍待。

## 完整证明

### Quadratic characters of the numerator primes that reverse the original cubic marking

Let $E/\mathbf Q$ be non-CM, let $p>37$ be one of its nonsplit Cartan normalizer exceptional primes, and suppose its actual Cartan field is $M=\mathbf Q(\sqrt{-3})$. Write $J=j(E)=m/n$ in lowest terms, $n>0$, and $X=m-1728n$. Let $p\equiv11\bmod12$. The theorem concerns two checkable conditions at three:

1. $J\in\mathbf Q_3^{\times3}$.
2. The finite geometric inertia of $E$ at $3$ has order prime to three.

They hold if $J$ is a local cube and $[J-1728]_3=[3]$ in $\mathbf Q_3^\times/\mathbf Q_3^{\times2}$. In particular $v_3(J)=3$ and $J/27\equiv-1\bmod9$ suffice. Another sufficient condition is $J=1728(1-s^2)$ with $s\in9\mathbf Z_3$ and $s\ne0$.

Call a prime $q$ active if $q\ge5$, $q\ne p$, $q\mid m$ and $3\nmid v_q(m)$. Let $P_{\rm pole}$ be the product of $q\ge5$, $q\ne p$, such that $q\mid n$ and $3\nmid v_q(n)$. Empty products equal one.

**Theorem.** Under the two local conditions above, for $p\equiv23\bmod24$ put
$$
 Q=\prod_{\substack{q\ {\rm active}\\(q/p)=1}} q .
$$
For every $\epsilon>0$ and every sufficiently large $p$ depending only on $\epsilon$,
$$
 P_{\rm pole}Q>p^{3/4-\epsilon},\qquad Q>p^{1-\epsilon}\quad\text{if }n=1. \tag{1}
$$
More precisely, both inequalities hold if $Q$ only includes the primes whose actual cubic inertia is reversed as defined below. Consequently in the integral case all the active nonresidues may be arbitrarily large and their product is unrestricted. The absence of active residue primes excludes every sufficiently large $p$ in this progression.

For $p\equiv11\bmod24$ and integral $J$, let $\delta=+1$ if $[X]_3=[3]$ and $\delta=-1$ if $[X]_3=[-3]$. These are the two possibilities for an original point here, by R1318 since $M$ ramifies at $3$. The integral assertion of (1) holds with
$$
 Q=\prod_{\substack{q\ {\rm active}\\
 (q/p)=\left(\frac{3^{(1+\delta)/2}}{q}\right)}}q. \tag{2}
$$
In particular, when $\delta=+1$ the required primes satisfy $(q/p)=(3/q)$, and when $\delta=-1$ they satisfy $(q/p)=1$. This includes the genuinely ramified dyadic sign at $v_2(J)=4$. Formula (4) below gives the signed rational-denominator version for $p\equiv11\bmod24$.

In all these statements the prime divisors of $X$ have no size or cardinality bound. The inequality concerns one specified subset of the actual numerator of $J$.

## 1. A single pair of opposite characters

Let $L=3^{v_3(p+1)}$ and choose a faithful coordinate on the $3$-primary quotient of the true rotation group. Write $\rho$ for the resulting character of $G_M$ and $\chi_J$ for the Kummer character of $J$. The original linear marking of R21 and R2052 I gives $\lambda=\psi_1\nu_3\nu_4$, with $\psi_1$ the actual residual CM character of $A_1:y^2=x^3+1$, $\nu_3$ the character of a rational cubic twist $A_b:y^2=x^3+b^2$ relative to $A_1$, and $\nu_4$ a discrepancy of order dividing four. Write $\gamma=[b^2]\in\mathbf Q^\times/\mathbf Q^{\times3}$. Projection to the $3$-primary rotation kills the fourth-order character. On geometric $\mu_3$ its effect on the cubic character is a single automorphism of $\mu_3$: reduction in $\mathbf F_{p^2}^\times/\mathbf F_p^\times$ is injective on $\mu_3$ and the ensuing $3$-primary projection is faithful there. The isomorphisms between $A_b$ and $A_1$ use one cubic radical with the same convention everywhere. Thus it is possible to choose $j\in\{1,-1\}$ **once globally** so that on inertia away from $6p$ the character $\Omega=\chi_J\rho^j$ equals the Kummer quotient for $J/\gamma$. Its opposite $\Omega'=\chi_J\rho^{-j}$ uses $J\gamma$ there. This identification of inertia does not identify either global character with a bare cubic radical when $L>3$.

At an active prime the good geometric fibre has $j=0$. From $3v_q(c_4)-v_q(\Delta)=v_q(J)$ the minimal tame defect is divisible by three. Its geometric order-three element remains nontrivial in the true projective mod-$p$ action. Hence $v_q\gamma\equiv v_qJ$ or $-v_qJ\bmod3$, and a prime is **reversed** precisely in the latter case. Each active prime appears in exactly one of the two ring conductors. At a pole the potentially multiplicative representation has scalar inertia in the projective Cartan normalizer (the unipotent subgroup has order $p$), so an active pole contributes to both. At every remaining $q\nmid 6p$ there is no cubic inertia: for integral $J$ with positive $v_qJ$ divisible by three this follows from the discriminant valuation and the tame defect formula, and a nonzero residual $j$ has automorphism group of order dividing four. Tame nontrivial cubic ring conductor at these primes has exponent one, whether $q$ splits or remains inert in $M$. The possible factor at $2$ in either ring conductor is at most two: over the unramified quadratic $M_2$ an odd character kills the principal units. Therefore, with $P_{\rm rev}$ and $P_{\rm for}$ the products over the two disjoint sets of active primes,
$$
 f_\Omega\asymp P_{\rm pole}P_{\rm rev},\qquad
 f_{\Omega'}\asymp P_{\rm pole}P_{\rm for}.
$$
Here $f$ omits $3,p$ and the constants are absolute.

At $3$, $\chi_J$ is trivial and the remaining odd character is unramified. Its uniformizer value is also one, since $M_3/\mathbf Q_3$ is ramified and conjugation inverts the character while acting trivially on the unramified quotient. Both $\Omega_3$ and $\Omega'_3$ are therefore trivial. The asserted sufficient test $[J-1728]_3=[3]$ follows from the proof of R2052 VI. A degree-one Frobenius over $M_3$ acts as a transposition on $E[2]$, since the quadratic sign field becomes unramified quadratic there. Wild geometric order three would act on the same $E[2]$ as a $3$-cycle. The degree-one Frobenius centralizes geometric inertia on the faithful mod-$p$ realization over $G_{M_3}$, and hence on its $2$-torsion realization, a contradiction. For $s\in9\mathbf Z_3$, both $1+s$ and $1-s$ are rational local cubes. Over $M_3$ the actual Cardano cubic of $E[2]$ has Kummer class $(1-s)/(1+s)$ or its inverse. For instance on $y^2=x^3-3k x-2k$ with $k=(s^2-1)/s^2$, Cardano gives $k+\sqrt{k^2-k^3}=(s-1)(s+1)^2/s^3$, in precisely this line. Thus the cubic action on $E[2]$ is trivial. A geometric order-three automorphism acts faithfully there, so wild cubic inertia is absent. Also $J$ is a local cube. All these tests are on the original curve or its quadratic twist and are unchanged by such a twist.

The oriented three-partition and $p$-rotation result, §5 of [the full relative rotation on the three-partition curve](../notes/2026-12-07-the-dyadic-sign-and-the-full-relative-rotation-on-the-original-three-partition-curve.md), applies separately to $\Omega,\Omega'$. Its source in this case carries no dyadic sign and its bound uses $f_\Omega$ itself. For each it gives $f>p^{3/4-o(1)}$ for any denominator and $f>p^{1-o(1)}$ for $J$ integral. For $L=3$ these are the earlier R2071 and R2070 bounds. If one relative character is trivial, equality of the two actual cubic fields is already excluded for large $p$ by the original same-cubic-quotient theorem, including its full-denominator integrality argument. If $J$ is a rational cube, the original $K=M$ rational-cube theorem R2055 applies as well. When $L\ge9$, multiplication by a cubic character leaves a nontrivial rotation of order $L$ in the global image. These points take care of the trivial-character exception before invoking a relative period.

## 2. The sign at each reversed prime

All local comparisons use the same geometric Weil multiplier sign $s_T$ and the same real quadratic character $\xi=\kappa^2$ from R2052 I. At a split active $q$ choose CM Frobenius $\pi$ of norm $q$. The two true models after the scaling by one sixth root of $B=-2J/(J-1728)$ have common special equation $y^2=x^3+1$. This gives the single local marking used in R2052 IV; it applies to positive $v_qJ$ for either sign of the rational $J$ and for any denominator prime to $q$. Reversed cubic valuations rule out a linear normalizer comparison on this marking. The nontrivial semilinear comparison on a Frobenius lift gives, in the actual residue coefficient field,
$$
 z=\psi_1(\operatorname{Fr}_q)^{p-1}
   =\kappa(\operatorname{Fr}_q)\,
     \theta_{b^2}(\operatorname{Fr}_q)\theta_B(\operatorname{Fr}_q),
 \qquad z^6=\xi(q),\qquad (q/p)=z^{(p+1)/2}.                 \tag{3}
$$
Here the two $\theta$ on the right are the sextic twisting characters. In particular $z^{12}=1$. The last equality uses $N(\pi)=q$; replacing $\pi$ by its conjugate does not change it. This is where quadratic residuosity follows from the orientation of the mark.

At an inert active $q$, use the local quadratic twist clearing the scalar inertia of $\kappa$ as in R2052 I and V. The common comparison then identifies two true defect-three mod-$p$ modules. In Freitas–Kraus Theorem 1(i) their sign is $(q/p)^r(3/p)^t$, and here $(3/p)=1$. The discriminants have valuations congruent to $2v_qJ$ and $4v_q b\bmod3$; on a reversal $r=1$. The correction to the fixed $T$ has square determinant at $p\equiv23\bmod24$, and determinant sign $\xi(q)$ at $p\equiv11\bmod24$. The scalar quadratic twist does not change these corrections or the geometric Weil multiplier. Hence a reversal at an inert $q$ forces $(q/p)=s_T$ in the first case and $(q/p)=s_T\xi(q)$ in the second.

For $p\equiv23\bmod24$, R2052 V proves $s_T=+1$ at the common degree-one residue good model over $\mathbf Q_p(p^{1/12})$. Its proof allows every original tame defect, including $p\mid m$. Equation (3) gives the same sign at a split $q$ since $12\mid(p+1)/2$. This proves (1) by inclusion of the reversal primes. The bound applies with the known extra ordinary filter $z^{12}=1$ imposed at all split primes. For example if every active inert prime is a nonresidue, at least one active split prime has $(q/p)=1$ and $z^{12}=1$ for large $p$ and integral $J$. Neither the forward split product nor the inert product needs an upper bound.

For $p\equiv11\bmod24$ the same computation gives a usable version for rational $J$. Set $e=(1-s_T)/2$. All reversed primes satisfy
$$
          (q/p)\,\xi(q)\,\chi_{-3}(q)^e=1.                       \tag{4}
$$
Indeed $(p+1)/2\equiv6\bmod12$ in (3), and at inert $q$ the extra factor is $s_T$. In (1) use the active primes satisfying (4), with the explicit values of $\xi$ and $s_T$ at the end of §3. The character in this equation is fixed globally, and $\xi$ is unramified at each tested prime.

## 3. Removing the auxiliary character in the integral formula

Assume now $p\equiv11\bmod24$, $J\in\mathbf Z$. Write $d=2^a3^c|X|$ for the rational square class of $\xi$, with $a,c\in\{0,1\}$. R2052 II proves
$$
 (-1)^{a+c}=(-1)^{v_3X}\left(\frac{|X|3^{-v_3X}}3\right)
           =-\delta\operatorname{sgn}X,\qquad
 s_T=-(-1)^a\operatorname{sgn}X .
$$
For $q\mid J$, $X\equiv-3\cdot24^2\bmod q$. Consequently $\xi(q)=\bigl(\frac{2^a3^c(-3)\operatorname{sgn}X}{q}\bigr)$. If $\delta=+1$ then $s_T=(-1)^c$; inserting this into (4) gives $(q/p)=\bigl(\frac{3(-2)^a}{q}\bigr)$. If $\delta=-1$ then $s_T=-(-1)^c$ and (4) gives $(q/p)=\bigl(\frac{(-2)^a}{q}\bigr)$. It remains to determine $a$.

In fact $a=0$ for **every** original curve with $K=M$ and $p\equiv11\bmod24$, even for rational $J$ and without either of the two conditions at $3$. We give the independent calculation since it removes the undetermined bit of R2052 II itself. R2052 II proves the Hilbert norm identity $(3,d)_2=1$. If $d=2^v u$ with $u$ odd, the dyadic Hilbert formula gives
$$
  1=(3,d)_2=(-1)^{v+(u-1)/2}.
$$
For even $v$, $u\equiv1\bmod4$ and $\mathbf Q_2(\sqrt d)$ is trivial or unramified; for odd $v$ it is ramified. Consequently $v_2d$ is odd precisely when $\xi$ ramifies at $2$.

There is no pole at $2$ by R2. Since $M_2/\mathbf Q_2$ is unramified, all of inertia lies in $G_M$, and its true finite linear image on $E[p]$ is cyclic inside the nonsplit Cartan. It realizes the cyclic good-reduction inertia group of order $e_2$: the kernel of reduction on the prime-to-two $p$-adic lattice is pro-$p$ and the good-fibre automorphisms inject on $E[p]$. The possible cyclic orders are $1,2,3,4,6$ by the automorphism group of an elliptic curve in characteristic two (the supersingular case has group $\mathrm{SL}_2(\mathbf F_3)$). For the reference curve $A_1$ the sixth power of inertia is trivial; it has good reduction over the tame cubic extension of the strict unramified base, by the explicit model in R2052 III §4. Thus $\xi=\nu^6$ on $I_2$ is nontrivial exactly when $e_2=4$. The local criterion for $e_2=4$ gives $v_2\Delta_{\min}=9$ or $15$: these are the two rows labelled $C_4$ in Freitas–Kraus, Proposition 6, Table 5, printed page 31. Conversely if $v_2\Delta_{\min}$ is odd, good reduction at index $e_2$ forces $12\mid e_2v_2\Delta_{\min}$ by change of discriminant, hence $e_2=4$. Finally $J-1728=c_6^2/\Delta_{\min}$ and $n$ is odd at this place, so $v_2\Delta_{\min}\equiv v_2X\bmod2$. Together these calculations give
$$
        v_2d\equiv v_2X\bmod2,\qquad a=0.
$$
The normalization did not use a choice of local cubic orientation. Simultaneous conjugation of the CM coordinate or a quadratic twist of $E$ leaves the sixth power unchanged. [Freitas–Kraus, Proposition 6 and Table 5](https://arxiv.org/pdf/1607.01218#page=31).

Explicitly, even outside the conductor hypotheses the original comparison at $p$ and every $\ell$ of R2052 II is now fixed by
$$
  [d]=[3^c|X|],\qquad (-1)^c=d_3,\qquad
  s_T=-\left(\frac{\operatorname{sgn}(X)n}{p}\right),\qquad
 d_3=(-1)^{v_3X}\left(\frac{|X|3^{-v_3X}}3\right).
$$
In particular the last factor $(-2/\ell)^a$ in R2052 II (1) is identically one. When the local conductor conditions of this note hold, substituting $a=0$ into the two signed numerator tests above proves (2) without an undetermined bit.

R2052 IV gives the split Frobenius reversal test, V gives the inert marking and a central-value cancellation in a different triadic range, and VI gives a necessary local cubic unit at three. Here both actual directed ring conductors are large, and a fixed quadratic test on the numerator bounds one specified conductor, even with arbitrarily many forward primes. The exponents in (1) retain their original sufficiently-large-$p$ quantifier and give no numerical value for its threshold.