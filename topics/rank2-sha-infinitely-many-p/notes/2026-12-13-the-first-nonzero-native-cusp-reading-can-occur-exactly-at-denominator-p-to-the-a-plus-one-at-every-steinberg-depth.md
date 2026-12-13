# The first nonzero native cusp reading can occur exactly at denominator $p^{a+1}$ at every Steinberg depth

Let $E:y^2=x^3+225$, $N=\operatorname{cond}(E)$, and $p$ be any sufficiently large split ordinary prime. For every $a\ge2$ one can choose a positive-density family of the actual positive double Steinberg lifts $g$ of exact depth $a,a$ and minimum central valuation $2a+\ell\Sha(E/\mathbf Q)[p^a]$ with
$$
\begin{split}
 \Phi_g^+(\{x/d,\infty\})&\equiv0\bmod p^a
                    &&(1\le d<p^{a+1},\ x\in\mathbf Z),\\
 \Phi_g^+(\{x/p^{a+1},\infty\})&\in\mathbf Z_p^\times
                    &&\text{for some }x\in(\mathbf Z/p^{a+1})^\times .
\end{split}                                                             \tag{1}
$$
Here $\Phi_g^+$ is the primitive, native, integral plus-period functional on the classical level of $g$. Thus the least reduced cusp denominator with value nonzero modulo $p^a$ and the least with unit value coincide. At the first denominator one can equivalently use a closed plus cycle $\{0,x/p^{a+1}\}+\{0,-x/p^{a+1}\}$. The assertion is uniform in the depth, with a lower bound on $p$ depending only on $E$. It gives no size bound on the level of $g$.

Write $s=U_r(g)$, the inert Steinberg sign. For a branch with $s=-1$ present at the same places the corresponding statement holds for $\Phi_g^-$ and the closed minus cycle. We prove the analytic and residual assertions for both parities simultaneously; the cited minimum-attainment theorem supplies the positive branch.

## One physical unit at conductor $p^2$ in each parity

For each parity $\epsilon$ use one fixed rational old modular period and write $A(t)=\Phi_E^\epsilon(\{t,\infty\})$. Then $A(-t)=\epsilon A(t)$ and $A(t+1)=A(t)$. A fixed multiple of $A(x/d)$ is integral and $|A(x/d)|\ll_E1+\log d$. Indeed fixed-level Manin symbols have a finite table of rational period values, and a continued-fraction decomposition of a reduced path to $\infty$ has $O(1+\log d)$ such edges. These fixed rational periods are $p$-primitive at all sufficiently large $p$.

