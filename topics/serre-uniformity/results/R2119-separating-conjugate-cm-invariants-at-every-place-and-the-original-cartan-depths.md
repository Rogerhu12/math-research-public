# Separating two conjugate CM invariants at each prime and the product of the original same-field Cartan depths

**Status and scope.** Proven for products of the actual nonsplit-normalizer depths of one non-CM rational elliptic curve with a common quadratic quotient field. Session Astra-serre-272e3495-20261206, 2026-12-08 UTC. Source 348eb44a543c711b45257f23faa169ecb7c1c097 was read in full by root and independently reviewed by global and kummer; the local rigidity and complex separation are checked against their primary sources. Effective estimates keep the class number explicit; the final uniform use of Siegel is stated with an ineffective constant.

Let $E/\mathbf Q$ be non-CM and let $J=j(E)=a/b$ be in lowest terms, $b>0$, $H=\log\max(|a|,b)$. For an imaginary quadratic field $k$ let $D=-d$ be its fundamental discriminant and $s=h(k)$. Let $n>1$ be a product of powers $p^{h_p}$ of distinct $p>37$ such that the actual action on $E[p^{h_p}]$ is contained in a nonsplit Cartan normalizer with quadratic quotient field $k$ at every factor. Let $j_1,\dots,j_s$ be the distinct singular moduli for the maximal order of $k$. Define
$$
 F=\prod_{i=1}^s(a-bj_i)\in\mathbf Z\setminus\{0\},\qquad
 t=\omega(|F|),\qquad
 U=\prod_{p\mid n}\gcd(12,p+1),\quad B=\prod_{p\mid n}(1+1/p).
$$
The bounds below strengthen the varying-discriminant bound in the companion [The Hilbert class polynomial of the original Cartan field and all same-field depths](R2119-the-hilbert-class-polynomial-of-the-original-cartan-field-and-all-same-field-depths.md), whose complete reviewed source is 368f267b549aab22573fd2fc4b4a99a9a551608f (abbreviated HCF). We use its equal-twelfth-power comparison over the Hilbert class field and its directional determinant for this same $E$. Set
$$
 V=\sqrt d\log^2(2d),\qquad A_0=1+\log(2d)+V/s .
$$
There is an effective absolute constant in
$$
              n\ll (A_0+\log(2n))\big((1+t)UB\big)^2.                 \tag{1}
$$
Consequently, for each $\epsilon>0$, effectively,
$$
          n\ll_\epsilon (1+\sqrt d/h(k))\,d^\epsilon(1+t)^{2+\epsilon}.
                                                                         \tag{2}
$$
For a single $n=p^h$ there is the effective bound
$$
               p^h\ll (1+t)^2\big(A_0+\log(2+t)\big).                 \tag{3}
$$
With an ineffective constant uniform in all fields one has
$$
                    n\ll_\epsilon d^\epsilon(1+t)^{2+\epsilon}.         \tag{4}
$$
In particular **for each fixed $M>0$**, on the original range $d\le n^M$ one has $n\ll_{M,\epsilon}(1+t)^{2+\epsilon}$, including integral $J$ and arbitrary denominator. Thus an unbounded sequence of such depths with bounded $t$ must have $\log d/\log n\to\infty$. Formula (1) has no class-number ineffectivity. The factors of $F$ and their multiplicities can vary throughout. The direction uses only $t$ finite places at the last step.

## 1. A finite-place separation estimate for the maximal order

We prove with an effective absolute constant, at every rational prime $q$, for every embedding into $\overline{\mathbf Q}_q$ and every $i\ne h$,
$$
              v_q(j_i-j_h)\log q\ll\log(2d),\qquad v_q(q)=1.           \tag{5}
$$
This is an individual bound even at $2,3$ and primes ramified in $k$. Its proof does not estimate the discriminant of the whole class polynomial.

