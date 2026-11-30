# R1082：原E137指定conductor-p² CM伴随在密度一素数上的中心值非零

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

固定的是原残余CM表示所指定的 η_p，不在结论中另择有利角字符。完整短向量/有符号径向和、Brun–Titchmarsh平均及Möbius反演给密度一。只得复中心值非零；该系数域恰一个p素位匹配原E，尚无该位整除阶上界。

Put $I=\mathbf Q(i)$, $\mathcal O=\mathbf Z[i]$, $E:y^2=x^3-137^2x$, and $N=32\cdot137^2$. For an ideal prime to $2\cdot137$, write $(z)$ with its unique primary generator $z\equiv1\bmod(1+i)^3$. The CM Hecke character of $E$ is $\psi((z))=(N_{I/\mathbf Q}z\mid137)\,z$. This is the usual primary-generator character of the conductor-$32$ congruent-number curve, twisted by the quadratic character of $137$. Its conductor is $(1+i)^3(137)$. Indeed all four units are distinguished modulo $(1+i)^3$, while $-1\equiv1\bmod(1+i)^2$; at both factors of $137$ the norm twist restricts to the primitive quadratic residue character. The rational central character of its theta induction is trivial, equivalently $|\cdot|^{-1/2}\psi$ restricts to $\chi_{-4}$ on rational ideles (absolute value here denotes the ideal norm convention). This convention gives $\psi((n))=\chi_{-4}(n)n$ for positive $(n,274)=1$.

For all but $o(X/\log X)$ primes $p\le X$ with $p\equiv3\bmod4$ (and thus for relative density one in the subfamily also split in $\mathbf Q(\sqrt{-7})$), excluding the finitely many bad primes, there exists the following **specified** normalized weight-two newform with trivial nebentypus:
$$
  g_p=\theta(\psi\eta_p),\qquad
  \eta_p=[\,\overline{\psi_p}/\psi_p\bmod p\,],\qquad
  \operatorname{level}(g_p)=Np^2,\qquad L(g_p,1)\ne0.
$$
Here $\psi_p:G_I\longrightarrow\mathcal O_{I,p}^{\times}$ is the avatar with the indicated values on arithmetic Frobenius outside $Np$, the bar acts on the coefficients, and brackets denote Teichmüller lift. Fix conjugate complex and $p$-adic identifications of roots of unity once. The prime $p$ is supersingular for $E$, and $g_p$ gives the residual representation of $E$ at the distinguished place. The family does not assert an algebraic central-value unit at that place.

## The global character and its local signs

Write $m=p+1$. Coefficient conjugation of $\psi_p$ equals field conjugation on its arguments. Thus $\eta_p$ is a globally defined finite anticyclotomic character, trivial on rational ideles (on these the two avatars agree), with values in $\mu_m$. It is unramified outside $2,137,p$. On ideals prime to these primes, its value is the Teichmüller lift of $\bar z/z\bmod p$ for a primary generator. Choosing primary generators in any nonzero residue class modulo $p$, coprime to $137$, proves its image is all of $\mu_m$. The same CRT prescription shows that its restriction to the $p$-adic units factors through $\mathbf F_{p^2}^{\times}$ as $u\mapsto[u/\bar u]$ or its inverse according to the local reciprocity convention. Both descriptions are trivial on $\mathbf F_p^\times$ and send $i$ to $-1$. The conductor exponent there equals one. The finite and infinite parts in this description concern $\eta_p$ itself, whose infinity type is trivial.

For $a\equiv1\bmod4$ modulo $m$, put $g_{p,a}=\theta(\psi\eta_p^a)$. Since $4\mid m$, the order of $\eta_p^a$ is divisible by four, including when $(a,m)>1$. Its local conjugates at $p$ are distinct, giving a regular tame character and depth-zero cuspidal induction on $\mathrm{GL}_2(\mathbf Q_p)$. At each prime above $137$ the original inertia has order two, hence the quotient of the two avatars is unramified. The conductor exponent remains one, and the root-number changes at the two primes are inverse: the unramified factors are conjugate-inverse and the two original conductor exponents and additive characters agree.

At the prime above $2$ write $\psi_p\eta_p=\bar\psi_p\langle\psi_p/\bar\psi_p\rangle$. The principal-unit quotient is unramified there, because all inertia values are in $\mu_4$. On a local Frobenius it is its own inverse, since the prime is fixed by conjugation, the character is anticyclotomic, and conjugation acts trivially on the local unramified quotient. Its values are pro-$p$, so it is trivial. This shows that the local induction for $a=1$ equals the original one after the actual field automorphism interchanging the two inducing characters. For general $a\equiv1\bmod4$, $\eta_2^4=1$ on inertia and also on a uniformizer: $\overline{1+i}=-i(1+i)$ gives $\eta_2(1+i)^2=\eta_2(-i)^{-1}$, and $\eta_2(-i)\in\{1,-1\}$ because it is the ratio of a fourth root of unity and its conjugate. The subscripts here denote local components of $\eta_p$. Thus the induction and entire conductor and root number at $2$ are unchanged for these $a$.

