# The supersingular Steinberg symbol on the full wild circle and the original plus second coefficient

**已证明。** 对每个充分大的 $p\equiv3\pmod8$，把 Gaussian 权 $p+1$ 的同一个本征模符号在真实导子 $137p^3$ 的全部正号中央路径上取值。模 $p$ 的完整群环像是原 $E_{137}$ 在导子 $p^2$ 的 Mazur–Tate 元的转移，保留 $137$ 的 Artin 平移。指定的第 $p^2-p+2$ 项恰读 Pollack 的原正号二阶系数（下文确定符号）。同一高权线在一条正密度子列有两个本原中央测试。原曲线所需的指定系数非零仍待证明。

## The integral residual line

Let $f=\theta(\psi_1)$ correspond to $E_1:y^2=x^3-x$, with first Fourier coefficient one. Write $F=\theta(\psi_1^p)$, $h=(p-1)/2$, $p\equiv3\bmod8$, $p>3$, $p\ne137$. Both forms have level 32 and trivial central character in classical normalization. Indeed the finite character of the Gaussian primary generator has fourth-power order, its conductor stays $(1+i)^3$ under the odd exponent, and its restriction to rational prime-to-2 units is the same quadratic character. For every good prime $\ell\ne p$ the two Hecke traces agree modulo $p$: at a Gaussian split prime, raising the two roots to $p$ exchanges them modulo the inert prime $p$, and at an inert prime both traces vanish.

For a rational $r$ use the oriented symbol from $\infty$ to $r$, so the holomorphic integral is $2\pi i\int_\infty^r f(z)\,dz$. Write $\phi^\pm$ for the half-sum and half-difference of its evaluations at $r,-r$, divided respectively by $\beta,i\beta$, where $\beta$ is the least positive real period for the minimal differential of $E_1$. Extend by differences to all cuspidal divisors. These are integral at all sufficiently large $p$ since the cuspidal group is finite and the period lattices are commensurable. They have the same away Hecke action as $f$. In particular $\phi^+(\infty,0)=L(E_1,1)/\beta=1/4$.

Here are the multiplicity and lattice checks needed at the moving prime. The residual representation of $E_1$ on inertia has the two distinct fundamental characters of level two exchanged by Frobenius. Indeed CM over the unramified quadratic extension puts inertia inside $\mathbf F_{p^2}^\times$ and good supersingular reduction gives a height-two formal group with nonzero $p$-division parameter of valuation $1/(p^2-1)$. To see the valuation, all nonzero $p$-torsion reduces to zero, and for its formal multiplication-by-$p$ series the coefficient of degree $p^2$ is a unit and all earlier nonlinear coefficients are multiples of $p$. The Newton polygon gives the stated valuation. Inertia thus has order $p^2-1$. This also proves absolute irreducibility of the local and global two-dimensional representations.

