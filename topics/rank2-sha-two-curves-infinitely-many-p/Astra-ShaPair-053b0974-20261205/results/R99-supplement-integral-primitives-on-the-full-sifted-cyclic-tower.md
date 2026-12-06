# An integral primitive on the full cyclic group at every sifted level

Write $O=\mathbf Z[i]$. Use the actual complete R99 row $W_J(c)$ at a good split prime $q=\pi\bar\pi$, with $U_J=(\mathbf Z/q^J)^\times$, $n_J=|U_J|$, and write the group-ring vector as $W_J=\sum_{c\in U_J}W_J(c)[c]$. Its coefficients belong to the fixed R99 Gaussian alphabet of house at most $B$. All pushforwards below **sum** coefficients. Write $I_G=\ker(O[G]\to O)$. Suppose a finite set $S$ contains the old exceptions and all split study primes at which at least one of the two original usual primary groups is finite. The R99 whole-odd supplement, using Fuchs et al., supplies $\gg_S X/(\log X)^{3/2}$ primes $q\le X$ outside $S$ with $q-1=d_0M,\ d_0=8$ or $16$, $M$ odd squarefree, all its prime factors split and outside $S$. Enlarge $S$ to include $3,73,137$ and use that supplement's congruences $q\equiv-1$ at its odd primes. On this same family, for every $J\ge1$,
$$
                  64 W_J\in I_{U_J}^4.                                  \tag{1}
$$

Indeed R99 (9)–(10) give zero augmentation at every level and
$\operatorname{pr}_{J+1,J}W_{J+1}=tW_J-\epsilon\operatorname{Inf}_{J-1,J}W_{J-1}$, $t=\bar\pi+\epsilon\pi,\ W_0=0$. Inflation repeats each coefficient on its fibre. Consequently
$$
 \operatorname{pr}_{J,1}W_J=A_{J-1}W_1,\qquad
 A_0=1,\quad A_1=t,\quad A_s=t A_{s-1}-q\epsilon A_{s-2}\quad(s\ge2).
$$
For a rational prime $\ell\mid n_J$, work over $O\otimes\mathbf Z_\ell$ and average on the unique prime-to-$\ell$ subgroup of $U_J$. The complementary summand has identity $1-e\in I$. The $e$-summand identifies via ordinary pushforward with the group ring of the $\ell$-Sylow quotient, taking $I^4$ to its fourth augmentation power. At $\ell=q$ this gives precisely the *unstabilized* tame-summed $w_J$ of the R99 bilateral primitive supplement; its $I^4$ theorem applies since both original groups at $q$ are infinite. For $J=1$ this component is zero by augmentation. For any $\ell\mid M$ the quotient is $C_\ell$, and its vector is $A_{J-1}\operatorname{pr}_{U_1,C_\ell}W_1$. The whole-odd first-level supplement already puts the latter pushforward in $I^4$, without any requirement that $A_{J-1}$ be a unit. At primes not dividing $n_J$, augmentation zero alone gives the result.

For any order $n$ cyclic group with generator $1+T$, its relation $T B_n(T)=0$, $B_n=((1+T)^n-1)/T$, gives
$$
 \left(12-6(n-1)T+(n^2-1)T^2\right)B_n(T)\equiv12n\pmod{T^3}.
$$
Multiply by $T$ to obtain $12nI\subset I^4$ over $O$. Since $v_2(12n_J)\le6$, $64W_J$ belongs to $I^4$ at 2 as well. Membership in this finitely generated integral lattice is detected at all rational primes, proving (1).

Choose any compatible full generator $s_J$ and compatible exponents $b_{i,J}\in(\mathbf Z/n_J)^\times$, $1\le i\le3$. Write $\delta_{i,J}=[s_J^{b_{i,J}}]-1$. There is a unique augmentation-zero $Q_{J,h}\in\mathbf Q(i)[U_J]$ for $1\le h\le3$ satisfying
$$
           \delta_{1,J}\cdots\delta_{h,J}Q_{J,h}=W_J,\qquad
           64Q_{J,h}\in O[U_J].                                        \tag{2}
$$
To check integral inverses, multiplication by $\delta=[s_J]-1$ takes $I$ injectively onto $I^2$; its kernel on the full group ring is the norm line, which meets augmentation zero trivially in characteristic zero. In particular $\delta^3:I\to I^4$ is an isomorphism onto that integral image. For $b$ a positive unit representative, $U_b=\sum_{u=0}^{b-1}[s_J]^u$ preserves $I$ with determinant $\prod_{1\le k<n_J}(\zeta_{n_J}^{bk}-1)/(\zeta_{n_J}^k-1)=1$ on this lattice. Changing $b$ by $n_J$ adds a multiple of the norm, which acts by zero on $I$. Thus replacing each $\delta$ by $\delta_{i,J}$ leaves the indicated integral images unchanged. With $Q_{0,h}=0$ the same tree identity holds:
$$
 \operatorname{pr}_{J+1,J}Q_{J+1,h}
      =tQ_{J,h}-\epsilon\operatorname{Inf}_{J-1,J}Q_{J-1,h}.
$$
It follows by applying the difference operators and then using uniqueness on the augmentation-zero summand. The operators are uncentered; no division by 2 in the exponent group has been used.