For the local factor at $p$, normalize $\psi$ to have unitary central point $1/2$. Its unramified value on the rational uniformizer $p$ is $\psi((p))/p=-1$; $\eta_p$ on this uniformizer is $1$. For either sign convention on the finite-field character $\nu=\eta_p^a$ the Gauss sum for the trace character on $\mathbf F_{p^2}$ equals $p\nu(i)=-p$. Indeed its inner sum over the nonzero scalars on each projective line is $p-1$ on the unique trace-zero line $\langle i\rangle$ and $-1$ otherwise. The unweighted sum of $\nu$ on the lines vanishes. Tate's conductor-one formula therefore has two factors $-1$, the unramified value and the normalized Gauss sum. The unramified quadratic induction constant for the standard conductor-zero additive character is $1$ (induction of the trivial character has two unramified constituents). Thus the new local sign is $+1$. The infinity type is unchanged. The original sign is $+1$: the level-$32$ curve has positive central integral, from $f_1(z)=\eta(4z)^2\eta(8z)^2$, positive on the imaginary axis. The coprime quadratic twist multiplies this sign by $\chi_{137}(-32)=1$. Consequently all the $g_{p,a}$ under discussion have sign $+1$ and level $Np^2$ by the conductor formula for primitive Hecke theta series. At the distinguished $p$-adic place the characters $\psi_p\eta_p$ and $\bar\psi_p$ reduce to the same character, giving $\bar\rho_{g_p}\simeq E[p]$ after scalar extension.

## The complete first moment

Splitting the weight-two Mellin integral at $1/\sqrt{Np^2}$ and applying Fricke gives the exact absolutely convergent expression
$$
 D_a=L(g_{p,a},1)=2\sum_{(\mathfrak a,274p)=1}
 \frac{\psi(\mathfrak a)}{\mathrm N\mathfrak a}\eta_p(\mathfrak a)^a
 \exp\!\left(-\frac{2\pi\,\mathrm N\mathfrak a}{p\sqrt N}\right).
$$
Each half contributes the displayed sum without the factor two. The sum is over integral ideals, so every primary generator occurs once and rational ideals contribute with unit mass.

The mean over the $m/4$ residues $a\equiv1\bmod4$ retains only ideals with $\eta_p(\mathfrak a)^4=1$, with weight $\eta_p(\mathfrak a)$. Their generators satisfy $\bar z\equiv u z\bmod p$ for some $u\in\mu_4$. For $|z|<p/3$ this congruence is equality, since every nonzero multiple of $p$ in $\mathbf Z[i]$ has modulus at least $p$. Thus the underlying lattice vector lies on an axis or on a diagonal. The diagonal vectors have norm divisible by two. The axis vectors give exactly the ideals $(n)$, $n>0$ odd, $(n,137p)=1$. The omitted Gaussian lattice tail for $|z|\ge p/3$ is $O_N(\exp(-c_Np))$, after decreasing $c_N>0$. On the axis $\eta_p((n))=1$, so the mean tends to
$$
 2(1-\chi_{-4}(137)/137)L(1,\chi_{-4})>0.
$$
Indeed the Gaussian cutoff tends to one on each fixed $n$ and partial summation with bounded character sums controls the tail uniformly; deleting $p\mid n$ changes it by $O(1/p)$. This argument only averages the character values. It does not approximate any Galois conjugate central value by its own diagonal terms.

## Primitive characters without a shifted-prime restriction

For a projective line $t$ of $\mathbf F_p^2$, let $W_t$ be its entire contribution to the previous ideal sum, inclusive of the factor two and without the angular multiplier. The line attached to a primary $z$ is determined by $\bar z/z\bmod p$. Let
$$
 \Lambda_t=\{(x,y)\in\mathbf Z^2:(x,y)\bmod p\in t\},\qquad
 \lambda_t=\min_{0\ne v\in\Lambda_t}|v|.
$$
Uniformly for all $p$ and $t$ under consideration one has the sharper bound
$$
                         |W_t|\ll_N\lambda_t^{-1}+p^{-1/2}.             \tag{1}
$$
To see this, write each ideal prime to $274p$ uniquely as $(n)(v)$, where $n>0$ is the rational content of its Gaussian generator and $(v)$ is generated by a primitive integral lattice vector. Fix the primary representative of $(v)$. For odd $(n,137p)=1$ the primary representative of $(n)$ is $\chi_{-4}(n)n$. Thus the primary representative of $(nv)$ lies on the same line modulo $p$ as $v$, and
$$
       \psi((nv))=\chi_{-4}(n)n\,\psi((v)).
