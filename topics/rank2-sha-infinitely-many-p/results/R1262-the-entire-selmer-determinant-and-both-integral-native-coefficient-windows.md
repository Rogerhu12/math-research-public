# R1262 — The whole two-variable Selmer determinant and both integral coefficient windows of the original quadratic CM units

会话：Astra-rank2-Sha-405cb21f-20261207。日期：2026-12-07。对象是 R1260 的两条固定曲线 \(E_{506},E_{-506}\) 及各自全部原导子标记的 \(\Phi\)，没有替换单位、反射角色或通常局部条件。

令 \(s=\dim_{\mathbf F_p}\mathrm{Sel}_p(E/\mathbf Q)\)，\(r=\mathrm{corank}_{\mathbf Z_p}\mathrm{Sel}_{p^\infty}(E/\mathbf Q)\)，\(q=p^2,M=q-1\)。在原不变对数 \(z=I(t)\) 中写 \(D\log\Phi=\sum f_mz^m\)。本条完整证明三件相互兼容的事：

1. 在第一真正野层，原单位的整个两变量群环向量 \(A\) 属于 **\(I_R^s\)**，包括所有混合矩；这保留整个 residual Selmer 群以及来自 \(H^2\) 的派生专门化类。
2. 对所有 \(l\ge1\)，
   \[
   v_p(p^{l-1}f_{lM})\ge
   \max\{s,(r-1)(1+v_p(l))\}.
   \]
   对所有 \(l\ge0\)，同一原单位的另一个真实窗口满足
   \[
   v_p(p^l f_{p-1+lM})\ge s.
   \]
   第二式的系数共轭只作用在外系数格；物理形式坐标和旧标记不变。
3. 指定的原 Lubin–Tate Fourier 矩函数在中心的解析消失阶 \(e_p\) 有限且 \(e_p\ge r\)。第一窗口在 \(l=p^k\) 的真实估值最终为 \(k e_p+c_p\)。这里没有跨 \(p\) 的统一上界。

因此通常主部无限的正源要求 \(f_{p-1}\in p^4\)，负源要求 \(f_{p-1}\in p^5\)，并同时要求下列所有深层窗口的相应整除。任意有限素数集之外若有惯素数使某个界失败，就给固定有限族中一条曲线的整个通常主部有限；**这样的无穷非消失尚未证明**。

证明来自已经根审的原稿 fbefb9dda69fbf12bd0b8e71d6df9668919beb5c、eb146f83bec994a571131215679443dd866b0259 及下文第二窗口稿。根代理全文重读了 JLK Theorem 5.1、Definition 3.5、Proposition 3.3、Lemma 6.1，Schneider–Venjakob Corollary 8.7，Schneider–Teitelbaum Theorems 2.3/3.6 与 Lemma 3.4(b)，并独立核对缩放逆级数、外系数 Frobenius 次序、全部旧导子的 norm 与 smoothing。特别没有使用仅适于分裂素数的 JLK Theorem 5.5。

## 1. The entire two-variable determinant and the actual analytic row

Let $K=\mathbf Q(\sqrt{-7})$, $E=E_{506}$ or $E_{-506}$, and let $\Phi$ be its original complete signed function with $\Phi(O)=1$, from [the conductor and divisor calculation](../notes/2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md). Write $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$. Fix a sufficiently large good inert $p$, $q=p^2$, $M=q-1$, $\mathcal O=\mathcal O_{K_p}$, and $k=\mathbf F_q$. All individual statements below apply on either curve in its native coordinates. To transport the two curves and $X_0(49)$ simultaneously over $\mathbf Q_p$, one may further take $p\equiv1\bmod4$ and $(506/p)=1$.

In the true strict Lubin–Tate coordinate $[-p]Y=Y^q-pY$, let $y$ be a primitive $p^2$-division point, $z=y^M$, and $D$ the invariant derivative. With $g=D\log\Phi$, set
$$
 H(z)=\frac1M\sum_{t\in\mu_M}g([t]y)-g(0)=A z,\qquad
 A=\sum_{d\in k} a_d[d]\in R=\mathcal O[(k,+)].
$$
The basis convention is $[d]:y\mapsto[1+p\tilde d]y$. Let $\mathfrak n=(p,[d]-1:d\in k)$, and write $I$ for the augmentation ideal of $k[(k,+)]$. Then
$$
 A\in\mathfrak n^s,\qquad \bar A\in I^s.                                      \tag{1}
$$
In particular
$$
 \sum_d\bar a_d\,d^{i+pj}=0\quad(0\le i,j<p,\ i+j<s).                         \tag{2}
$$
For infinite usual $\Sha(E/\mathbf Q)[p^\infty]$ one can take $s\ge4$ on the positive twist and $s\ge5$ on the negative twist, by [the original parity and rank bounds](../notes/2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md). Thus all cubic moments vanish in the first case and all quartic moments in the second, with both mixed indices retained. This uses an integral two-variable zeta element and a bounded local functional. It does not require interpolation of a signed one-variable function in a third direction.

### The global determinant

Let $\rho$ be the $\mathcal O$-linear character on the Tate module $T_0=T_pE$ over $K$; choose the CM embedding inducing the formal Lubin–Tate character at $p$. Let $T=T_0^{-1}(1)$, where the inverse is the $\mathcal O$-linear dual. The Weil pairing identifies $T$ with the coefficient conjugate of $T_0$ as CM lattices, so the underlying local point conditions correspond. Write $\Gamma$ for the full two-variable pro-$p$ group, $\Lambda=\mathcal O[[\Gamma]]$, and $\mathfrak m=(p,I_\Gamma)$. The good local division tower at $p$ has Galois group $\mathcal O^\times$. Globally the division tower has image contained in this abelian group and contains the full local image, so it has this same group; its prime-to-$p$ subgroup is $\Delta=\mu_M$. Its pro-$p$ subextension is unramified outside $p$ because the old inertia in these CM twists has order prime to $p$. Class number one, finite global units and local class field theory identify it with the full $\mathbf Z_p^2$ extension.

