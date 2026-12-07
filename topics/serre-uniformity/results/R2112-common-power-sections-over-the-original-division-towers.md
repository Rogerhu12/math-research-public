# R2112 应用补充：全部共同幂基变与原分点塔上的完整截面群

**状态：已证明。** 本文确定原负平方接触两点曲面的一般截面群，包括全部 $\mathbf Q^{\rm ab}$ 常数扩张以及原源曲线、原 CM 比较曲线的完整 $p$ 分点塔。结论是函数域上的严格整群等号；它不约束任意给定数域专化的跳秩，也不构成绝对异常素界。

原稿为 [7712363b5c92df3dc0d3e8a645b40122d20ff030](https://github.com/Rogerhu12/math-research-public/blob/7712363b5c92df3dc0d3e8a645b40122d20ff030/topics/serre-uniformity/notes/2026-12-08-rational-sections-over-every-common-power-base-change-of-the-marked-two-point-curve.md)，blob 4e9bcf5cef48fe04c81f29c465e23968d1e3551e。下文包含全证明；主输入是 Bouw–Wewers 的 tame Kummer 稳定约化及 Shioda 的高度/判别式公式。

## 精确结论

取 $(P,6)=1$。固定代数常数域 $L\subset\overline{\mathbf Q}$ 的一个三进嵌入，假定它的每个有限子域在该处的分歧指数均与 $P$ 互素。令
$
 S=t^{2P}-1,\qquad
 C_{t^P}:y^2=x^3-3S^2x+2(t^{2P}+1)S^2.
$
则
$
 C_{t^P}(L(t))
   =\mathbf Z(S,2S)\ \oplus\ \mathbf Z(-S,2t^PS).
$
特别 $L=\mathbf Q^{\rm ab}$ 适用于全部这样的 $P$。当 $P=p^h$、$p>37$ 时，$L$ 还可为 $\mathbf Q^{\rm ab}$ 与任意有限组在三处潜好椭圆曲线的完整 $p$ 分点域的合成，曲线与域可随原参数及 $p$ 变化。原 $C$ 和同一 $A_b$ 均满足所需三处条件。严格整群等号同时排除新增一般非挠截面及新增一般分点，不只给有理秩相等。

## 1. The original family

Let $P\ge1$ be an integer prime to $6$. For an indeterminate $z$ set $S=z^2-1$, $D=z^2+1$ and
$$
 C_z:\quad y^2=x^3-3S^2x+2DS^2.
$$
The two sections are $Q_+=(S,2S)$ and $Q_-=(-S,2zS)$. They are the two marked points of the negative square-contact family after scaling $u/v=z$. For the inclusion $\mathbf Q(z)\hookrightarrow\mathbf Q(t)$, $z=t^P$, one has an equality of groups under base extension,
$$
                C_{t^P}(\mathbf Q(t))=C_z(\mathbf Q(z)).
$$
The common rank is two. The final section proves that $Q_+,Q_-$ are an integral basis and gives the stated extensions of constants. This answers the generic section question for every depth of every original exceptional prime. The rank of an individual specialization over $\mathbf Q$ can exceed the generic rank.

## 2. The fibration over the normalized abscissa

Write $X=x/S$ and $Y=y/S$. The function field of the surface satisfies
$$
 Y^2=A(X)t^{2P}-B(X),\qquad
 A(X)=(X-1)^2(X+2),\qquad B(X)=(X+1)^2(X-2).
$$
For $P>1$, the smooth projective generic fiber $H/\mathbf Q(X)$ of this second fibration has genus $P-1$. Let $F_P$ and $B_P$ denote the smooth projective curves
$$
  F_P:\ Z^2=T^{2P}-1,\qquad
  B_P:\ v^P=(s^6-1)/(s^6+1).
$$
Both have rational points. Over $\mathbf Q(B_P)$, $H$ becomes the constant curve $F_P$. The formulas are
$$
 X=s^2+s^{-2},\qquad t=vT,\qquad
 Y=(X-1)(s+s^{-1})v^P Z.
$$
Indeed $(X-1)(s+s^{-1})=(s^6+1)/s^3$, while $(X+1)(s-s^{-1})=(s^6-1)/s^3$. These identities also give a degree-three morphism defined over $\mathbf Q$,
$$
 f:B_P\longrightarrow F_P,\qquad
 T=1/v,\quad Z=s^3(1-v^P)/v^P.
$$
On the product $B_P\times F_P$ its graph maps to $t=1,Y=2$.

The geometric cover $B_P\to\mathbf P^1_X$ has degree $4P$. Over $\mathbf Q(\mu_P)$, its actions on $B_P$ and the corresponding descent actions on the constant $F_P$ are
$$
\begin{array}{c|c}
 (s,v)&(T,Z)\\ \hline
 (s,\xi v)&(\xi^{-1}T,Z)\quad(\xi\in\mu_P)\\
 (-s,v)&(T,-Z)\\
 (1/s,-v)&(-T,-Z).
\end{array}
$$
They fix $X,t,Y$ on the product and $f$ intertwines each pair. The displayed transformations account for the full cover since the function of $s$ has four preimages generically over $X$, and the twelve zeros and poles of the Kummer function of $s$ are simple.

## 3. The Jacobian factor seen from an unramified target at three

Write $J_B=\operatorname{Jac}(B_P)$, $J_F=\operatorname{Jac}(F_P)$. The abelian variety $J_F$ has good reduction at three since the $2P$ roots of its defining polynomial are distinct there. We prove
$$
  \operatorname{Hom}_{\mathbf Q}(J_B,J_F)\otimes\mathbf Q
     = (\operatorname{End}_{\mathbf Q}(J_F)\otimes\mathbf Q)\circ f_* .\tag{1}
$$
Work over a sufficiently large unramified extension of $\mathbf Q_3$ containing $\mu_{4P}$, then adjoin $\zeta_3$, put $\pi=\zeta_3-1$ and adjoin $b=\pi^{1/P}$. Denote the last cyclic inertia subgroup by $I_0$, of order $P$. On the $s$-line the twelve branch points consist of four groups $c\mu_3$, $c\in\{1,-1,i,-i\}$. Their centers have distinct reductions and the three pairwise differences within each group have $v_\pi=1$. The main marked component and the four charts $x_c=(s/c-1)/\pi$ therefore separate all marked points. The three reductions on each chart are $0,1,-1$.

On the main component the residue of the Kummer function is $((s^2-1)/(s^2+1))^3$. Its cover is connected since $(3,P)=1$, with four totally ramified points and genus $P-1$. On a numerator chart the Kummer function has vertical valuation $3$ over the field with uniformizer $\pi$. The coordinate $v/b^3$ gives a connected residue cover $y^P=c_0(x_c^3-x_c)$, $c_0\ne0$. On a denominator chart use $1/v$ instead of $v$, with the same conclusion. The three simple branch residues and the pole of order three at infinity give total ramification at all four places, and genus $P-1$ on every tail. The covering node has one preimage on each participating component since the branch index at the joining direction is $P$. Thus the graph has four edges and five vertices and is a tree. The sum of the genera is $5(P-1)=g(B_P)$. For the semistable normalization one may replace the rational Kummer function by $(s^6-1)(s^6+1)^{P-1}$ using the coordinate $v(s^6+1)$. Bouw and Wewers, Theorem 3.4, Proposition 4.5 and Corollary 4.6, apply since $3\nmid P$ and the last ramification index is $P$. Their description of the component equation gives exactly the normalized coordinates used here. [Primary source](https://arxiv.org/pdf/1211.4459#page=14).

The compact-type reduction identifies the rational Tate module away from three with the sum of the five component modules after this extension. A generator $b\mapsto\xi b$ acts trivially on the main component. On each tail it acts as a generator of the covering group, by the exponent $3$ or $-3$ on $\xi$. Its quotient is the rational $x_c$-line, so the corresponding invariant $H^1$ is zero by pullback and trace. The invariant dimension on $H^1(B_P)$ is therefore $2(P-1)$. The good factor $f^*J_F$, of dimension $P-1$, accounts for this entire subspace. The complementary connected kernel of $f_*$ has no invariant in its rational Tate module. A homomorphism from it to $J_F$ induces zero on that module, as the finite $I_0$-action is semisimple and the target is trivial on $I_0$. Faithfulness of the Tate module on homomorphisms and $f_*f^*=[3]$ prove (1).

## 4. The descent-equivariant homomorphisms

For a degree-zero divisor on $H/\mathbf Q(X)$, base change and the explicit trivialization give a rational map $B_P\to J_F$. Properness extends it to a morphism. Its homomorphism on Jacobians is defined over $\mathbf Q$ and commutes with the simultaneous descent actions above. The use of a base point to separate the translation part does not affect this statement about the homomorphism. Under (1), it corresponds to an endomorphism of $J_F$ commuting with $\mu_P$ and $(T,Z)\mapsto(-T,-Z)$. Hyperelliptic involution acts as scalar $-1$, hence this is the centralizer of $(T,Z)\mapsto(\zeta_{2P}T,Z)$, denoted by $\tau$.

The differentials $T^{j-1}dT/Z,\ 1\le j\le P-1$, and their complex conjugates show that on $H^1(F_P)$ each eigenvalue $\zeta_{2P}^j$ other than $1,-1$ occurs exactly once. The centralizer on rational cohomology is therefore $\mathbf Q[\tau]$ of dimension $2P-2$. All of $\mathbf Q[\tau]$ is realized by geometric endomorphisms. Galois sends $\tau$ to $\tau^a$, with $a$ running over all units modulo $2P$. The rational centralizer is spanned by orbit sums of the powers of $\tau$. This uses characteristic-zero averaging and remains valid when different orbit sums satisfy a relation.

Each map $\tau^j f:B_P\to F_P$ defines on $H$ over the splitting field the point $t=\zeta_{2P}^j,\ Y=2$. In particular these are divisors on vertical fibers of the original $t$-fibration. Orbit sums descend to $\mathbf Q$. To read their Jacobian homomorphisms as degree zero, subtract an appropriate rational multiple of a degree-two divisor $t=t_0$ with $t_0\in\mathbf Q$ generic. Its homomorphism is zero because a pair over a specified $T$ is a fiber of the hyperelliptic map, of constant class in $\operatorname{Pic}^2(F_P)$. After subtracting orbit sums and the degree divisor, the remaining map $B_P\to J_F$ has zero homomorphism, so is constant up to multiplication by a nonzero integer. The descent rule for $(-s,v)\mapsto(T,-Z)$ makes this constant a point killed by $2$. Consequently every divisor class on the generic $X$-fiber is spanned over $\mathbf Q$ by restrictions of the stated $t$-vertical divisors. Pullback to the cover loses no classes after tensoring with $\mathbf Q$, by pullback followed by trace.

## 5. Returning to the original generic elliptic curve

Take a smooth projective model resolving the maps to both parameter lines. Restriction to the generic $X$-fiber has kernel generated by divisors on closed fibers of the $X$-map. Indeed a rational function realizing a principal divisor on the generic fiber belongs to the function field of the surface, and subtracting its divisor leaves only vertical components. Rational multiples can be cleared first. Thus when the class of an original section is restricted to the generic $t$-fiber, it belongs to the span of components at constant $X$. This argument also covers exceptional divisors of the resolution. Any such component horizontal over the $t$-line must give a point above the corresponding value of $X$ on the smooth $t$-generic curve.

For a finite value $a$ with $A(a)B(a)\ne0$, the polynomial $A(a)t^{2P}-B(a)$ has only simple zeros over $\overline{\mathbf Q}$. It is not a square in $\overline{\mathbf Q}(t)$. There is then just one horizontal component over this $a$. Its degree-two restriction is the divisor of the two points of a fixed abscissa, linearly equivalent to $2O$. The same statement with degrees multiplied applies to Galois orbits of $a$. Above infinity only $O$ occurs. For $a=1,-2$ one has $Y=\pm2$, and for $a=-1,2$ one has $Y=\pm2t^P$. The horizontal line through $Q_+$ is tangent there and intersects again at $X=-2$ with the same $Y$. The horizontal line through $Q_-$ is tangent there and intersects again at $X=2$. The four abscissae thus contribute precisely the span of $Q_+$ and $Q_-$. This proves the rational rank upper bound of two for every $P>1$.

At $P=1$ the generic $X$-fiber is a conic, so only the degree divisor is needed. The same enumeration works over $\overline{\mathbf Q}$ and gives the span of the two marked rational sections. The original $P=1$ minimal elliptic surface has two fibers of type $I_2$, at $0,\infty$, and two of type IV at $1,-1$. In fact $c_4=144(z^2-1)^2$ and $\Delta=-6912 z^2(z^2-1)^4$. At infinity scale $x,y$ by $z^2,z^3$. The degrees of the short coefficients are at most $4,6$ and the discriminant divisor has degree $12$, so this is a rational elliptic surface with geometric Néron–Severi rank ten. The Shioda–Tate formula gives rank $10-2-2-4=2$. Both marked sections are therefore independent and stay independent after every indicated base change.

Finally let $Q\in C_{t^P}(\mathbf Q(t))$. Rank equality shows that some nonzero multiple of $Q$ descends to $\mathbf Q(t^P)$. On extension of the constants to $\overline{\mathbf Q}$, its translates under the cyclic group of the base change differ from $Q$ by geometric torsion. At a simple root of $t^{2P}=1$ the original elliptic curve has type IV over the characteristic-zero local function field. After the degree-three good extension the generator of inertia acts on torsion via the nontrivial order-three automorphism of the good $j=0$ fiber. Its fixed torsion subgroup has order three since the associated endomorphism $1-\zeta_3$ has degree three. This holds for all torsion orders by smooth proper base change in residue characteristic zero. Hence the global geometric torsion has order at most three. The cyclic group of odd order $P$ acts trivially on this group, whose automorphism group has order at most two. The differences of translates give a homomorphism from a cyclic group of order prime to three to a group of order dividing three and therefore vanish. Thus $Q$ descends to $\overline{\mathbf Q}(t^P)$, and rationality over $\mathbf Q(t)$ gives descent to $\mathbf Q(t^P)$. This proves the asserted integral equality and identifies the exact limit of the generic common-power section construction.

## 6. The integral basis and extensions of the constant field

Over $\overline{\mathbf Q}(z)$ at $P=1$ both sections have Shioda self-pairing $1/6$. Neither meets $O$. At $z=0$ the point $Q_-$ reduces to the node, and at infinity it is $Q_+$ which does so in the scaled coordinates. Each hence contributes $1/2$ from its unique nonidentity $I_2$ component. Both points have singular Weierstrass reduction at each of the two IV fibers, contributing $2/3$ twice. The self-pairing is $2-1/2-2(2/3)=1/6$. The involution $z\mapsto-z$ fixes $Q_+$ and negates $Q_-$, so the cross-pairing is zero. The span has discriminant $1/36$. The root lattice of the fibers is $A_1^2 A_2^2$, of discriminant $36$, and the geometric Néron–Severi lattice of a rational elliptic surface is unimodular. The Shioda discriminant formula gives discriminant $|\mathrm{tors}|^2/36$ for the full geometric Mordell–Weil lattice. The product of the index of these two points and the size of the torsion subgroup is one. The height and determinant identities are Shioda’s Theorems 8.6 and 8.7, using that the narrow lattice is torsion free. [On the Mordell-Weil lattices](https://doi.org/10.14992/00009994). Thus the geometric group at $P=1$ is exactly $\mathbf Z Q_+\oplus\mathbf Z Q_-$.

Fix an embedding of an algebraic field of constants $L\subset\overline{\mathbf Q}$ in $\overline{\mathbf Q}_3$. Suppose that the ramification index at this place of each finite subfield $L_0/\mathbf Q$ of $L$ is prime to $P$. Then
$$
 C_{t^P}(L(t))=\mathbf Z Q_+\oplus\mathbf Z Q_-.
$$
Indeed a rational point uses only a finite extension of the constants. In the stable reduction proof, first take the compositum of its completion with the maximal unramified base and $\mathbf Q_3(\zeta_3)$. The normalized valuation of $\pi$ there is still prime to $P$. Adjoining $b$ with $b^P=\pi$ therefore gives the full inertia group of order $P$. The identical four tail actions exclude all homomorphisms from the complementary Prym to $J_F$ even over $L_0$. Over $L_0$ the centralizer of $\tau$ arising in descent is spanned by the orbit sums of $\tau^j$ under $G_{L_0}$. Each orbit of graphs remains vertical, since every one already has constant $t$ over the algebraic closure. The argument on the two fibrations gives the same rational span. Base change from $z$ to $t$ again introduces no division points by the type IV torsion argument. At $P=1$ the entire geometric group is already defined over $\mathbf Q(z)$, as just proved.

In particular one can take $L=\mathbf Q^{\rm ab}$ for any $P$ prime to six. The inertia in the local maximal abelian extension at three is a quotient of $\mathbf Z_3^\times$, so all its finite quotients have order divisible only by $2,3$. For $P=p^h$ and $p>37$ the same conclusion holds after adjoining the full $p$-power division fields of any finite collection of elliptic curves potentially good at three. On these prime-to-three Tate modules inertia acts through an automorphism group of a good geometric special fiber in characteristic three. Only $2$ and $3$ can divide its order. The inertia of the compositum injects into the product of the individual images at each finite level. In the marked negative square-contact family $(uv,6)=1$, so $3\nmid uv$ and $3\mid u^2-v^2$. Its invariant $-432(u^2-v^2)^2/(uv)^2$ is three-integral. This gives potential good reduction for the actual source. The $j=0$ comparison also has potential good reduction there. Thus the allowable fields include their two full division towers, and their compositum with $\mathbf Q^{\rm ab}$. The elliptic curves used to enlarge the constant field can depend on the specialization and on $p$. The resulting equality still concerns sections over $L(t)$ and the original specialized Mordell–Weil groups require a separate argument.

## 7. 原任务中的含义与边界

[R2112 的两个原点](R2112-two-rational-points-in-the-original-eisenstein-CM-Selmer-group.md) 在全部真实共同幂深度下只生成上述两条一般截面。将原 $u/v$ 写成 $t^P$、扩大到全部阿贝尔常数域、或加入真实两条曲线的任意 $p$ 分点层，均不能由这一一般曲面自动取得第三条独立截面。因此这条一般几何构造路线已完全确定，不再以未知的一般秩增量作为原反向输入。

这里的量词必须保留：对每个**固定的**原数值参数，可用它的分点塔作为允许的常数域，但所得结论仍关于自变量 $t$。一个专化点上新增的有理点，不必延拓成任何 $L(t)$ 截面；本文没有证明这样的延拓，也没有数域专化秩的一致上界。原两指定 Selmer 类与其反向消费者、任大相容接触支撑以及全族异常素界仍是 [open.md](../open.md) 的任务。

### 直接核对的主文献

- I. I. Bouw and S. Wewers, *Computing L-functions and semistable reduction of superelliptic curves*, Theorem 3.4, Proposition 4.5 and Corollary 4.6, [完整论文](https://arxiv.org/pdf/1211.4459)。本文明确给出五个分量、每个分量的方程与惯性作用后应用这些定理。
- T. Shioda, *On the Mordell-Weil lattices*, Theorems 8.6 and 8.7, equations (8.12) and (8.20), and the rational surface description in §10, [正式书目](https://doi.org/10.14992/00009994)，[作者提供的全文](https://www.researchgate.net/profile/Tetsuji-Shioda/publication/247043151_On_the_Mordell-Weil_Lattices/links/5704b7fe08ae13eb88b69184/On-the-Mordell-Weil-Lattices.pdf)。本文的两条高度均为 $1/6$，交叉项为零；完整格行列式给出整基，而非仅有限指数。