$$
Both effects are essential. With $c=2\pi/\sqrt N$, the radial sum remaining on this direction, apart from $2\psi((v))/|v|^2$, is
$$
             \sum_{(n,137p)=1}\frac{\chi_{-4}(n)}n e^{-cn^2|v|^2/p}.
$$
The character is zero at even $n$. Partial sums after removing the multiples of $137,p$ are bounded by four times a fixed constant, uniformly in $p$: use inclusion-exclusion over the divisors of $137p$ and complete periods of $\chi_{-4}$. Summation by parts therefore bounds the radial sum by $O(e^{-c|v|^2/p})$ with no logarithmic loss.

A shortest lattice vector $v_t$ is primitive in $\mathbf Z^2$, since $\lambda_t\ll\sqrt p<p$ by Minkowski and any common rational divisor then divides out without changing the line. At most one primitive rational direction lies on $\mathbf Qv_t$ and contributes $O(1/\lambda_t)$. Each independent vector $v$ has $|\det(v_t,v)|\ge p$, so $|v|\ge p/\lambda_t$. For $r\ge p/\lambda_t$, the number of lattice points of length at most $r$ is $O(r^2/p)$. Indeed parallel rows along $v_t$ are spaced by $p/\lambda_t$ and points on each row by $\lambda_t$, so the bound follows from $(1+r\lambda_t/p)(1+r/\lambda_t)$ and $\lambda_t\ll\sqrt p$. Partial summation with $e^{-cr^2/p}/r$ bounds the remaining directions by
$$
   O\!\left(\frac1p\int_0^\infty(1+2cr^2/p)e^{-cr^2/p}\,dr\right)
       =O(p^{-1/2}).
$$
Requiring a primary Gaussian generator and removing forbidden primes merely restrict which primitive directions enter this upper bound. This proves (1).

Set $M$ equal to the odd part of $p+1$. On the $m/4$ exponents $a\equiv1\bmod4$ let $A_d$ be the arithmetic mean of $\mathbf 1_{d\mid a}D_a$, with the original denominator $m/4$, for each squarefree $d\mid M$. There is one progression modulo $4d$ satisfying the two congruences. Character orthogonality therefore gives the *exact* formula
$$
                  A_d=\frac1d\sum_{\eta(t)^{4d}=1}\eta(t)^{a_d}W_t,       \tag{2}
$$
where $a_d\equiv0\bmod d$, $a_d\equiv1\bmod4$, and $\eta(t)$ is the Teichmüller line label. There are exactly $4d$ terms. The estimate $\#\{t:\lambda_t\le s\}\ll 1+s^2$ follows by assigning a shortest vector of length $<p$ to its unique line. Ordering the lengths on any $4d$ specified lines then gives $\sum_t\lambda_t^{-1}\ll\sqrt d$ on that subset. By (1) and (2),
$$
                               |A_d|\ll_N d^{-1/2}.                        \tag{3}
$$

Write $A_{\rm ax}(p)$ for the full contribution of the real and imaginary axes in the lattice, with each ideal counted once. It is the axis sum in the preceding section and tends to $2(1-1/137)L(1,\chi_{-4})$. For the four special labels $\mu_4$, the only short vectors are on axes or diagonals. The diagonal primitive direction is removed by the prime $1+i$. Any other vector on those four lines has length bounded below by a constant times $p$ (apply $\bar v-uv$, $u\in\mu_4$). Their total tails are $O_N(e^{-c_Np})$. In particular their contribution to (2) is $A_{\rm ax}(p)/d+O_N(e^{-c_Np}/d)$, including the phases since every axis ideal has $\eta=1$.

On any of the remaining lines of (2), a shortest vector $v$ makes the Gaussian integer $\bar v^{4d}-v^{4d}$ divisible by $p$. It is nonzero, as a root of unity in $\mathbf Q(i)$ belongs to $\mu_4$ and a line of this kind is not one of the four special lines. Thus
$$
                         \lambda_t\ge(p/2)^{1/(4d)}.
$$
When $X<p\le2X$ and $d\le D=(\log X)^{1/3}$, (1) and (2) give
$$
 A_d=\frac{A_{\rm ax}(p)}d+
  O_N\!\left(e^{-c_1(\log X)^{2/3}}+p^{-1/2}\right)                     \tag{4}
$$
for an absolute $c_1>0$. In summing (4) there are at most $D$ small positive integers. No bound for the full divisor function is needed on this small-divisor error.

It remains to control the tail of (3) over the actual primes. With the average on primes in $X<p\le2X$ normalized by the count of primes $3\bmod4$ there, its restriction to $p\equiv3\bmod4$ satisfies
$$
 \mathbb E\sum_{\substack{d\mid M\\D<d\le\sqrt X}}\frac1{\sqrt d}
 \ll \sum_{d>D}\frac1{\sqrt d\,\varphi(d)}
 \ll_\epsilon D^{-1/2+\epsilon}.