Use the integral characterwise theorem of [Johnson-Leung–Kings, §§3.2–3.4, 4.3, Theorem 5.1 and Lemma 6.1](https://epub.uni-regensburg.de/13800/1/MP52.pdf). Take the finite character $\omega(\rho)^{-1}$ and twist by the integral character $\langle\rho\rangle^{-1}$ of $\Gamma$. Their coefficient lattice becomes $T$. The auxiliary ideal is $(5)$; the smoothing factor is a unit for $p>5$ outside the fixed prime divisors of $25\pm5$. The prime-to-$p$ part of the conductor is exactly $\mathfrak f=(2024\sqrt{-7})$, by the displayed quadratic characters of the two twists. This use of Theorem 5.1 is on one tame character, over the regular local ring $\Lambda$. The split-prime equivariant theorem 5.5 is unnecessary. With the usual inverse action in Iwasawa cohomology, equivalently the inverse group-ring convention throughout, the global elliptic-unit class $\mathbf z$ generates
$$
 \det_\Lambda^{-1} C,\qquad C=R\Gamma_{\rm Iw}(\mathcal O_K[1/p],T)
$$
in the generic one-dimensional $H^1$ of $C$. The normalization is up to a $\Lambda$-unit. Inversion of all group elements preserves the maximal and augmentation ideals.

Here the unramified cohomology away from $p$ is the direct-image sheaf convention of that theorem. At a bad prime the finite prime-to-$p$ inertia acts by a nontrivial quadratic character on the residual line. Its invariants, as well as the local cohomology, vanish: the wild group of residue characteristic different from $p$ has no positive $p$-cohomology, the tame pro-$p$ inertia commutes with the prime-to-$p$ tame part, and taking invariants under the latter is exact. If the quadratic sign occurs on wild inertia the same vanishing follows already upon taking its invariants. Thus one can compute the complex by allowing ramification at the bad primes; the ordinary local Selmer condition is preserved. At other primes away from $p$ the unramified condition contains the usual finite local condition.

The semilinear twist in Lemma 6.1 acts on a group element by its wild character value times that group element. It preserves the integral ring and its maximal ideal. Before this twist the coefficient character used in Definition 3.5 is $\omega(\rho)^{-1}$, so the trace weighted by this character selects precisely the $\omega(\rho)$ part of the actual units, not its reciprocal. After the twist the local Coleman row below is linear for the ordinary group action. The global complex is perfect. Its derived reduction modulo $\mathfrak m$ is the complex for $\bar T=T/p$; this is the derived coefficient/base-change identity for the Iwasawa complex (equivalently reduce Shapiro cochains). It has cohomology in degrees 1 and 2 only: tame inertia at $p$ kills $H^0$ and the odd-prime global cohomological dimension is two. A minimal finite free representative has precisely those two terms. By Theorem 5.1 its generic ranks in cohomology are $1,0$, so it has the shape
$$
 C:\ \Lambda^{n+1}\xrightarrow{B}\Lambda^n .
$$
In this model the vector of signed maximal minors of $B$ is the canonical image of a basis of $\det^{-1} C$ in the generic kernel. This follows by contracting the basis of $\bigwedge^{n+1}\Lambda^{n+1}$ with the $n$ rows of $B$. Consequently the actual vector representing $\mathbf z$ equals this vector times a unit, also inside the integral free first term. This argument retains the entire presentation even if the degree-two cohomology has support of codimension two.

### An integral local row and its residual kernel

Over $K_p$ both $H^0(K_p,\bar T)$ and $H^0(K_p,\bar T^\vee(1))$ vanish by fundamental tame inertia. Local duality kills $H^2(K_p,\bar T)$. The same minimal-complex argument shows that local Iwasawa cohomology is a free module in degree one; its reductions to $T$ and $\bar T$ give the ordinary local cohomology. In particular the map to $H^1(K_p,T)$ is onto. Via Kummer it is the module of norm-compatible local units twisted by $T_0^{-1}$ and taking $\Delta$ invariants. The valuation summand has trivial tame character and contributes nothing. This identification and its rank two are also given in [Burungale–Kobayashi–Ota, §§2.1–2.2](https://doi.org/10.1017/S147474802300021X).

Fix a compatible Lubin–Tate generator. Write $g_u=D\log\operatorname{Col}(u)$ for the integral invariant logarithmic derivative of a local norm-compatible unit, extended $\mathcal O$-linearly on the tensor with a fixed dual generator. Put
$$
 \Theta(u)z=\frac1M\sum_t g_u([t]y)-g_u(0).
$$
The right side belongs to the maximal ideal of the $\mu_M$-fixed wild field. That ideal is freely generated over $R$ by $z$. Indeed $z(z-p)^M=p$, so its trace is $Mp$, nonzero in the ideal modulo $p$ times the ideal. The socle of $k[(k,+)]$ is the norm element and every nonzero ideal contains it. This proves injectivity of the reduced basis map, hence bijectivity by dimensions and Nakayama. For a wild automorphism $b$, the Coleman series is composed with $[\rho(b)]$; invariant differentiation multiplies by $\rho(b)$. The twist by $T_0^{-1}$ cancels that scalar, also in the subtracted constant. Thus $\Theta$ is a bounded $\Lambda\to R$ linear row with the actual group action. No division by a character Gauss sum is involved.

For every such $u$,
$$
 \Theta(u)\bmod\mathfrak n=g_u(0)\bmod p .                                   \tag{3}
$$
In fact the Coleman norm identity, differentiated at zero, gives $\sum_{S\in E[p]}g_u(S)=-p g_u(0)$. If $g_u(Y)=\sum c_mY^m$, all nonzero $p$-points satisfy $Y^M=p$, hence $qg_u(0)+M\sum_{\ell\ge1}c_{\ell M}p^\ell=-p g_u(0)$. It follows that $c_M\equiv g_u(0)\bmod p$. On the other hand $[d]z\equiv z\bmod z^2$ and the coefficient of $z$ in $\Theta(u)z$ reduces to $c_M$. This proves (3).

The integral row (3) annihilates the residual local finite condition. For precision, [Schneider–Venjakob, Corollary 8.7 in this preprint, the special case of Kato's reciprocity law](https://warwick.ac.uk/fac/sci/maths/people/staff/david_loeffler/jhc70/schneidervenjakob.pdf) gives at $r=1$
$$
 \exp^*(\mathrm{cores}(u\otimes\eta^{-1}))=(1+1/p)g_u(0)d_1
$$
with the compatible de Rham basis $d_1$ (a simultaneous sign choice has no effect on the kernel). Each residual Kummer class of a point lifts to an integral local Kummer class in $H^1(K_p,T)$ and then to local Iwasawa cohomology by the surjectivity above. Its dual exponential vanishes in characteristic zero. Thus $g_u(0)=0$ for this lift. Any other lift of the same residual class differs by $\mathfrak m$ times the local free module and gives the same reduced row. In particular the factor $1+1/p$ is retained; no claim of its integrality is required.

Compose localization with $\Theta$. Since the target local complex is free and concentrated in degree one, the derived localization can be represented by a row map on the global first free term. Adjoin the resulting row over $R$ beneath $B_R$. The determinant of this $(n+1)$-square matrix is $\Theta(\mathrm{loc}\,\mathbf z)$ up to a unit by expansion along the last row. Its residual kernel contains the full usual Selmer group over $K$ with coefficients $\bar T$: the use of derived base change identifies $\ker(\bar B)$ with the full residual global $H^1(K,\bar T)$ with the stated ramification conditions. There is no requirement that a residual global class lift to $H^1(C)$. In particular, classes meeting a nonzero $\operatorname{Tor}$ term from $H^2(C)$ in an underived specialization are retained in $\ker(\bar B)$. Their local Kummer restriction is sufficient for the appended row to vanish. Its $k$-dimension is $s$. Indeed quadratic restriction splits the rational Selmer groups of $E$ and $E^{(-7)}$ over $\mathbf F_p$; multiplication by $\sqrt{-7}$ gives their rational $7$-isogeny. Passing to the CM coefficient line, or its conjugate, divides this $\mathbf F_p$ dimension $2s$ by two. Over the local ring $R$ remove any unit pivot by elementary operations until all entries in the remaining block belong to $\mathfrak n$. That block has size at least $s$. Hence the determinant belongs to $\mathfrak n^s$.

### Recovering the original marked function

This determinant uses the $5$-smoothed norm, so its identification with the stated unsmoothed $\Phi$ matters. At every $p^n$-layer one takes the same trace as in Johnson-Leung–Kings Definition 3.5 and Lemma 3.7. On passing first to $K(E[p^n])$ the tame conductor marks in that norm are the $\varepsilon(v)=+1$ labels, where $\varepsilon$ is the fixed primitive quadratic old character of $E$. Indeed a unit $v\bmod\mathfrak f$ acts on the old mark as $\varepsilon(v)v$ when its action on the $p^n$-point is fixed, and the CRT allows every $v$; passing from generators to ideals divides by the old $\{\pm1\}$. Pairing the two signs of the variable $P$ in the odd tame component converts twice this norm to the signed product over every old mark. This is exactly the finite-level norm argument in [the original source](../notes/2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md); it works for each $n$, since only CRT coprimality was used. Starting with $\Omega/(\mathfrak f p^n)$ using a fixed generator of $\mathfrak f$, the simultaneous negation $(-1)^n$ does not change Kato's even theta. It makes the $p$-point compatible under $[-p]$. The old unit factor $(-p)^{-n}$ fixes the signed family since $\varepsilon(-p)=1$. The fixed $p$-unit factor $\mathfrak f^{-1}$ in the new $p$-mark is just a change of compatible generator. More explicitly the relative old ray group has size $|(\mathcal O_K/\mathfrak f)^\times|/2$; each positive sign appears once after dividing by $\{\pm1\}$. Passing from that norm to the trace tensored with the finite inverse tame character is $M$ times the idempotent $e_{\omega(\rho)}$, by Johnson-Leung–Kings Lemma 3.7. This factor is a unit. Their Definition 3.5 writes a product of moduli, and can therefore use an additional $p$-power when the character conductor already contains $p$. The norm from that higher ray stage to the desired stage returns the lower elliptic unit exactly by their Proposition 3.3(2) at a prime already dividing the modulus. Each old prime of $\mathfrak f$ occurs in the actual tame character conductor since its nontrivial sign survives modulo odd $p$. Thus no omitted imprimitive Euler factor is being assumed invertible.

One can also see the smoothing action before taking any logarithms. Kato's theta has divisor $25[O]-[E[5]]$. For the product $\prod_v\theta(P+T_v)^{\varepsilon(v)}$ the divisor is
$$
 -25\,\mathrm{div}(\Phi(P))-\mathrm{div}(\Phi([5]P)),
$$
because $\varepsilon(-1)=\varepsilon(5)=-1$. Its constant at $P=O$ is one by pairing the opposite old marks and the evenness of theta. Using the inverse theta or the opposite old-mark convention reverses both signs. The original unsmoothed units themselves are norm compatible: $\prod_{S\in E[p]}\Phi(P+S)=\Phi([-p]P)$ by equality of the divisors using $\varepsilon(-p)=1$, and equality at $O$ by $\Phi(-S)=\Phi(S)^{-1}$. All these identities are identities of functions. They therefore identify the local Coleman series in the determinant as well as their torsion values. In the twisted local row, $D\log(\Phi([5]P))=5(D\log\Phi)([5]P)$. Thus the smoothing acts on the normalized $R$ output by $\pm(25+5[\langle5\rangle])/2$, up to the fixed generator translation and a unit basis factor. Its residue is $\pm15$, nonzero. The combined equality proves (1) for precisely $A$ defined above. Replacing this $g$ by a completed-zeta divisor sum changes at most a common sign and an additive constant; the latter is removed in $H$.

Finally the $(i+j)$-degree polynomial $d\mapsto d^i(d^p)^j$ on the two-dimensional additive group has zero mixed finite differences of every larger total order; this proves (2). Write $h_\ell=[Y^{\ell M}]g(Y)\bmod p$. For $\ell\le p$, the local law gives $[d]z=z/(1-dz)\bmod z^{p+1}$, as in [the full normal-basis expansion](../results/R1231-two-native-inert-directions-and-one-low-coefficient.md). Thus $h_\ell=0$ for $1\le\ell\le\min(s,p)$. For instance $h_{4,+}\ne0$ or $h_{5,-}\ne0$ suffices separately for finiteness of the corresponding entire usual primary group. The initial two-variable minors argument is over $(p,I)$; the exact augmentation refinement below upgrades it to the integral inclusion $A\in I_R^s$. A comparison of these original wild moments with the nonzero third and fourth derivatives *in the curve parameter* from [the fixed contact computation](../notes/2026-12-07-the-two-fixed-contact-orders-and-the-original-transverse-units.md) remains to be proved. No infinitude claim follows here.


### Pure two-variable augmentation at the actual infinite Selmer corank

Let $\mathfrak a=\ker(\Lambda\to\mathcal O)$ and let $r=\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E/\mathbf Q)$. This $r$ counts the divisible part of the usual $\Sha$ together with the rational rank. Localize the complete free complex at $\mathfrak a$; its residue field is $K_p$. Derived specialization gives the usual global $V=T[1/p]$ cohomology, with the stated tame conditions. The same restriction and isogeny splitting identifies the $K_p$ dimension of its usual finite Selmer group with $r$. At $p$ the local finite subspace has $K_p$ dimension one, by the local point logarithm and the lattice identification above. Thus the kernel of localization of the finite Selmer group at $p$ has dimension at least $r-1$. Poitou–Tate gives the same lower bound for $\dim_{K_p} H^2(C\otimes_\Lambda^{\mathbf L}K_p)$: use the strict Selmer subspace for $V^\vee(1)$, whose usual rank is again $r$ by coefficient conjugation. Its classes vanish also at the bad places by the local vanishing already checked. Global duality identifies the kernel of localization on $H^2$ with the dual of the strict kernel on $H^1$ for this dual representation (over the chosen set of places). In the matrix $B$, the same lower bound applies to the residual cokernel at $\mathfrak a$. The signed minors and hence the localized elliptic unit vector have coefficients in $\mathfrak a^{r-1}\Lambda_{\mathfrak a}$ if $r\ge1$. In fact
$$
  \mathfrak a^j\Lambda_{\mathfrak a}\cap\Lambda=\mathfrak a^j.
$$
Indeed write the two power-series variables as $X,Y$. Multiplication modulo $(X,Y)^j$ by any element with nonzero augmentation is injective, by its nonzero diagonal in the total-degree filtration of the finite free $\mathcal O$-module. Applying this entrywise and then localizing the cochain at $p$ gives the integral two-variable inclusion
$$
 \mathrm{loc}_p(\mathbf z)\in\mathfrak a^{r-1}H^1_{\rm Iw}(K_p,T).
 \tag{4}
$$
Here the local module is free over $\Lambda$. This proof does not divide an elliptic unit in global $H^1$ by an augmentation generator.

There is an exact refinement of (3), at all $p$-adic precisions. The sum of $g_u$ over all primitive $p^2$-points is $(p^2+p)g_u(0)$, by subtracting the once-differentiated $[-p]$-norm from the twice-iterated one. There are $q$ wild conjugates of the tame average, and $\mathrm{Tr}(z)=Mp$. Hence
$$
 \operatorname{aug}\Theta(u)
   =\frac{(p^2+p)/M-q}{Mp}\,g_u(0)
   =\frac{1+2p-p^3}{(p^2-1)^2}\,g_u(0).                              \tag{5}
$$
In particular this is an exact unit multiple of $g_u(0)$, including its sign for the stated trace convention.

Lift the row $\Theta$ from $R$ to a row $\widetilde\Theta$ over $\Lambda$, by lifting its two entries in any local basis. Every such lift specializes at augmentation to exactly (5), because the augmentation of $\Lambda$ factors through $R$. At the residue field of $\Lambda_{\mathfrak a}$ the kernel of the augmented square matrix therefore contains the entire finite Selmer group of dimension $r$, by the characteristic-zero dual exponential. Pivot removal as above, followed by contraction of $\mathfrak a^r\Lambda_{\mathfrak a}$, proves
$$
 \widetilde\Theta(\mathrm{loc}_p\mathbf z)\in\mathfrak a^r,\qquad
 A\in(\ker(R\to\mathcal O))^r.                                          \tag{6}
$$
More generally the first inclusion holds for every integral $\Lambda$-linear functional on the local module whose exact augmentation kills $H^1_f(K_p,V)$. This yields vanishing of the full characteristic-zero Taylor jets below $r$ in both variables for these bounded functions. One must use $r$ in this assertion; finite residual Sha can increase $s$ without increasing $r$. At the *first finite wild layer* one even has $A\in I_R^s$ for every $s$, where $I_R=\ker(R\to\mathcal O)$. Here $\operatorname{aug}A=0$ exactly by (5) and the original characteristic-zero zero $g(0)=0$. For any generator $T=[d]-1$ the order-$p$ binomial relation is $pT\cdot v=-T^p$ with $v\equiv1\bmod I_R$ a unit of $R$. Hence $pI_R\subset I_R^p$, and $p^aI_R^b\subset I_R^{b+a(p-1)}$ for $b\ge1$. Expand (1) by binomial ideals. All terms with $b\ge1$ belong to $I_R^s$; the term $p^s c$ with $b=0$ must have $\operatorname{aug}c=0$ and belongs there too. This finite quotient argument does not replace $r$ by $s$ in the characteristic-zero two-variable statements before taking the quotient.


### A specified analytic character and its original local function

There is a canonical analytic row, over $\mathbf C_p$ after choosing the Lubin–Tate Fourier period $\Omega_p$. It does not require choosing $\widetilde\Theta$. Use [Schneider–Teitelbaum, $p$-adic Fourier theory, Theorems 2.3 and 3.6](https://ems.press/content/serial-article-files/25890). To the rigid function $g_u(Y)$ on the open unit disk attach its locally $K_p$-analytic distribution $\nu_{g_u}$ on $\mathcal O$. For one variable $s'$ in the closed unit disk put
$$
 \mathcal M(u;s')=\int_{\mathcal O^\times}
        \langle x\rangle^{s'}\,d\nu_{g_u}(x),\qquad
 \langle x\rangle=x/\omega(x).
$$
The expression is analytic on a neighborhood of that disk. On each of the finitely many unit residue disks the logarithm is divisible by $p$ in the unit disk analytic norm. The exponential series therefore converges as a series of locally analytic test functions for $|s'|<p^{1-1/(p-1)}$, on every strictly smaller closed disk. Applying the distribution gives the claimed analytic function. Coleman interpolation is continuous in the inverse-limit topology: evaluation of integral norm-fixed series is continuous from the compact coefficient space to the Hausdorff inverse limit of units, and the Coleman bijection gives a homeomorphism (one may take principal units before the scalar extension). Coefficient convergence of integral series gives uniform convergence on every closed subdisk of the open source disk; the Fourier isomorphism identifies this with the distribution topology. In particular the group action and the following calculation extend continuously from finite group-ring combinations. Equivalently use the universal Kummer pairing and the two local free generators.

Dilation $Y\mapsto[\rho(b)]Y$ corresponds to pushing the distribution forward by $x\mapsto\rho(b)x$. After cancellation of the derivative scalar by the Tate twist, $\mathcal M$ is a row over the map $\gamma\mapsto\langle\rho(\gamma)\rangle^{s'}$ on $\Lambda$. In a rational basis of principal-unit logarithms with one real and one trace-zero direction this map has nonzero derivative on both basis vectors; it is the $K_p$-linear logarithm of $\rho$, as opposed to its trace or its trace-zero projection alone. The two groups $\operatorname{Gal}(K_\infty/K)$ and $\operatorname{Gal}(K_{p,\infty}/K_p)$ were identified above.

The Fourier average of the $q$ characters parameterized by $E[p]$ is $\mathbf 1_{p\mathcal O}$. Thus
$$
 \mathcal M(u;0)=g_u(0)-q^{-1}\sum_{S\in E[p]}g_u(S)
                =(1+1/p)g_u(0).
$$
Append this explicit analytic row to $B$ after the indicated map to $\mathbf C_p[[s']]$. At $s'=0$ the residual kernel contains the finite Selmer group with characteristic-zero coefficients, by the same exact reciprocity law. The signed-minors formula and elimination give $\operatorname{ord}_{s'=0}\mathcal M(\mathrm{loc}\,\mathbf z;s')\ge r$. The $5$-smoothing has factor $\pm(25+5\langle5\rangle^{s'})/2$ up to an invertible generator change, hence the same order holds for the *original* distribution associated to $g=D\log\Phi$. Its tame average gives exactly the same function, since the test functions are invariant under $\mu_M$. In particular the original integrals of $\mathbf 1_{\mathcal O^\times}\log(\langle x\rangle)^j$ vanish in characteristic zero for $0\le j<r$.

This function is nonzero for each of the primes in the theorem. In fact, for every positive multiple $m$ of $M$, differentiation of the Fourier character at zero gives the exact value
$$
 \mathcal M(g;m)=
 \left(1-\frac{(-p)^{m+1}}q\right)\Omega_p^{-m}(D^m g)(0).
$$
Here $\mathcal M(g;m)$ denotes the integral defined from the original $g$. On units its test function is $x^m$; for the omitted residue disk use the finite Fourier average above with the same moment inserted, and differentiate the once-iterated Coleman norm identity $m$ times. In the complex uniformization $g$ is, up to sign and a constant, the signed sum of completed Weierstrass zeta functions at the original conductor shifts. Its $m$-th derivative at zero for $m\ge2$ is up to fixed nonzero period and factorial factors the absolutely convergent lattice sum of $\varepsilon(v)/v^{m+1}$ over primitive residue classes. Since the finite character is quadratic, $m$ is even, and the ideal character is the original one, this is a nonzero scalar times $L(\bar\psi^{m+1},m+1)$. Its Euler product converges absolutely and is nonzero for $(m+1)/2>1$ in unitary normalization. Thus the analytic order is finite at every such $p$. No uniform upper bound separating it from $4$ or $5$ follows from these positive-weight values.
## 2. Every positive multiple of the tame order

For either of the [two twists by $506$](../notes/2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md), use its entire native Kato function $\Phi$, its invariant coordinate $z=I(t)$ and its original series
$$
 G(z)=(D\log\Phi)(t(z))=\sum_{m\ge0}f_m z^m,\qquad D=d/dz .
$$
The normalized invariant differential is that of the curve in question. The $f_m$ are fixed algebraic numbers, indexed independently of the primes. Let $p$ be any sufficiently large good inert prime, $q=p^2$, $M=q-1$, $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$ and $r=\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E/\mathbf Q)$. For **every** integer $l\ge1$,
$$
 v_p\!\left(p^{l-1}f_{lM}\right)\ \ge\
 \max\big\{s,\,(r-1)(1+v_p(l))\big\}.                             \tag{1}
$$
Here the curves have positive rank. In particular if the usual primary group is infinite, then
$$
\begin{array}{c|ccccc}
 &f_M& f_{2M}& f_{3M}&f_{4M}&f_{5M}\\ \hline
 E_{506}  &p^4&p^3&p^2&p&1\\
 E_{-506} &p^5&p^4&p^3&p^2&p
\end{array}                                                      \tag{2}
$$
means divisibility in the local coefficient ring at the original fixed CM point. The positive and negative thresholds use $s\ge4$ and $s\ge5$ respectively, as in the [two-variable determinant and original local series](../notes/2026-12-07-the-entire-first-wild-selmer-augmentation-bound-on-the-two-minus-seven-twists.md). These conclusions retain the coefficients before the change to the strict Lubin–Tate parameter. For example the terms with $f_M/p^2$ and $f_{2M}/p$ in the [full third coefficient](../notes/2026-12-07-the-fixed-complementary-scalar-and-the-third-quartic-coefficient.md) vanish modulo $p$ under either hypothesis of (2). The formula for that third coefficient on arbitrary integral sources still contains both.

### Scaled inverse and the residual row

Write $\ell$ for the strict Lubin–Tate logarithm with $\ell(Y^q-pY)=-p\ell(Y)$ and $Y(z)=\ell^{-1}(z)$. A general local Iwasawa class $u$ in the twisted integral free module of the determinant theorem has an integral Coleman logarithmic derivative $g_u(Y)=\sum_{n\ge0} c_n(u)Y^n$, extended linearly on the coefficient lattice. The derivative is taken in the invariant direction and agrees with the native $G$ after the change of coordinate. Tame averaging leaves exactly the exponents divisible by $M$. For $m=lM$ define the scalar row
$$
 C_l(u)=p^{l-1}[z^{lM}]g_u(Y(z)).
$$
Choose $\pi^M=p$. The scaled logarithm $L(Z)=\ell(\pi Z)/\pi$ has every coefficient in $\mathcal O=\mathcal O_{K_p}$ itself: the coefficient in degree $1+jM$ is $p^j\ell_{1+jM}$, independently of the choice of $\pi$. Its reduction modulo $p$ is $Z-Z^q$. Indeed the only exponents in $\ell$ are $1+jM$ by the Teichmüller automorphisms. At $j=1$ its coefficient is $-1/(p(1-p^M))$. At $j\ge2$, integrality of the invariant differential $\ell'$ bounds the denominator by the $p$-part of $1+jM$. For $j=2$ this is a unit and for $j\ge3$ one has $1+jM<p^j$. These terms acquire a factor $p$ after scaling. Its inverse $U(Z)=Y(\pi Z)/\pi$ is therefore integral, with
$$
 \bar U(Z)=\sum_{n\ge0} Z^{q^n},\qquad \bar U-\bar U^q=Z.
$$
Substituting $z=\pi Z$ scales a term of degree $lM$ by $p^l$. After deleting the constant and dividing by $p$, all terms on both sides are in $\mathcal O[[Z]]$: a term of degree $jM$ supplies $\pi^{jM}/p=p^{j-1}$. The inverse $U$ is already over $\mathcal O$ by formal inversion. Thus in the base field, without any help from the global class,
$$
 C_l(u)=[Z^{lM}]\sum_{j=1}^{l}p^{j-1}c_{jM}(u)\,U(Z)^{jM}.
$$
There is no contribution from $c_0$ to a positive power. Hence the row is integral and
$$
 C_l(u)\equiv b_l c_M(u)=b_l g_u(0)\pmod p,\qquad
 b_l=\binom{ql-1}{l-1}\bmod p.                                 \tag{3}
$$
For the scalar write $\bar U=ZH(Z^M)$; then $H=1+wH^q$. Lifting this last equation with integral coefficients and using Lagrange inversion yields $[w^{l-1}]H^{q-1}=(q-1)\binom{ql-1}{l-1}/(ql-1)$. The last denominator is a $p$-unit and the prefactor is one modulo $p$. In particular $b_l=(-1)^{l-1}$ if $1\le l\le p$ and $b_{p^a}=1$ for every $a\ge0$, by Lucas's theorem. The identity $c_M(u)\equiv g_u(0)$ is the once-differentiated Coleman norm evaluated on $E[p]$, as proved in equation (3) of the determinant note. Reduction commutes with extending the integral coefficient lattice.

For $\gamma\in\Gamma$, the twisted Coleman action on $g_u$ is dilation by $[\rho(\gamma)]$ with the derivative scalar already cancelled by the Tate-module dual generator. Thus $C_l$ is a row for the specialization $\Lambda=\mathcal O[[\Gamma]]\to\mathcal O$ given by $\gamma\mapsto\rho(\gamma)^{lM}$. It is integral and continuous: it is given in a local free basis by the two scalars calculated above, or directly by a finite Taylor coefficient of the continuous Coleman map. This character reduces to augmentation modulo $p$.

Append this specialized row after localization to the same two-term global matrix $B$ of the determinant theorem. By (3) the new residual row kills the entire residual local finite Kummer condition. Indeed a local point class lifts to an integral class whose dual exponential is zero, and the residual functional of $g_u(0)$ is given by the reciprocity statement in that theorem. Thus the residual kernel of the augmented square matrix contains the $s$-dimensional Selmer group. Removing unit pivots leaves at least $s$ rows and columns with every entry divisible by $p$. The determinant belongs to $p^s\mathcal O$. The signed-minors description identifies it up to an integral unit with $C_l$ on the original smoothed elliptic-unit vector. On this row the smoothing multiplier is $\pm(25+5\langle5\rangle^{lM})/2$, together with an invertible change of generator; its reduction is $\pm15$. The prime-to-$p$ average also preserves this coefficient exactly. This proves the first bound in (1) for the unsmoothed $\Phi$.

For the second bound use the integral inclusion of that same local vector in $I_\Gamma^{r-1}H^1_{\rm Iw}(K_p,T)$, where $I_\Gamma$ is the augmentation ideal, proved over characteristic zero and contracted in the determinant note. Every $\rho(\gamma)^{lM}-1$ belongs to $p^{1+v_p(l)}\mathcal O$ by the binomial theorem, since $\rho(\gamma)\in1+p\mathcal O$. Apply the integral row. This argument uses the genuine corank $r$; finite $p$-torsion in the usual Tate–Shafarevich group contributes only to the residual bound in (1).

### Growth of this same algebraic sequence at a fixed prime

For completeness let $e_p$ be the vanishing order at zero of the **original** analytic moment $\mathcal M(g;s')$ specified in the determinant note. It is finite there by the nonzero positive-weight Euler products and satisfies $e_p\ge r$. Then for all sufficiently large $k$ (depending on $p$) one has the exact affine growth law
$$
 v_p\!\left(p^{p^k-1}f_{p^kM}\right)=k e_p+c_p .               \tag{4}
$$
Indeed the original moment evaluates at every positive multiple $m$ of $M$ to
$$
 (1-(-p)^{m+1}/q)\Omega_p^{-m}\,m! f_m .
$$
The first factor is a unit for these $m$. By [Schneider–Teitelbaum, Lemma 3.4(b)](https://ems.press/content/serial-article-files/25890), $v_p(\Omega_p)=1/(p-1)-1/M$, since $K_p/\mathbf Q_p$ is unramified quadratic. For $m=p^k M$ its digit sum in base $p$ is $2(p-1)$, so Legendre's formula gives $v_p(\Omega_p^{-m}m!)=p^k-2$. Therefore the valuation on the left of (4) is $1+v_p(\mathcal M(g;p^kM))$. The first nonzero Taylor coefficient of $\mathcal M$ at zero dominates for large $k$, giving (4). The constants and the point where this equality starts can depend on $p$. Neither (1) nor the nonzero complex critical values by themselves give a uniform upper bound for $e_p$ as $p$ varies.

## 3. The conjugate coefficient line and the single original weight-p coefficient

Use either fixed quadratic twist by $506$ in its own native formal coordinates. Put $q=p^2$, $M=q-1$ at a sufficiently large good inert prime and let $f_n=[z^n]D\log\Phi(t(z))$ be the coefficients of its complete function. With $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$, the complementary finite character gives
$$
 \boxed{\qquad v_p(f_{p-1+lM})\ge s-l\qquad(l\ge0).\qquad}           \tag{1}
$$
This is a second row of the [two-variable global determinant](../notes/2026-12-07-the-entire-first-wild-selmer-augmentation-bound-on-the-two-minus-seven-twists.md); its indices supplement the [first scalar rows](../notes/2026-12-07-an-integral-selmer-bound-for-every-invariant-logarithm-coefficient-on-the-two-quadratic-twists.md). In particular, on the positive twist an infinite usual primary group forces $p^4\mid f_{p-1}$, and on the negative twist it forces $p^5\mid f_{p-1}$. A failure for one of the two curves proves finiteness on that curve. All these coefficients are taken on the original fixed curve before changing to its strict Lubin–Tate parameter.

### Two distinct scalar operations

Use the same $\mathcal O=\mathcal O_{K_p}$, residue field $k=\mathbf F_q$, physical Tate character $\rho$, formal variable $Y$, compatible sequence of division points, invariant derivative $D$ and Coleman function for each actual unit as in the determinant argument. Write $\sigma$ for the nontrivial automorphism of $\mathcal O/\mathbf Z_p$, and $\bar\rho=\sigma\circ\rho$. Form the module of norm-compatible units tensored *externally* with $\mathcal O$. On it use the semilinear isomorphism
$$
 \iota\left(\sum_i U_i\otimes a_i\right)=\sum_i U_i\otimes\sigma(a_i).
$$
It fixes each actual unit $U_i$, at every layer. The same scalar operation on the complete global and local complexes sends the coefficient character $T=\rho^{-1}(1)$ to $T'=\bar\rho^{-1}(1)$, since the cyclotomic character takes rational $p$-adic values. The dual Tate basis is replaced by its conjugate basis. It sends the finite Kummer subspaces to each other: the two coefficient-conjugate lattices are the CM lattices on the same underlying $p$-adic representation, with the corresponding point Kummer maps. Equivalently the Weil identification exchanges the dual-conjugate CM lines, and the underlying point Kummer map is defined integrally. The global residual Selmer dimension on the conjugate complex is thus the same $s$. Applying $\iota$ to the integral free presentation, its determinant basis and its primitive elliptic-unit vector gives the corresponding presentation and vector for $T'$. This operation fixes the group elements and acts on the character values in the group-ring coefficients. It does not replace the curve, the physical formal coordinate or the invariant differential by their conjugates.

Let $\omega$ be the Teichmüller part of $\rho$. The actual unit in the second complex has idempotent
$$
 e_{\omega^p}=\frac1M\sum_{a\in\mu_M}a^{-p}[a]=\iota(e_\omega).
$$
In the physical coordinate $[a]Y=aY$. If $g_U=D\log\operatorname{Col}(U)$, one has $g_{[a]U}(Y)=a g_U(aY)$. Consequently
$$
 g_{e_{\omega^p}U}(Y)=\sum_{n\equiv p-1\ (M)}[Y^n]g_U(Y)\,Y^n.       \tag{2}
$$
For $\gamma$ in the wild group the dual twist cancels $\bar\rho(\gamma)$, while physical differentiation gives $\rho(\gamma)$. The scalar row extracting the invariant-logarithm coefficient in degree $m=p-1+lM$ therefore transforms by $\rho(\gamma)^{m+1}/\bar\rho(\gamma)$. On tame inertia this character is trivial because $a^{m+1}=a^p$; on the wild group it reduces to $1$ modulo $p$.

### Residual finite kernel and the entire old divisor

Let $Y(z)=\ell^{-1}(z)$ and $U_*(Z)=Y(\pi Z)/\pi$ for $\pi^M=p$. The scaled inverse $U_*$ belongs to $\mathcal O[[Z]]$ and reduces to $\sum_{i\ge0} Z^{q^i}$ by the proof of the first scalar rows. For a local vector $u'$ on this conjugate component, write $c_n(u')=[Y^n]g_{u'}(Y)$. Its integral scalar row is
$$
 B_l'(u')=p^l[z^m]g_{u'}(Y(z))
     =[Z^m]\sum_{j=0}^l p^j c_{p-1+jM}(u')\,U_*(Z)^{p-1+jM}.        \tag{3}
$$
Here the common scaling factor $\pi^{p-1}$ is cancelled on both sides before the coefficient is taken, so the displayed expression lies in the unramified base ring. Writing $\bar U_*=ZH(Z^M)$ gives $H=1+wH^q$. Lagrange inversion on the integral lift of this last relation gives
$$
 B_l'(u')\equiv b_l' c_{p-1}(u'),\qquad
 b_l'=\frac{p-1}{ql+p-1}\binom{ql+p-1}{l}
        \equiv\binom{ql+p-1}{l}\pmod p.                            \tag{4}
$$
The denominator is prime to $p$. At $l=0$ the scalar is one.

For a single physical unit $U_i$, the functional equation gives $\ell'(Y)=(1-pY^M)\ell'(Y^q-pY)\equiv1\bmod p$ in integral power series by iteration. Thus $g_{U_i}\equiv(\operatorname{Col}(U_i))'/\operatorname{Col}(U_i)\bmod p$. Expanding an integral unit power series in Euler factors $1-a_jY^j$ gives
$$
 c_{p-1}(U_i)\equiv c_0(U_i)^p\pmod p
$$
(the constant coefficient of the unit can first be divided out). Indeed in the logarithmic derivative times $Y$ the only divisors of $p$ are $1,p$, and the term with factor $p$ disappears. For the external scalar extension one must therefore use
$$
 c_{p-1}(u')\equiv\sum_i a_i c_0(U_i)^p
       =\sigma\!\left(\sum_i\sigma(a_i)c_0(U_i)\right)
       =\sigma\big(g_{\iota u'}(0)\big)\pmod p .                     \tag{5}
$$
The outer $\sigma$ in (5) acts on a **residue-field scalar after evaluation**. It does not act on the analytic variable, the physical torsion points or the source function. The formula extends continuously from finite tensors. By the local reciprocity and lifting step for the first complex, $g_{\iota u'}(0)$ reduces to zero on the residual finite Kummer subspace. Equations (4)–(5) prove the same vanishing for the new integral row.

At each $p^n$-division layer, apply $\iota$ to the original Johnson-Leung–Kings vector with its trace of the mixed-conductor elliptic unit. The actual unit and each of the original conductor shifts stay fixed by definition of $\iota$. More explicitly the CRT relative norm is the product over exactly the positive $\varepsilon(v)$ old labels, where $\varepsilon=\chi_\pm$ is the original quadratic old character of the twist in question. The factors changing the compatible old mark by $(-p)^{-n}$ preserve this signed family since $\varepsilon(-p)=1$. In the same physical unit tower, the quotient of this product by its value at $-P$ is the signed product over *all* original marks. Kato's smoothing divisor gives the identity
$$
 U(P)/U(-P)=\Phi(P)^{-25}\Phi([5]P)^{-1}.
$$
The constants agree at $O$, as in the [complete signed divisor calculation](../notes/2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md). Both $e_\omega$ and $e_{\omega^p}$ are odd. It follows in the second component that $2e_{\omega^p}U=-e_{\omega^p}(25\Phi+[5]\Phi)$ in additive unit notation. CRT generator changes are Galois units, and the trace scalar $M$ is a unit. This identity of Coleman functions, followed by applying (3), gives the original $p^l f_m$ times $\pm(25+5^{m+1})/2$ up to a generator unit. Since $m+1\equiv1\bmod(p-1)$, this multiplier is $\pm15\bmod p$.

Specialize the globally conjugated matrix over $\gamma\mapsto\rho(\gamma)^{m+1}/\bar\rho(\gamma)$ and append (3) after localization. Its residual kernel contains the $s$-dimensional usual Selmer subspace by (5). Unit-pivot elimination puts the determinant in $p^s\mathcal O$; the primitive signed-minors identity and the smoothing unit identify this determinant with the stated original coefficient up to a unit. This proves (1). Even if $p\mid l$, the two embeddings in the specialized wild character remain present. No extra factor $p^{v_p(l)}$ on every wild generator was used.

Finally the [complete first normal derivative identity](../notes/2026-12-07-the-entire-high-quartic-coefficient-as-one-normal-derivative.md) gives
$$
 f_{q+p-2}\equiv
     \frac{\sigma((\partial_a f_{p-1})/p)}{\partial_a\mathscr H}
       \pmod p
$$
in the original model, where the denominator is a unit. Equation (1) with $l=1$ and the known rank at least two therefore gives $p^2\mid(\partial_a f_{p-1})(a_0)$ on each curve. With $l=0$ the entire valuation test uses just $f_{p-1}$ on one fixed curve, independently of this derivative. A proof that one of the two bounds forced by an infinite primary group fails at infinitely many distinct primes remains open.

## 4. Consequences at the fixed CM point and the remaining quantifier

The universal rational-rank bounds give, on all sufficiently large inert primes,
\[
 f_{p-1,+}\in p^2,\quad f_{p-1,-}\in p^3,\qquad
 f_{q+p-2,+}\in p,\quad f_{q+p-2,-}\in p^2.
\]
Thus the first normal derivative comparison in R1260 has
\((\partial_a f_{p-1,\pm})(a_0)\in p^2\).
In particular the derivative contribution to the former third-coordinate formula is zero modulo \(p\); the original source and the full formal-logarithm correction have been retained throughout.

If the entire usual primary group is infinite, the stronger necessary table is
\[
\begin{array}{c|ccccc}
 &f_{p-1}&f_{p-1+M}&f_{p-1+2M}&f_{p-1+3M}&f_{p-1+4M}\\ \hline
 E_{506}&p^4&p^3&p^2&p&1\\
 E_{-506}&p^5&p^4&p^3&p^2&p
\end{array}
\]
together with the first-window table in §2 and all the mixed moments in §1. The entries indicate divisibility, not equality of valuations.

For example \(v_p(f_{p-1,+})<4\) gives \(s_+\le3\), hence rank exactly two and \(\Sha(E_{506}/\mathbf Q)[p^\infty]=0\) by R1252 and the fixed parity. Likewise \(v_p(f_{p-1,-})<5\) gives rank exactly three and the entire negative primary group zero. It is enough to prove that the two original inequalities do not hold simultaneously at every sufficiently large inert prime. Nothing in this result proves that assertion.

R1261 proves exact normal contact orders two and three, and the units
\[
 \partial_a^3f_{p-1,+}=-3D\,\partial_a^2J_{0,+},\qquad
 \partial_a^4f_{p-1,-}=-4D\,\partial_a^3J_{0,-}\pmod p .
\]
These are derivatives in the curve parameter. Their conversion into the actual deeper coefficient windows or mixed wild moments, with every denominator and end term, remains a separate step. The current zero of the value and first derivative cannot by itself kill these higher derivatives.

### Audit record

The second-window proof was committed as 4810b1b44ade2bc59832f0978d02bd6a60ea0999 and read in full by the root agent. The audit agent independently checked the external conjugation, the unchanged physical Coleman series, the finite Kummer kernel, the scaled inverse, and the original full-conductor norm. The root separately checked the integral scaled-logarithm argument, the Lagrange factors, \(\ell'\equiv1\), the placement of the residue-field Frobenius in (5), the determinant specialization and both exact smoothing multipliers. This is an integral proof for the entire Selmer group; a single residual basis or a divisible quotient was not substituted.