Let $A_i,A_h$ denote the corresponding geometric CM curves, with an embedding of $\mathcal O_k$ of the same complex type on each. There exists an isogeny $\phi:A_i\to A_h$ of degree $m\ll d$, prime to this particular $q$. To see the degree and the coprimality together, write the complex curves as $\mathbf C/I_i,\mathbf C/I_h$. Each integral ideal $\mathfrak m$ in class $[I_i I_h^{-1}]$ gives the quotient by the subgroup $\mathfrak m^{-1}I_i/I_i$, with degree $\mathrm N\mathfrak m$ and target isomorphic to $A_h$. To find such an ideal, choose an ideal $I$ in the inverse class with the associated reduced primitive form $[A,C_1,C_2]$. Its values on a $\mathbf Z$-basis of $I$ are $\mathrm N(x)/\mathrm N(I)$; the integral ideal $(x)I^{-1}$ has that norm and the desired class. The three primitive vectors $(1,0),(0,1),(1,1)$ yield $A,C_2,A+C_1+C_2$. At least one is prime to $q$, by primitivity. Reducedness gives $|C_1|\le A\le\sqrt{d/3}$ and $C_2=(d+C_1^2)/(4A)\ll d$, so the size bound holds. This ideal construction works independently at each $q$. By algebraicity of isogenies of elliptic curves with algebraic invariant, we can transport the construction to the chosen place, and enlarge the local number field to define all the maps and attain good reduction. The isogeny and the endomorphisms extend to the good elliptic schemes by the Néron property.

For $m_0=v_q(j_i-j_h)>0$ there is an **origin-preserving** isomorphism $\iota:A_h\to A_i$ of their good models over a truncated valuation ring of normalized thickness $u\ge m_0/3-Cv_q(6)$ whenever this lower bound is positive. Here thickness for $\mathcal O/\pi^k$ is $k/e$, $e=v_\pi(q)$. For clarity, scale one good integral long model by a unit to make its discriminant one. Its invariants have cube $j_i$ and square $j_i-1728$. Select roots of $j_h$ and $j_h-1728$ of degrees three and two closest to those invariants. Factoring the differences of the powers shows the resulting invariant differences have normalized valuations at least $m_0/3$ and $m_0/2$. Keep $a_1,a_2,a_3$, hence $b_2$, of the first model. Compute $b_4=(b_2^2-c_4)/24$, $b_6=(-b_2^3+36b_2 b_4-c_6)/216$, $a_4=(b_4-a_1a_3)/2$, $a_6=(b_6-a_3^2)/4$. The coefficient differences have valuation at least $m_0/3-Cv_q(6)$. The equation with the new invariants has discriminant one and is good as soon as the indicated precision is positive. Both models are models of the prescribed geometric curves after finite extension, and coincide as pointed Weierstrass equations at the asserted thickness. One may take $u$ to be the minimum actual coefficient precision. When $\iota$ is not needed because the lower bound is nonpositive, $m_0\log q=O(1)$ directly.

On the truncated first elliptic scheme take $F_0=\iota\phi$ (an endomorphism over the entire Artin base) and take the endomorphism given by a generator $\beta$ of $\mathcal O_k$ of norm at most $d+1$, for example $\sqrt D/2$ or $(1+\sqrt D)/2$ as dictated by the parity of $D$. Use the additive difference of compositions
$$
                    C=F_0\circ\beta-\beta\circ F_0 .
$$
Its differential at zero vanishes over the Artin ring, since the two differentials act on a free rank-one Lie algebra. Its reduction $C_0$ is nonzero. Otherwise the reduction of $F_0$ is in the centralizer of the specialized $\beta$. The embedding of $\mathcal O_k$ remains faithful after reduction, for example by comparison of all prime-to-$q$ Tate modules. In the ordinary quadratic endomorphism algebra the centralizer of $k$ is $k$ itself, and in the supersingular quaternion algebra a quadratic field is its own centralizer. Endomorphisms are integral, so maximality gives $F_{0,\mathrm{red}}=\alpha_{\mathrm{red}}$ for an actual $\alpha\in\mathcal O_k$. Its degree is $m$ by specialization, hence $\mathrm N\alpha=m$. Since $\iota_{\mathrm{red}}$ is an isomorphism we obtain the same kernel for the reductions of $\alpha$ and $\phi$. On $A_i[m]$ reduction is an equivalence for geometric points, including their subgroup laws, as $q\nmid m$. The two characteristic-zero kernels are equal, so their quotients $A_i$ and $A_h$ are geometrically isomorphic. This contradicts $j_i\ne j_h$.

On the geometric special fibre $\sqrt{\deg}$ is a norm on the real span of elliptic endomorphisms, by positivity of the degree quadratic form. It follows that
$$
       1\le m_C=\deg C_0
           \le\big(\sqrt{\deg(F_{0,\mathrm{red}}\beta)}
                    +\sqrt{\deg(\beta F_{0,\mathrm{red}})}\big)^2
           =4m\,\mathrm N(\beta)\ll d^2 .