There is an absolute constant $C$ such that for each $q$ one triple can be chosen, once over its whole tower, with
$$
 \max_c |Q_{J,h}(c)|
 \ \le\ C B \sqrt{n_J}\,(\log(2n_J))^h J(\log(J+2))^2
 \qquad (J\ge1,\ 1\le h\le3).                                          \tag{3}
$$
Take the exponents independently Haar on the inverse limit of $(\mathbf Z/n_J)^\times$, whose finite-level maps are surjective. At a frequency of order $L>1$, a random generator induces a uniform unit exponent modulo $L$. Since $|1-e^{2\pi i a/L}|\ge4\min(a,L-a)/L$,
$$
 {\bf E}|1-e^{2\pi i b/L}|^{-1}
 \ \ll\ \frac L{\varphi(L)}\sum_{\substack{a\le L\\(a,L)=1}}\frac1a
 \ \le\ \prod_{\ell\le L}(1-\ell^{-1})^{-1}
 \ \ll\ \log(2L).
$$
The middle bound is the Euler product with the factors $\ell\mid L$ removed; hence the full-generator density loss cancels. For the final bound compare to $\zeta(1+1/\log L)$. The logarithm of the quotient of the two truncated Euler products is at most $2(\log L)^{-1}\sum_{\ell\le L}\log\ell/\ell\le4$, since $\log L!\ge (L/2)\sum_{\ell\le L}\log\ell/\ell$. With Fourier coefficients normalized by $1/n_J$, Parseval and Cauchy–Schwarz give $\sum |\widehat W_J|\le B\sqrt{n_J}$. The zero frequency vanishes; at the others the $h$ inverse factors are independent. Taking expectation of the triangle bound gives (3) without its $J\log^2(J+2)$ factor. Markov's inequality and $\sum_{J\ge1}(J\log^2(J+2))^{-1}<\infty$ give (3) for all three orders and every level with one triple. The choices may depend on $q$.

The zero on a fixed rational slope in R99's periodic-zeros supplement now holds at an actual site of the integral table (2): at any of its return levels the mixed differences of $64Q_{J,3}$ vanish there. The unaveraged full group has retained the site. For example, at any such $q$, fix a positive rational integer $g$ primitive modulo $q^2$, hence at every level. For any fixed $H$ take sites $c=(219/137)g^a,\ 0\le a<H$. They are all units, and their polarizations $D_a=4(137+219g^{2a})$ are prime to $q$: quadratic reciprocity and the prescribed congruences give $({-137\cdot219}/q)=-1$. On every level $J$ divisible by the least common multiple of the exponents of $(O/2D_aO)^\times$, the actual $W_J$ vanishes at every one of these successive sites. For the legitimate choice of *repeated* direction $g$, write $P_{J}(s)=64Q_{J,3}((219/137)g^s)$. Then $\nabla^3P_J(s)=0$ for $0\le s<H$, where $\nabla P(s)=P(s)-P(s-1)$. In particular $P_J$ is given by one Gaussian integer-valued quadratic on the indices $-3,\ldots,H-1$. The bound (3) is for its independently selected triple. Even for the repeated direction, the complete quadratic windows by themselves impose no uniform bound on the quadratic's coefficients. All applications of (1) above assumed the cofinite infinitude hypothesis; none proves a failure of this hypothesis.

**A dimension bound for a fixed rational rotation.** Fix one sufficiently large good split $q$ on this family, and a nontorsion rational $q$-adic unit $\gamma\in\mathbf Q^\times\setminus\{\pm1\}$. The following argument works also for a nontorsion Gaussian $\gamma$ at a specified split embedding where it is a unit. Put $a=v_q(\log\langle\gamma\rangle/\log(1+q))$. For all sufficiently large $J$, the span of the full translates $[\gamma]^k W_J$ in $\overline{\mathbf Q}[U_J]$, $k\ge0$, has dimension at least
$$
                         \varphi(q^{J-1-a}).                              \tag{4}
$$
The same holds for any primitive in (2). Indeed the actual principal product $P(T)=M_{137}((1+T)^{-1}-1)M_{219}(T)$ is a nonzero bounded power series. For each factor nonzeroness already follows from its specialization at weight $q-1$: the complete original $P_{d,q-1}$ is nonzero by the R49 all-index theorem, and the unit restriction multiplies the full moment by the R87 annular Euler factor of complex absolute difference from 1 equal to $q^{-1/2}$; the change of branch by inversion preserves nonzeroness. The bounded power series has nonzero values at all primitive characters of sufficiently large conductor by Weierstrass preparation. Lift every such primitive character of order $q^{J-1}$ from the wild quotient to $U_J$. In R99 (1) the inflated parent term is killed by this character, so its Fourier component in the *full* $W_J$ is nonzero. Dividing by the nonzero difference eigenvalues in (2) preserves these components. As the primitive characters vary, their values on $\gamma$ exhaust the primitive $q^{J-1-a}$-th roots of unity. Distinct eigenvalues contribute independent components to the cyclic span by Vandermonde. This proves (4) even at one fixed $q$. In particular any fixed linear representation realizing all iterates of this rotation on the full vectors, with a linear evaluation to each level, must have unbounded dimension. For a full generator the same lower bound is seen by the scalar sequence obtained by reading every successive translate at one site, as all eigenvalues on the cyclic group are then distinct. The exact quadratic windows concern specified sites on selected levels.