For every sufficiently large $p$ and each $\epsilon$, some primitive Dirichlet character $\chi\bmod c$, $c=p^2$, of parity $\epsilon$ has $L(E,\chi,1)\ne0$. We give a short first-moment proof that allows its Teichmüller character to vary. Let $a_m$ be the weight-two Fourier coefficients and take $Y=c^{3/2}$, $Y'=Nc^2/Y$. The split Mellin integral of the weight-two twist gives the two sums with weights $e^{-2\pi m/Y}$ and $e^{-2\pi m/Y'}$, coefficients $a_m\chi(m)/m$, $a_m\bar\chi(m)/m$, the second multiplied by the root number. For primitive characters and $(c,N)=1$ this root number is a fixed sign times $\chi(N)\tau(\chi)^2/c$ up to the fixed parity sign. This is the ordinary twisted functional equation. [Fearnley, Kisilevsky and Kuwata, J. Lond. Math. Soc. 86 (2012), §2](https://doi.org/10.1112/jlms/jds018).

Average over all primitive characters of this parity. By orthogonality the main sum gives $e^{-2\pi/Y}$ from $m=1$. Its other terms are supported on $m\equiv\pm1\bmod c$ with bounded weights and $m\equiv\pm1\bmod p$ with weights $O(1/p)$, by subtracting the characters induced from $p$. Using $|a_m|\le d(m)\sqrt m$, their total is $O_{E,\eta}(Y^{1/2+\eta}/c)$ for every fixed $\eta>0$. For example the noninitial terms in either progression modulo $d$ are bounded by $\sum_{k\ge1}(kd)^{-1/2+\eta}e^{-k d/O(Y)}\ll_\eta Y^{1/2+\eta}/d$.

In the dual sum the Gauss sum at modulus $p^2$ vanishes on every imprimitive character. Extending the average to all characters of the given parity and expanding the two Gauss sums gives a bounded linear combination of $c^{-1}S(1,\pm mN^{-1};c)$ for $p\nmid m$, with zero contribution when $p\mid m$. Here $S(1,b;c)=\sum_{x\bmod c}^* e^{2\pi i(x+b/x)/c}$. For a unit $b$, write $x=u+pv$. The sum over $v\bmod p$ vanishes unless $u^2\equiv b\bmod p$ and has absolute value at most $p$ at each of at most two such $u$. Thus the average root-number factor is $O(c^{-1/2})$. The whole dual sum is $O_{E,\eta}(c^{-1/2}(Y')^{1/2+\eta})$. The average therefore tends to $1$ for both parities, proving the claim.

Let $Q$ be a generator modulo $p^2$ and $R\equiv-1+pd\bmod p^2$, $p\nmid d$. Every primitive $\chi$ of parity $\epsilon$ has $\chi(Q)\ne1$ and $\chi(R)/\epsilon$ a nontrivial $p$th root. The normalized modular-symbol Fourier sum of $A(x/p^2)$ at the nonvanishing $\chi$ is nonzero by the Gauss-sum formula. Consequently the rational table
$$
 A(x/p^2)-A(Qx/p^2)-\epsilon A(Rx/p^2)+\epsilon A(QRx/p^2)            \tag{2}
$$
has a nonzero entry. Its absolute value after clearing the fixed denominator is $O_E(\log p)<p$. Thus (2) has a **unit** entry. No bound on the absolute values of individual varying canonical periods of the newforms is used.

## Carrying the unit to every depth

Let $G_n=(\mathbf Z/p^n)^\times$ and $\Theta_n=\sum_{x\in G_n}A(x/p^n)[x]$. Let $\alpha$ be the ordinary unit root of $E$ at $p$. With $\operatorname{Ver}$ the additive transfer that sums all lifts of a group element, the elements
$$
              \alpha^{-n}\big(\Theta_n-\alpha^{-1}\operatorname{Ver}\Theta_{n-1}\big)
                                                                         \tag{3}
$$
are compatible for $n\ge2$ (compatibility from level $n+1$ to $n$). Indeed summation over the $p$ lifts of a unit and the weight-two $T_p$ formula give $\operatorname{pr}\Theta_{n+1}=a_p\Theta_n-\operatorname{Ver}\Theta_{n-1}$ for $n\ge2$, and $\alpha+p/\alpha=a_p$. The compatible tail supplies a bounded measure on $\mathbf Z_p^\times$. The element $[-1]$ acts on the tables by $\epsilon$.

At level $a+1$ suppose $Q$ is a generator modulo $p^2$ and $v_p(R+1)=a$. Multiplication by $1-\epsilon[R]^{-1}$ kills $\operatorname{Ver}\Theta_a$ exactly, since $R=-1\bmod p^a$. Thus the double-difference table obtained from $\Theta_{a+1}$ has the same residual nonzero status as the table obtained from (3). Multiplying a group-algebra table by an inverse group element effects the argument shifts used in (2).

In each Teichmüller component $\omega^i$ of the specified parity, reduce the measure modulo $p$ and write it as a series in $T=[1+p]-1$. At level $a+1$ the wild component is $\mathbf F_p[T]/T^{p^a}$. The order of $1-[Q]^{-1}$ is $e_i=\mathbf1_{i=0}$ because $Q$ generates both the tame quotient and the first wild quotient. For $1-\epsilon[R]^{-1}$ the order is exactly $p^{a-1}$ because $-R$ lies in $1+p^a\mathbf Z_p$ with nonzero leading digit. The first-layer unit (2) now proves that for some component $i$ of this parity the reduction of (3) has finite order $\lambda_i$ with
$$
                           \lambda_i+e_i+1<p.                           \tag{4}
$$
This same component works for all $a$: $\lambda_i+e_i+p^{a-1}<p^a$. Hence the full double-difference table has a unit entry at every $p^{a+1}$. This proves a statement for some tame component separately in each parity. Formula (4) does not single out the trivial tame component.

## Selecting the actual auxiliary level

Let $B=p^{a+1}-1$, and let $D$ be the prime-to-$p$ part of $\operatorname{lcm}(1,\ldots,B)$. Require
$$
             r\equiv-1\bmod D,\qquad p^a\Vert r+1,\qquad
             q\text{ a generator modulo }p^2 .                         \tag{5}
$$
These conditions are compatible with the actual [fixed-inert-prime density theorem](2026-12-13-a-fixed-inert-prime-and-the-relative-density-of-minimal-rank-zero-central-values-in-the-entire-split-raising-progression.md). To choose $r$, complex conjugation realizes inversion on $\mathbf Q(\mu_D)$ and is in the inert component over $K$. Inertia at the two primes over $p$ acts independently on the two CM Cartan coordinates and fixes $\mu_D$, by ordinary good reduction. One can therefore change the determinant at level $p^{a+1}$ as required in (5), while retaining the residual conjugation class. The two marked Kummer rows remain free over this abelian-over-$K$ base by the scalar argument in the [joint study-prime theorem](2026-12-13-many-study-primes-share-one-double-steinberg-level-with-a-product-density-and-one-integral-winding-quotient.md), giving a positive-density set of eligible $r$. Fix any one. On the split component choose one division eigenvalue $1+p^a u$ with $p\nmid u$. The other eigenvalue is free, so the determinant $q$ may generate $(\mathbf Z/p^2)^\times$. The comparison set with this extra determinant condition has positive density. Conditional on every one of its division fibers the successful minimum-attaining $q$ still have the lower relative density $(1-1/p)^2(1-2/p)(1-2/(p-1))$. Finitely many primes dividing the fixed marking for this choice can be discarded.

Every $1\le d\le B$ divides $p^aD$. Thus $rt\equiv-t\bmod\mathbf Z$ for every cusp coordinate $t=x/d$. In the [native all-path congruence](2026-12-13-all-native-cusp-paths-on-a-strong-steinberg-lift-satisfy-one-integral-old-symbol-formula.md) the factor $1-s\tau_r$ kills the old sign-$\epsilon$ table at all such $t$ as soon as $s=\epsilon$, even if $d$ is not a study-prime power. At $p^{a+1}$ its other factor is $1-\tau_q$, and the preceding measure argument gives a unit on some genuine path. The sign-symmetrized closed cycle has the same unit property, since $p$ is odd, $\gcd(p,M)=1$, and the $t=0$ contribution vanishes modulo $p^a$. This proves (1).

For several study primes at the same auxiliary level one may simultaneously impose the primitive-determinant condition on every $q\bmod p^2$ and invert all prime-to-study denominators through $\min_p p^{a_p+1}-1$ at $r$. All pure $p$-power tables still have the respective sharp transition at their own $p^{a_p+1}$ and all smaller ordinary denominators through that common cutoff vanish at every marked prime. The product bound in the joint theorem holds on the refined comparison set. This construction concerns availability of unit path readings. It does not bound the extra central winding index contributed by the original usual primary group.