At the non-Eisenstein maximal ideal of the away-from-$2p$ Hecke algebra for this representation, the weight-two relative symbol group at level $32p$, in each $J=\mathrm{diag}(-1,1)$ sign, has dimension two in characteristic zero and in characteristic $p$. To check the first count, $S_2(32)$ has dimension one and gives both $p$-old degeneracies. A $p$-new weight-two form (also allowing oldforms at 2) at a level exactly divisible by $p$ has ordinary local representation, with unramified quotient; its semisimplification cannot give this inertial pair. The boundary is Eisenstein. The ordinary local description here is the one in Wiles, *On ordinary λ-adic representations associated to modular forms*, Invent. Math. 94 (1988), [DOI](https://doi.org/10.1007/BF01394275). For reduction use the idempotent factor in the completed finite integral away Hecke algebra before reducing: the level group modulo its central sign has no elliptic stabilizers, and constant compactly supported $H^2$ is the integral orientation line. This does not require two distinct $U_p$ eigenvalues in residue characteristic $p$.

Let $k=\mathbf F_p$. In the permutation module on the $p+1$ lines in $k^2$, constants split off by the sum since $p+1=1$ in $k$. The complementary summand is $\operatorname{Sym}^{p-1}k^2$ by evaluating homogeneous polynomials on the lines. All nonzero representatives of a line give the same value. Polynomials of degree $p-1$ inject by the root bound on the affine line; the sum on the projective line is zero on every monomial, including $X^{p-1}$ where the affine sum $-1$ cancels the value at infinity. The pairing of the permutation module identifies this complement with its dual. Shapiro for $Y_0(32p)\to Y_0(32)$ gives the same decomposition in relative cohomology. For an away correspondence the determinant factors on evaluating degree $p-1$ are trivial modulo $p$. The constant summand has rank one per sign at the stated maximal ideal. The high-weight residual group thus has dimension exactly one per sign.

Choose primitive integral signs of the eigenline of $F$ by Eichler–Shimura, clearing both the polynomial-symbol values and the period in each sign. Their reductions are nonzero, since the primitive class modulo $p$ injects into mod-$p$ cohomology by the exact coefficient sequence. The concrete normalization, whenever the following symbol is nonzero, is to make that reduction equal to
$$
 \Psi^\pm(D,P)=\sum_L P(\ker\delta_L)\phi^\pm(\delta_LD),\quad
 \delta_\infty=\begin{pmatrix}p&0\\0&1\end{pmatrix},\qquad
 \delta_b=\begin{pmatrix}1&b\\0&p\end{pmatrix}\quad(b\bmod p).
$$
These are the two degeneracy maps read on the covering: pull the low symbol back by quotienting by the marked line, then project using the sum-zero coefficient vector. The kernels are $(1,0)$ and $(-b,1)$, and the sum is independent of choices by level equivariance. The $p$-integral eigenline normalized this way will be denoted by $\Phi^\pm$. This elementary argument is the degree-$p-1$ version of the four-line proof at the first fixed Gaussian weight. The plus calibration below applies at every prime under consideration.

## Full wild transfer

Take $d=1$ or $137$, with $\chi_d=1$ or the corresponding even quadratic primitive character. Set $C_r=(\mathbf Z/p^r)^\times/\mu_{p-1}$ and denote the group label of an integer prime to $p$ by $[a]_r$. For $a\bmod m$ write $D_{a,m}=(\infty,a/m)$, $P_{a,m}=(mX-aY)^hY^h$. This polynomial gives the actual weight-$p+1$ central path integral, up to the same explicit Mellin factor for all $a$ of the given denominator. For $r\ge1$, form
$$
 \mathcal G_r^d=\sum_{a\in(\mathbf Z/dp^r)^\times}
 \chi_d(a)\chi_{-p}(a)[a]_r\Phi^+(D_{a,dp^r},P_{a,dp^r}).
$$
Complex conjugation gives sign plus since $h$ and $\chi_{-p}$ are both odd. Translation by an integer transports the divisor and its polynomial together. In the Steinberg coefficient module, $\chi_{-p}(a)P_{a,dp^r}=(-1)^hY^{p-1}$. The infinity-kernel contributes zero. Each other evaluation contributes $(-1)^h$ times the low symbol at $(a+dp^r b)/(dp^{r+1})$. The $p$ terms above $a$ have the same character and the same label in $C_r$. Therefore
$$
 (-1)^h\mathcal G_r^d =
 \sum_{a\in(\mathbf Z/dp^r)^\times}\chi_d(a)[a]_r
 \sum_{b\bmod p}\phi^+(D_{a+dp^r b,dp^{r+1}})\pmod p .
$$
For $r\ge2$, the inner sum equals $-\phi^+(D_{a,dp^{r-1}})$ exactly, by $T_p f=0$ and the missing isogeny $\delta_\infty$. Regroup the $p$ lifts of each unit $v\bmod dp^{r-1}$. Their evaluations at denominator $dp^{r-1}$ agree by integral translation, and their labels run once over the whole fiber of $C_r\to C_{r-1}$. Thus
$$
 \mathcal G_r^d=(-1)^{h+1}\operatorname{Ver}_{r-1}^{r}\Theta_{r-1}^{(d)}
 \quad\hbox{in }k[C_r],\qquad
 \Theta_t^{(d)}=\sum_{v\in(\mathbf Z/dp^t)^\times}
  \chi_d(v)[v]_t\phi^+(D_{v,dp^t}) .
$$
Here $\operatorname{Ver}$ adds all lifts of each basis vector.

At $r=1$ count separately the omitted multiples of $p$. If $S_j$ sums all $v\bmod dp^j$ prime to $d$, weighted by $\chi_d(v)$, without imposing the $p$-unit condition, then $S_1=-\chi_d(p)S_0$ by $T_p=0$ and $S_2=-pS_0$ by the same correspondence applied once more. Removing the multiples of $p$ from $S_2$ gives $(1-p)S_0$. Thus for $d=1$ the prospective plus residual symbol evaluates to $(-1)^h(1-p)/4$. This proves its nonvanishing, fixes $\Phi^+$, and proves both full-transfer formulas with that normalization.

## Return to the Néron symbol of $E_{137}$

Let $\Theta_t(E_d)=\sum_{c\in(\mathbf Z/p^t)^\times}[c]_t[c/p^t]^+_{E_d}$ use the normalized first-coefficient-one eigenform of $E_d$ and the least positive real Néron period. In characteristic zero, for $t\ge1$,
$$
 \Theta_t^{(d)}=\chi_d(p)^t[d]_t\,\Theta_t(E_d).
$$
Indeed twist the Fourier expansion by translating $f$ through every $b/d$ with coefficient $\chi_d(b)/\tau(\chi_d)$. For $d=137$ the Gauss sum is $\sqrt d$ in the usual complex embedding. The new normalized period is $\beta/\sqrt d$ under the real twist isomorphism; the displayed equations $E_d:y^2=x^3-d^2x$ are minimal at 2 and $d$ (at 2, the discriminant has valuation six). The numerators in this translation are $a=dc+p^tb$. They exhaust all required labels, with $\chi_d(a)=\chi_d(p)^t\chi_d(b)$ and $[a]_t=[d]_t[c]_t$. For $d=1$ the same identity is immediate.

Choose $[1+p]$ as common generator and use $X=[1+p]_3-1$ and $T=[1+p]_2-1$. In $k[C_3]=k[X]/X^{p^2}$ the transfer is $X^{p^2-p}$ times any lift of its input, since the kernel has norm $\Phi_{p^2}(1+X)\equiv X^{p^2-p}$. For the signed measure let $L^+_{E_{137}}$ have the preceding minimal positive period and the same generator and Gauss-sum convention. Pollack–Rubin (10) at order $p$ gives exactly
$$
 \chi(L^+_{E_{137}})=-\tau(\chi)L(E_{137},\bar\chi,1)/\Omega^+
 =-\chi(\Theta_2(E_{137})) .
$$
Here the factor $\omega^+_1$ is the empty product. It follows over $\mathbf Z_p[C_2]$ that their sum is an integral multiple of the group norm of $C_2$: the evaluations at all nontrivial characters are zero, so the coefficients are equal. This norm reduces to $T^{p-1}$. In particular the coefficients of degrees $0,1,2$ of $\Theta_2(E_{137})$ are the negatives of those of $L^+_{E_{137}}$ modulo $p$ (take $p\ge7$). If both measures use the total real volume instead, both low normalizations scale by the same factor $1/2$.

There are two independent rational points of $E_{137}$. The usual Selmer group over $\mathbf Q$ injects into the invariants of the plus Selmer group upstairs: the global restriction kernel is zero by $E_{137}[p](\mathbf Q_\infty)=0$ (irreducibility and the pro-$p$ cyclic quotient), and the usual Kummer image at the ground $p$-adic field belongs to the plus local condition. Away from $p$ the local Kummer image for $p^\infty$ is zero at the finite level. Thus the signed dual has coinvariant rank at least two. The order at $(T)$ of its characteristic ideal is at least two by the structure theorem localized at $(T)$. Pollack–Rubin Theorem 7.3 identifies that ideal with $(L^+_{E_{137}})$. In particular the constant and linear coefficients above vanish, and multiplication by $[137]_2$ does not change the quadratic one. Since $h$ is odd and $\chi_{137}(p)^2=1$, the resulting exact residue is
$$
 [X^{p^2-p+2}]\mathcal G_3^{137}=[T^2]\Theta_2(E_{137})
 =-[T^2] L^+_{E_{137}}\pmod p .
$$
A unit here forces the order at $(T)$ to be exactly two, hence the usual Selmer corank to be at most two. Its quotient by the two-dimensional Mordell–Weil divisible part is then finite. This implication concerns the whole usual $\Sha(E_{137}/\mathbf Q)[p^\infty]$. No ordinary local condition at a supersingular prime has been inserted.

## Two genuine central units on the same high form

On the positive-density subray $(137/p)=-1$ the tame $d=137$ central cycle with sign minus also gives a unit for all sufficiently large $p$. Indeed for $d=1,137$ evaluate $\sum_{a\bmod d}\chi_d(a)\Psi^-(D_{a,d},P_{a,d})$. The infinity kernel again contributes zero, and the other kernels contribute $(-1)^h\chi_{-p}(a+db)$. Ranging over $b$ and taking $\chi_d$ gives precisely $(-1)^h$ times the lower minus symbol weighted by the primitive character $\chi_{-dp}$. The odd Gauss sum is $i\sqrt{dp}$, hence the value is $(-1)^h\sqrt{dp}\,L(E_{dp},1)/\beta$.

For $d=137$, put $n=137p$ and order the two primes as $137,p$. In the odd Monsky matrix $\left(\begin{smallmatrix}A+D_{-2}&D_2\\D_2&A+D_2\end{smallmatrix}\right)$ over $\mathbf F_2$, the two off-diagonal Legendre bits are one, $A$ is the all-one matrix, $D_{-2}=0$, and $D_2=\operatorname{diag}(0,1)$. The top equations force $x_1=x_2$ and $y_2=0$, the first lower equation forces $y_1=0$, and the other forces $x_2=0$. The pure 2-Selmer group vanishes. For the full matrix convention see [Monsky's matrix as reproduced in Zhang, §2.1, (2.4), (2.5), (2.8)](https://zhangshenxing.github.io/publications/Zhang2025.pdf). For $d=1$ the corresponding $2$ by $2$ matrix has rows $(0,1),(1,1)$, with the same conclusion. The published Burungale–Tian 2-converse (Theorem 1.1) gives $L(E_n,1)\ne0$ in both cases. Tunnell's Theorem 2 with the calibration in the proof of Theorem 3 now gives
$$
 \sqrt n\,L(E_n,1)/\beta=(r_{32}(n)-r_8(n)/2)^2/4 ,
 \qquad r_c(n)=\#\{x^2+2y^2+cz^2=n\}.
$$
The nonzero half-integer difference has absolute value $O_\epsilon(n^{1/2+\epsilon})$: fix each of $O(\sqrt n)$ possible $z$, and use the divisor bound for the norm $x^2+2y^2$ in the Euclidean ring $\mathbf Z[\sqrt{-2}]$ (there are at most $2\tau(m)$ representations for $m>0$). As $d$ is fixed, twice its absolute value is less than $p$ for all sufficiently large $p$. The resulting minus symbol is primitive and fixes $\Phi^-$ on that subray. In particular the actual tame $137$ and ramified $p$ central tests of $F$ are both units in their specified respective periods. Over $\mathbf Q(\sqrt{-137p})$ these are the two factors paired by the trivial base-change character starting from $F\otimes\chi_{-p}$. Twisting this pair by $\chi_{137}$ gives the other pair $F\otimes\chi_{-137p},F$. The full original quadratic coefficient above belongs to the first of these latter factors with its wild labels. Nonvanishing of that coefficient for infinitely many study primes remains open.

Sources: Pollack–Rubin, *The main conjecture for CM elliptic curves at supersingular primes*, Annals of Mathematics 159 (2004), §§3, 7, equation (10), Theorem 7.3 and Lemma 8.3, https://arxiv.org/pdf/math/0509604 ; Tunnell, *Inventiones* 72 (1983), Theorem 2 and the proof of Theorem 3, https://sites.math.rutgers.edu/~zeilberg/EM22/JT1983.pdf ; Burungale–Tian, *A rank zero p-converse to a theorem of Gross–Zagier, Kolyvagin and Rubin*, Annals of Mathematics 203 (2026), Theorem 1.1, https://annals.math.princeton.edu/2026/203-1/p01 . For a recent computational application of the first-layer formula to a different curve and a finite prime range, Chang–Xiao, §3.4, https://arxiv.org/pdf/2611.38422 . The signed interpolation and main conjecture used above are the published Pollack–Rubin statements.