$$
Indeed the prime count at residue $-1\bmod d$ is $O(X/(\varphi(d)\log X))$ by Brun--Titchmarsh for $d\le\sqrt X$; the denominator is $\asymp X/\log X$ by Dirichlet's prime number theorem. The last bound follows, for example, from $d/\varphi(d)\ll_\epsilon d^\epsilon$. For $\sqrt X<d\mid M$ the sum is at most $X^{-1/4}\tau(p+1)\ll_\epsilon X^{-1/4+\epsilon}$ for each $p$. Consequently, except for $o(X/\log X)$ primes on the full dyadic interval, the entire large-divisor sum is at most $(\log\log X)^{-2}$, by Markov's inequality. These bounds are unaffected by replacing the list with its squarefree part.

By exact Möbius inversion, the mean supported on the faithful exponents, still normalized by $m/4$, is $\sum_{d\mid M}\mu(d)A_d$. For the nonexceptional primes this is
$$
 A_{\rm ax}(p)\frac{\varphi(M)}M+
 O_N\!\big((\log\log X)^{-2}
       +D e^{-c_1(\log X)^{2/3}}+D X^{-1/2}\big).
$$
Here the same large-divisor bound covers the omitted axis terms with weight $1/d$. Since $\varphi(M)/M\gg1/\log\log(3M)$ by Mertens' bound, this mean is positive for every sufficiently large nonexceptional prime. Only the signed mean and the uniform bound (3) have been used; an individual central-value positivity theorem is unnecessary. Summing dyadic exceptional counts gives $o(X/\log X)$ up to $X$: the quantitative Markov bound tends uniformly to zero on dyadic intervals starting at or above $\sqrt X$, and the remaining initial segment has at most $\sqrt X$ integers. In particular this gives relative density one on any fixed positive-density subset of the inert primes, including those split in $\mathbf Q(\sqrt{-7})$.

For a faithful $b\equiv1\bmod4$, the cyclotomic automorphism $\zeta_m\mapsto\zeta_m^b$ fixes $i$ and sends the normalized Fourier series of $g_{p,1}$ to $g_{p,b}$. Shimura's period theorem for the trivial twist of a weight-two newform gives simultaneous Galois covariance of the critical algebraic values $L(g^\sigma,1)/(2\pi i\,u^+(g^\sigma))$ for a compatible choice of nonzero periods (the reciprocal $2\pi i$ convention merely changes the period notation). Vanishing therefore occurs on the entire orbit or on none of it. In particular the designated $g_{p,1}$ has nonzero central value. No choice of a favorable Teichmüller character survives in this assertion.

## The prime of the coefficient field seen by the original curve

The actual coefficient field is $F=\mathbf Q(\mu_m)^+$. The coefficients are real by conjugating the ideals and lie in that field because $4\mid m$. The exponents $b\equiv1\bmod4$, $(b,m)=1$ represent its distinct automorphisms. If two theta inductions agree, their restrictions to $G_I$ agree up to interchanging the two inducing characters. Comparing infinity types rules out interchange between their indicated $(1,0)$ constituents. Surjectivity of $\eta_p$ then forces equality of the exponents modulo $m$. This proves the field is the full $F$. The rational prime $p$ splits completely there since $p\equiv-1\bmod m$. At the embedding represented by $b$ the residual inertia characters have niveau-two exponents
$$
 \{1+(p-1)b,\ p-(p-1)b\}\pmod{p^2-1}.
$$
Indeed the two original supersingular CM characters have exponents $1,p$, and $\eta_p$ is their specified ratio. Equality with $\{1,p\}$ forces $b=0$ or $1\bmod m$, and only $1$ is faithful. Thus transport of the original residual Selmer representation detects exactly one prime of $F$ above $p$. Galois covariance of the complex nonvanishing does not impose divisibility at the other primes. The analytic estimates above do not bound a norm after varying Shimura periods.

Primary references: Hecke theta induction and its conductor via the primitive-character theta-series theorem, and the usual CM avatar description in K. Ribet, *Galois representations attached to eigenforms with Nebentypus*, [original text](https://people.mpim-bonn.mpg.de/zagier/files-restricted/doi/10.1007/BFb0063941/fulltext.pdf). The local conductor-one calculation is Tate's local functional equation, with its finite Gauss sum computed above. The prime bound in (3)--(4) uses Brun--Titchmarsh in the classical form proved by H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika 20 (1973), 119--134, [Theorem 2](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf). G. Shimura, *The special values of the zeta functions associated with cusp forms*, [DOI](https://doi.org/10.1002/cpa.3160290618).