$$
The homomorphism $C$ is finite locally free of that same degree over the truncated ring. Indeed it is proper with finite fibres, hence finite; its fibre is flat, so apply the fibrewise flatness criterion to the two smooth elliptic schemes. Rigidity also says that a homomorphism reducing to zero over this local Artin base is zero. These two precise assertions are in [B. Conrad, *Isogenies and level structures*, Proposition 1.1, pp. 1–2](https://virtualmath1.stanford.edu/~conrad/248BPage/handouts/level.pdf). If $t_C$ is the integral elliptic trace of $C_0$, the endomorphism $C^2-[t_C]C+[m_C]$ vanishes on the special fibre and hence on the full base by that rigidity. Thus $([t_C]-C)\circ C=[m_C]$ on the truncation; the first factor is also the dual isogeny. Differentiating and using $dC=0$ shows that the rational integer $m_C$ vanishes in the truncated base, hence $u\le v_q(m_C)$. It follows that $m_0\log q\le3\log m_C+O(v_q(6)\log q)\ll\log(2d)$. All inequalities are invariant under local field extension. This proves (5). The same centralizer argument shows that a positive contact of two distinct roots cannot occur at an ordinary prime, whenever a positive thickness giving an isomorphism is available; only (5) is used below.

## 2. The complex estimates in a relative coordinate

Put $X(z)=\max(1,|z|)$. At a fixed fundamental discriminant one has, for $i\ne h$, with effective absolute $c,C>0$,
$$
          |j_i-j_h|\ \ge\ c d^{-C}\max(X(j_i),X(j_h)).                \tag{6}
$$
Here are the details at the cusp, where the factor on the right can be exponential in $\sqrt d$. Represent the classes by reduced periods $\tau_i=(-B_i+\sqrt D)/(2A_i)$; different representatives have different modular classes. On any fixed compact part of the fundamental domain the moduli are bounded. The absolute separation theorem, [Y. Bilu, B. Faye and H. Zhu, *Separating singular moduli and the primitive element problem*, Theorem 1.1](https://arxiv.org/pdf/1903.07126#page=2), gives $|j_i-j_h|\ge800 d^{-4}$ there. At height exceeding a sufficiently large absolute $Y_0$, put $Q_i=\exp(2\pi i\tau_i)$. The derivative of $g(Q)=j(Q)-Q^{-1}$ is bounded on a fixed closed disk about zero; choosing $Y_0$ large gives
$$
        |j_i-j_h|\ge\tfrac12\,|Q_i-Q_h|/(|Q_i Q_h|),\qquad
                         X(j_i)\asymp |Q_i|^{-1}
$$
whenever both heights exceed $Y_0$. If $A_i\ne A_h$ their imaginary parts differ by at least $\sqrt d/(2A_i A_h)\gg d^{-1/2}$, as $A_i,A_h\le\sqrt{d/3}$. The quotient of the smaller modulus of the $Q$'s by the larger is then at most $\exp(-c d^{-1/2})$. If $A_i=A_h$ their real parts differ modulo one by at least $1/(2A_i)\gg d^{-1/2}$, since period translation would give the identical class. The circular distance of their phases satisfies the same lower bound. These estimates give $|Q_i-Q_h|/\max(|Q_i|,|Q_h|)\gg d^{-1/2}$. If just one height exceeds $Y_0$, take a fixed larger $Y_1$ so that any height $>Y_1$ has $|j|$ more than twice the maximum for height $\le Y_0$. This gives (6) directly in that case; all leftover pairs are in a single fixed compact part. This proves (6) including the boundary periods.

For a real rational $J$ choose a root $j_i$ nearest in ordinary complex distance. For every $h\ne i$, if $|J-j_h|\ge X(J)/4$ its factor in $\prod |J-j_h|/X(J)$ already has a constant lower bound. Otherwise $X(j_h)\gg X(J)$ (also when $|J|\le1$), and $2|J-j_h|\ge|j_i-j_h|$. By (6),
$$
             \sum_{h\ne i}\log^- (|J-j_h|/X(J))\ll s\log(2d).         \tag{7}
$$
Only a lower bound on the product is used. We do not replace the positive heights of all large conjugates by $\log d$.

We detail the nearest-root analytic disk used to estimate its possible loss. For nonspecial $\tau_i$ let $X_i=X(j_i)$. On a compact region with its fixed enlargement, $j,j',j''$ are bounded. The identity
$$
 |j'(\tau_i)|=2\pi|j_i|^{2/3}|j_i-1728|^{1/2}
                            |\Delta_{\rm mod}(\tau_i)|^{1/6}
$$
and the preceding absolute separation theorem applied to the distinct moduli $0,1728$ (with discriminants $-3,-4$) give $|j'(\tau_i)|\gg d^{-C}X_i$ there. The modular discriminant is bounded away from zero on that compact set. In the cusp at height $>Y_0$, differentiating the convergent expansion gives $|j'(\tau_i)|\gg X_i$ and $\sup_{|\tau-\tau_i|\le1/20}|j''(\tau)|\ll X_i$. Increasing the absolute constants on the intervening compact part, both cases yield
$$
       |j'(\tau_i)|\ge c d^{-C}X_i,\qquad
             \sup_{|\tau-\tau_i|\le1/20}|j''(\tau)|\le C'X_i .
$$
Choose a radius $R=c' d^{-C'}<1/20$ sufficiently small. The linear Taylor term dominates the remainder by a factor two throughout that disk. If $|J-j_i|<|j'(\tau_i)|R/4$, Rouché gives a lift $\tau$ with $|\tau-\tau_i|\le2|J-j_i|/|j'(\tau_i)|$. Then $X(J)\asymp X_i$ (shrink the radius once absolutely if needed) and
$$
      \log^-(|J-j_i|/X(J))\le \log(R/|\tau-\tau_i|)+O(\log(2d)).
                                                                         \tag{8}
$$
If the closeness inequality fails, the left side is $O(\log(2d))$: if positive and the quotient is below $1/4$ then $X(J)\asymp X_i$, so use the lower bound for the threshold. At the elliptic points $D=-3,-4$ there are fixed disks and the coefficient of $\log(R/|\tau-\tau_i|)$ is at most three. No complex Gaussian estimate differentiates in this base disk.

## 3. Global degree and the size of the product of true depths

We identify precisely the inputs retained from HCF. Over the Hilbert class field $L=k(j_1)$ of absolute degree $2s$, the Cartan character from the original $E[p^{h_p}]$ and the $\mathcal O_k$-linear character from $A=A_1$ have identical twelfth powers in a suitable orientation at each $p$ (HCF §1, using the full-depth principal-ideal formula). Their discrepancy is a norm-one twelfth root. Each torsion identification $E[n]\longrightarrow A[n]$ therefore has $G_L$-orbit size at most $nBU$. The normalized degree of the source determinant per rank on $E\times A$ is $-\tfrac12(h_F(E)+h_F(A))+\tfrac12\log(l/(2\pi))$. At jet order $i$ its target grades carry only $i\,h_F(A)$, since the jets are taken in the second factor. Its local cost at a match to thickness $u'$ is at least $clu'$ per rank if $l\ge8j$, for jets of order $0$ through $j-1$ and degree $l$ in each of the curves. The analogous extra complex cost per rank is $cl\log(R/|\tau-\tau_i|)$. These are the finite Smith and analytic determinant estimates established for the actual two elliptic curves in HCF §§2,4 and its referenced directional proofs. A Galois orbit chosen over a given place of $L$ obtains total normalized weight at least $1/(2s)$. Distinct rational primes can use different orbits. We apply the resulting individual estimates only at the $t$ actual finite primes dividing $F$.

The average of the reference heights matters. Reduced forms give at most $\tau(A_i)$ possibilities with a prescribed leading coefficient, since the corresponding integral ideals have that norm. From the fundamental domain expansion and $\sum_{a\le x}\tau(a)/a\ll\log^2(2x)$ one obtains, as in HCF §4,
$$
       \sum_{i=1}^s\log(2+|j_i|)\ll V,\qquad
       h(j_1)=s^{-1}\sum_i\log X(j_i)\ll V/s .
$$
The equality uses the integrality of each conjugate. By the stable Faltings-height upper comparison $h_F^+(A)\ll1+h(j_1)$, this gives $h_F^+(A)\ll A_0$. The maximum of the individual $|j_i|$ has not been used to estimate the common Hodge degree. At each embedding the Gaussian upper row estimates in HCF §4 are $O(\log(2+H)+(j+1)(\log(2l)+\log(2d)))$; this accounts for every embedding and remains valid on the disk of (8). In the varying first complex torus no derivative in $\tau$ is used; the orders in $j$ are tangent derivatives in the fixed second elliptic fibre. Thus shrinking $R$ costs the additive error already displayed in (8).

Set $S_0=A_0+\log(2n)$ and select
$$
  j=\big\lfloor\min(n^2/4096,(1+H)/S_0)\big\rfloor,\quad
  T_0=\min(n,\sqrt{(1+H)/S_0}),\quad l=2\lfloor n\sqrt j/8\rfloor .
$$
One has $n\ll1+H$ by R1838 for the original periods with compositum degree two, absolutely and effectively. If $n$ is bounded or $1+H\ll S_0$, this already implies (1). Otherwise take both thresholds sufficiently large that $j$ exceeds the fixed injectivity threshold. Then $l\asymp nT_0$, $l\ge8j$, and the injectivity requirement $j(n^2-l)>3l^2+\sqrt2nl+l$ follows exactly as in HCF §2. The preceding degree and analytic upper bounds show that every graph has normalized budget $O(1+H)$, with an absolute effective constant. In particular $j h_F^+(A)\ll1+H$, as is $j(\log(2l)+\log(2d))$.

At a rational prime $q\mid F$ one has $q\nmid b$. At a chosen place above $q$, select a closest root $j_i$ in the valuation metric. Every other root contributes to $v_q(F)\log q$ at most $O(\log(2d))$ by (5) and the ultrametric inequality. Move the chosen root to $j_1$ by Galois, transporting the place. At that one place use HCF §4 (11), including its finite-flat correction at primes of the level, and the orbit estimate above. This gives
$$
 v_q(F)\log q\ll sUB(1+H)/T_0+s\log(2d)
                  +C\mathbf 1_{q\mid6}\log6+6v_q(n)\log q .
$$
The absolute implied constants include $2s$ only in the term explicitly carrying $s$, with $C$ absolute. At infinity use (7), (8), and the complex orbit estimate at the selected embedding. Since $|F|/\max(|a|,b)^s=\prod_h |J-j_h|/X(J)$,
$$
         \log|F|\ge sH-C s UB(1+H)/T_0-C s\log(2d).
$$
It follows by summing over the $t$ primes (an empty sum is allowed) that
$$
     sH\ll (t+1)sUB(1+H)/T_0+(t+1)s\log(2d)+\log(2n).               \tag{9}
$$
If $H\ll(t+1)\log(2d)+\log(2n)$, then $n\ll1+H$ gives (1) at once. Otherwise absorb the last two terms after choosing a sufficiently large absolute constant, obtaining $T_0\ll(1+t)UB$. If its first alternative occurs, $n\ll(1+t)UB$. In the other case $1+H\ll S_0((1+t)UB)^2$ and again $n\ll1+H$. This proves (1).

For every $\delta>0$ one has $UB\ll_\delta n^\delta$ effectively by separating the finitely many primes for which $12(1+1/p)>p^\delta$. Also $\log(2n)\ll_\delta n^\delta$, and $\log^2(2d)\ll_\delta d^\delta$. From (1) one obtains $n^{1-3\delta}\ll_\delta(1+\sqrt d/s)d^\delta(1+t)^2$. On raising to $1/(1-3\delta)$ use $1+\sqrt d/s\le1+\sqrt d$ to absorb the excess exponent into $d^{O(\delta)}$. Select $\delta$ small in terms of $\epsilon$ to prove (2). For a single prime power $UB$ is bounded absolutely. Writing $w=n/(1+t)^2$ in (1) gives $w\ll A_0+\log(2+t)+\log^+w$, proving (3).

Finally the quadratic class-number lower bound of Siegel gives $h(k)\gg_\delta d^{1/2-\delta}$, with an ineffective positive constant. Equivalently one can apply [T. Tatuzawa, *On a theorem of Siegel*, Theorem 1](https://doi.org/10.4099/jjm1924.21.0_163) and the imaginary quadratic class-number formula, which give an effective bound outside at most one discriminant for each fixed $\delta$. Equation (2) then implies (4), choosing the two small exponents in terms of the stated $\epsilon$. In the branch $d\le n^M$, insert that inequality in (4) with a sufficiently small exponent and absorb the power of $n$ into the left side. For $t$ bounded, failure of $\log d/\log n\to\infty$ would give a subsequence in one such fixed branch. The bound on this branch uses the same ineffectivity unless the class-number input is made effective there. None of these results bounds $t$ for every rational $J$.


## Scope of the dependencies and the remaining quantifier

The full-degree period input is [R1838](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md); the underlying directional injectivity, finite corrections and analytic determinant are recorded in HCF and [the original directional jets](R2119-directional-jets-and-many-primes-in-the-original-quadratic-factor.md). For the class-number step, the original [Tatuzawa paper, pp. 163–164](https://www.jstage.jst.go.jp/article/jjm1924/21/0/21_0_163/_pdf/-char/en#page=2), states the class-number formula and the effective lower bound outside at most one discriminant; absorbing that possible discriminant gives the stated ineffective uniform constant. The proofs do not bound the number of prime factors of the actual Hilbert class value for all curves. The absolute original exceptional-prime problem remains open here.
