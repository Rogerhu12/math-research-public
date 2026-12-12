# Exact-order class numbers on every actual torsion-coordinate field

Let $E/\mathbf Q$ be non-CM, $j(E)=J\in\mathbf Z$, and $p$ a sufficiently large actual nonsplit-normalizer prime. Write $H=h(J)$, $K$ for the imaginary Cartan field and $-D$ for its discriminant. The prime $p$ is inert in $K$. We use the [actual lower bound](R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height.md) $H\gg p$, the [doubled local character](R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md), and for this result the full residual image theorem of Furio–Lombardo, [*Serre's uniformity question and proper subgroups of $C_{ns}^+(p)$*, Theorem 1.5 (2023)](https://arxiv.org/pdf/2305.17780), as in [R1](R1-exact-remaining-image.md). Thus $\operatorname{Gal}(K(E[p])/K)=\mathbf F_{p^2}^\times$ in a Cartan marking. Put
$$
 M=K(x(E[p]\setminus0)),\qquad C=\operatorname{Gal}(M/K)=\mathbf F_{p^2}^\times/\{\pm1\},\qquad N=|C|=(p^2-1)/2.
$$
The kernel on all the $x$-coordinates is exactly $\{\pm1\}$, already by testing the image of one nonzero vector under the Cartan. We retain all $N$ complex places. Let $M_d$ be the degree-$d$ subextension over $K$ for $d\mid N$. Write $h_d,R_d,w_d$ for the class number, regulator and number of roots of unity of $M_d$. In particular $h_1=h_K$. For any positive family $b_d$ set
$$
                       b_d^*=\prod_{e\mid d}b_{d/e}^{\mu(e)} .
$$

**Theorem (proved).** For $d>1$ let $\mathfrak f_d$ be the common conductor over $K$ of the characters of exact order $d$ of $C$, and put $Q_d=D\operatorname N\mathfrak f_d$. All constants below are uniform in $d$ and in the actual point. Then
$$
 (h_d^*)^{1/\varphi(d)}\gg
 \frac{\sqrt{Q_d}}{pH\log^{14}(2Q_d)}\quad(d>2),\qquad
 h_2^*\gg_\epsilon\frac{Q_2^{1/2-\epsilon}}{pH}.                  \tag{1}
$$
All orders $d>1$ have $p\mathcal O_K\mid\mathfrak f_d$, with exactly one possible exception, $d=3$ when the local inertia has index three. In that case the prime above $p$ splits completely in $M_3/K$ and the Euler factor of each cubic character at $p$ is $(1-p^{-2s})^{-1}$. The factor from the part of the conductor away from $p$ is retained in (1).

More precisely, there are explicit subgroups $W_d$ of the units modulo roots of unity and positive integers $i_d=[\mathcal O_{M_d}^\times/\mu(M_d):W_d]$ for which $i_d^*,w_d^*$ are **positive integers** and
$$
 h_d^*=w_d^* i_d^* p^{-\delta_d}
         \prod_{\operatorname{ord}\xi=d}
        \frac{\sqrt{Q_d}\,|L_K(1,\xi)|}{2\pi |\Lambda_\xi|},\qquad
 \delta_d=\mathbf1_{d=p-1}+2\mathbf1_{d=N},\qquad
                   |\Lambda_\xi|\asymp pH .                       \tag{2}
$$
Here the $\Lambda_\xi$ are the actual archimedean Fourier coefficients defined in §3. No hypothesis on the class number of $K$ or on higher Cartan depths enters (1) or (2).

## 1. Conductors and integrality

On inertia at $p$ let $\theta$ be the mod-$p$ Lubin–Tate character of $K_p$, oriented as in the doubled comparison. It has image $\mathbf F_{p^2}^\times$, and the actual Cartan character $a$ satisfies $a^{12}=\theta^{12}$. Its image is tame since the target has order prime to $p$. As tame inertia is procyclic, $a=\theta^k$ there, where
$$
             12(k-1)\equiv0\pmod{p^2-1},\qquad k\equiv1\pmod{p-1}.
$$
The second congruence follows from the determinant. Thus $\gcd(k,p^2-1)$ divides 12 and is prime to $p-1$, so it is 1 or 3. This is both the linear inertia index and the index after quotienting by $\{\pm1\}$, since the inertia subgroup has even order and contains $-1$. In the index-three case $3\mid p+1$. A character of $C$ is unramified at $p$ exactly when its order divides this index. In that case its Frobenius value is one: a lift of rational Frobenius at $p$ lies in the outer coset since $p$ is inert, and its square is scalar. The cubic characters in this case are trivial on scalars since $3\nmid p-1$. This proves the Euler factor assertion. All ramified characters have conductor exponent one at this prime by tameness.

The exact-order characters have a common kernel, hence the same local conductor exponents, including at 2 and 3. At any $\mathfrak q\nmid6p$ the inertia image in $C$ is tame by potential good reduction. If this image has order $e_{\mathfrak q}$, its contribution to $\mathfrak f_d$ is exactly $\mathfrak q$ when $e_{\mathfrak q}\nmid N/d$, and is trivial otherwise. In particular the full order retains every active prime. One can simply leave the conductors at 2 and 3 unchanged in (2).

For $v,w\in E[p]\setminus0$ with $v\ne\pm w$, use $x(v)-x(w)$ on any rational Weierstrass equation. The ratio of any two such differences is a unit in $M$. Away from $p$ this follows by passage to good reduction, since distinct nonzero torsion labels up to sign give distinct integral $x$-coordinates. Changes of Weierstrass equation cancel in the ratio. At $p$ take a local good supersingular model over $K_p(p^{1/12})$ as in the doubled comparison. Inertia over that field contains the twelfth powers of the original inertia image, a subgroup of order at least $(p^2-1)/36>p-1$ for $p>37$. It acts irreducibly on the $p$-torsion. Every nonzero $p$-torsion point is in the formal group and the valuation of its formal parameter $t$ is the same positive number $u$ for all such points. Indeed a strictly higher valuation subgroup would give a nonzero proper invariant subspace. Both $t(v)-t(w)$ and $t(v)+t(w)$ have valuation $u$ by the first terms of formal subtraction and addition, since $v\ne\pm w$. Thus $x(t)=t^{-2}+O(t^{-1})$ makes the valuation of each difference exactly $-2u$. This applies at every place above $p$, including when there are three places in $M$.

For $B_d=\operatorname{Gal}(M/M_d)$ put $C_d=C/B_d$. Let $W_d$ be generated by the norms from $M$ to $M_d$ of all these ratios, taken modulo roots of unity. These groups are stable under Galois and $W_1$ is trivial since $K$ is imaginary quadratic.

## 2. The integral lattice before evaluation

Write $\mathbf Z[C]$ with basis $[v]$ for $v\in\mathbf F_{p^2}^\times$ up to sign. Put $[0]=0$ by convention and let $A$ be the kernel of augmentation. Let $I$ be generated by
$$
          i(v,w)=[v+w]+[v-w]-2[v]-2[w]\quad(v,w\ne0,\ v\ne\pm w).
$$
It is stable under multiplication by $C$. Then $I\cap A$ is generated by all differences of these vectors since each has augmentation $-2$. We claim
$$
 \mathbf Z[C]/I \simeq \mathbf F_2\oplus
                      \operatorname{Sym}^2_{\mathbf F_p}(\mathbf F_{p^2}),
             \qquad [v]\longmapsto(1,v\otimes v).                 \tag{3}
$$

Write $f(v)$ for the class of $[v]$ and $b(v)=f(2v)-4f(v)$. For independent $v,w$, the relations at $(v+w,v-w)$ and $(v,w)$ show $b(v)=-b(w)$. By taking three distinct directions all nonzero vectors have the same defect $b$ with $2b=0$. For $v\ne0$, recurrence at $(kv,v)$ for $2\le k\le p-2$ gives
$$
       f(kv)=k^2 f(v)+(k-1)b,\qquad 1\le k\le p-1.
$$
Substituting $p-1$ and $p-2$ gives $p(p-2)f(v)=p(p-4)f(v)=b$, hence $2pf(v)=0$. The 2-part is generated by the common class $b$. On the $p$-part the parallelogram identity now holds for every pair, so $f$ is quadratic by polarization: $(f(v+w)-f(v-w))/4$ is symmetric and satisfies the midpoint identity in each variable, and vanishes with either variable. This bounds the dimension by three. The displayed map in (3) is onto since pure squares span the symmetric square and the two characteristics are coprime. This proves (3).

Let $A_d'$ denote the augmentation kernel of $\mathbf Z[C_d]$ and $J_d$ the image there of $I\cap A$. Passing to $B_d$-coinvariants gives
$$
            [A_d':J_d]=p^{s_d},\qquad
            s_d=\mathbf1_{p-1\mid d}+2\mathbf1_{d=N}.              \tag{4}
$$
Indeed the image of $I\cap A$ equals the image of $I$ intersected with the augmentation kernel, since passage to a quotient preserves augmentation. The parity condition disappears on that kernel and every class with zero parity in (3) can be represented at augmentation zero by adding elements of $I$. Over $\overline{\mathbf F}_p$ the symmetric square has characters $t^2,t^{p+1},t^{2p}$ of $C$, of orders $N,p-1,N$ respectively. This gives (4).

We record the integral transfer identity for $e\mid d$:
$$
                     J_d^{\operatorname{Gal}(M_d/M_e)}
                             =\operatorname{Tr}_{e,d}J_e.           \tag{5}
$$
Here $\operatorname{Tr}_{e,d}$ is group-ring transfer, replacing each basis element by the sum over its lifts. On augmentation kernels it identifies the entire lower lattice with the upper invariants. It carries $J_e$ into $J_d$ by summing translates of a lift from $I\cap A$. Conversely projection after transfer multiplies by $d/e$, prime to $p$, and $A_e'/J_e$ is a $p$-group. This proves (5).

## 3. The full archimedean calculation

Use the standard fundamental domain parameter $\tau$, put $Y=2\pi\operatorname{Im}\tau$, and let $\ell(z)$ be the logarithm of the absolute value of the Siegel function at the real coordinates of the point $z=a\tau+b$ modulo the lattice. Explicitly, for $0\le a<1$ and $q=e^{2\pi i\tau}$ it is
$$
 -\tfrac12Y B_2(a)+\log|1-q^ae^{2\pi ib}|
 +\sum_{j\ge1}\log|(1-q^{j+a}e^{2\pi ib})(1-q^{j-a}e^{-2\pi ib})| .
$$
It is even, periodic, has a logarithmic singularity at zero and constant Laplacian elsewhere. The index shift and $B_2(a+1)-B_2(a)=2a$ give the continuation across $a=0$. By the divisor of $x(v)-x(w)$, subtraction leaves a harmonic function of $v$ on the compact torus in
$$
       \log|x(v)-x(w)|=c_E+\ell(v+w)+\ell(v-w)-2\ell(v)-2\ell(w).
$$
Letting $v\to0$ gives independence of the constant from $w$.

At the archimedean embedding used for this formula, write points of the Cartan marking as $(x\tau+y)/p$. Then $x=\operatorname{Tr}_{\mathbf F_{p^2}/\mathbf F_p}(cv)$ for some $c\ne0$, since the change of marking is linear. For every nontrivial character $\xi$ of $C$, also viewed as an even character of $\mathbf F_{p^2}^\times$, define
$$
               \Lambda_\xi=\sum_{v\in\mathbf F_{p^2}^\times}\xi(v)\ell(v).
$$
The use of both signs matches the weight two of a complex place in the regulator. Since $Y=H+O(e^{-H})\gg p$, summing all non-Bernoulli logarithms in absolute value costs
$$
    \ll p\sum_{k\ge1}-\log(1-e^{-kY/p})+
              \sum_{1\le y<p}|\log|1-\zeta_p^y||\ll p .
$$
Put $G_c(\xi)=\sum_{v\ne0}\xi(v)\zeta_p^{\operatorname{Tr}(cv)}$, of absolute value $p$, and let $\chi=\xi|_{\mathbf F_p^\times}$. The Fourier series of $B_2$ is absolutely convergent and gives
$$
 \Lambda_\xi=-\frac{Y}{2\pi^2}G_c(\xi)
          \sum_{k\ge1,\ p\nmid k}\frac{\bar\chi(k)}{k^2}+O(p).    \tag{6}
$$
Multiples of $p$ in the Fourier series vanish because $\xi\ne1$, and positive and negative modes agree by evenness. For trivial $\chi$ the series is $\zeta(2)(1-p^{-2})$, in particular for the anticyclotomic cubic in the index-three branch. In every case its absolute value lies between $\zeta(4)/\zeta(2)$ and $\zeta(2)$. Thus **all** of the nontrivial Fourier coefficients have size $\asymp pH$ simultaneously. The missing archimedean factor $(1-p^{-2})$ for trivial scalar restriction is distinct from the Hecke Euler factor at the prime above $p$ in §1.

The regulator uses one representative per complex place, here embeddings fixing $K$. On $\mathbf Z[C_d]$ consider the real linear map
$$
                    [v]\longmapsto
              \left(2\sum_{t\in B_d}\ell(btv)\right)_{b\in C_d}.
$$
The logarithms of $W_d$ are precisely its image on $J_d$, by the difference formula. It preserves the real augmentation hyperplane, and there has absolute determinant $\prod_{\xi\ne1,\ \operatorname{ord}\xi\mid d}|\Lambda_\xi|$, since it carries a character vector to the inverse character vector times the corresponding Fourier coefficient. In particular it is injective there. The integral augmentation lattice has determinant one on deleting one coordinate, so (4) gives
$$
                   i_d R_d=p^{s_d}
                 \prod_{\xi\ne1,\ \operatorname{ord}\xi\mid d}|\Lambda_\xi|.       \tag{7}
$$
These maps take transfer to repetition of the logarithmic coordinates at the higher level. By injectivity on the augmentation hyperplane and (5),
$$
                         W_d^{\operatorname{Gal}(M_d/M_e)}=W_e
                      \qquad(e\mid d) .                             \tag{8}
$$

## 4. Exact-order indices

Let $T_d=(\mathcal O_{M_d}^\times/\mu(M_d))/W_d$. By (8), extension induces injections $T_e\hookrightarrow T_d$ for $e\mid d$. If $\ell\nmid d/e$, the image on $\ell$-primary groups is exactly the invariants: the norm descends by transitivity of the norms defining $W_d$, and extension after norm is multiplication by $d/e$ on invariants.

Fix $\ell$ and let $b$ be the prime-to-$\ell$ part of $d$. Project $T_d[\ell^\infty]$ onto the exact-order-$b$ part for the subgroup of order $b$, using the product over the primes $q\mid b$ of one minus the averaging idempotent for the subgroup of order $q$. These commuting idempotents over $\mathbf Z_\ell$ show that the length of this part is
$$
                      \sum_{e\mid b}\mu(e)v_\ell(i_{d/e}).
$$
For $\ell\nmid d$ this is $v_\ell(i_d^*)$. For $\ell\mid d$ subtract the same length for $T_{d/\ell}$, with the same prime-to-$\ell$ group by restriction. The equivariant injection makes the difference nonnegative. Thus $i_d^*$ is an integer. Likewise $w_d^*$ is a positive integer, since the groups of roots of unity themselves have exactly the requisite invariants under every subgroup.

Dividing the analytic class number formula for $M_d$ by that for $K$ gives
$$
 \frac{h_d R_d}{w_d}\frac{w_1}{h_K}
   =\prod_{\xi\ne1,\ \operatorname{ord}\xi\mid d}
        \frac{\sqrt{D\operatorname N\mathfrak f_\xi}}{2\pi}\,|L_K(1,\xi)|.
$$
Indeed $M_d$ has $d$ complex places and the conductor-discriminant formula gives $|\operatorname{disc}(M_d)|=D^d\prod_{\xi\ne1}\operatorname N\mathfrak f_\xi$ for the characters of $C_d$. Substitute (7) and take Möbius products. The exponent $s_d$ in (4) transforms to $\delta_d$ and the factor from $K$ disappears for $d>1$. This proves (2).

## 5. Bounds at one

Here is an elementary estimate for a nonreal finite-order ray class character $\xi$ of the imaginary quadratic field $K$, of conductor $\mathfrak f$. Put $Q=D\operatorname N\mathfrak f$ and $l=\log(2Q)$. We claim
$$
                           |L_K(1,\xi)|\gg l^{-14}.                 \tag{9}
$$
For $\xi^2$ we omit Euler factors at all primes dividing $\mathfrak f$ throughout this estimate.

For either $\eta=\xi$ or $\xi^2$ on ideals prime to $\mathfrak f$, the sum over integral ideals of norm at most $X$ satisfies
$$
          \sum_{\operatorname N\mathfrak b\le X}\eta(\mathfrak b)
             \ll h_K\left(\operatorname N\mathfrak f+
                                    \sqrt{X\operatorname N\mathfrak f}\right).
$$
Extend by zero on the other ideals. For each ordinary class choose an integral ideal $\mathfrak a$ in its inverse class prime to $\mathfrak f$ and write $\mathfrak b=(z)\mathfrak a^{-1}$ with $0\ne z\in\mathfrak a$, $|z|\le\sqrt{X\operatorname N\mathfrak a}$, counting up to the $w_1$ units. The weight is $\eta(\mathfrak a)^{-1}$ times a character of the residue of $z\bmod\mathfrak f$, extended by zero. In each of the $\operatorname N\mathfrak f$ residue classes of $\mathfrak a/\mathfrak a\mathfrak f$ the disk count differs from the same area term by $O(1+\sqrt{X/\operatorname N\mathfrak f})$. Indeed the shortest vector of $\mathfrak a\mathfrak f$ has length at least $\sqrt{\operatorname N\mathfrak a\operatorname N\mathfrak f}$. The planar disk estimate follows by slicing along such a shortest vector, with line spacing at least $\sqrt3/2$ times its length. Counting on each line costs $O(1)$ and replacing the sum of chord lengths by the integral divided by line spacing costs at most the total variation of the chord-length function. The common area term per residue is independent of $\mathfrak a$. It cancels by the finite residue character or, when that character is trivial, by the nontrivial ordinary class character. Omitting zero costs only $O(1)$ per class.

Using $h_K\ll\sqrt D\log(2D)$ and cutting at $Q^4$, partial summation now gives
$$
        |L_K(\sigma,\xi^2)|\ll l^2,\qquad
        |L_K'(\sigma,\xi)|\ll l^3\qquad(1\le\sigma\le2).
$$
For the finite sums use the divisor function as an upper bound on the number of ideals of norm $n$. Also $\zeta_K(1+u)\ll l/u$ for $0<u\le1$, by the quadratic Dirichlet factor and periodicity. Applying $3+4\cos t+\cos(2t)\ge0$ to Euler products yields
$$
       1\le\zeta_K(1+u)^3 |L_K(1+u,\xi)|^4 |L_K(1+u,\xi^2)|.
$$
Thus $|L_K(1+u,\xi)|\gg u^{3/4}l^{-5/4}$. Taking $u=c l^{-17}$ with a sufficiently small positive absolute $c$ makes the derivative error $O(c l^{-14})$ smaller than half this lower bound. This proves (9), also for a cubic character invariant under inversion up to conjugation by $\operatorname{Gal}(K/\mathbf Q)$, as it is nonreal as a character over $K$.

For $d=2$ the unique quadratic character is the Legendre symbol of the determinant, since that determinant is the norm on the full Cartan. Its Hecke $L$-function is the product of the Dirichlet factors for $(\cdot/p)$ and $(\cdot/p)\epsilon_K$, by base change to $K$. Both are nontrivial quadratic characters and the product of their conductors is $Dp^2$. C. L. Siegel's lower bound (*Über die Classenzahl quadratischer Zahlkörper*, 1935) gives $\gg_\epsilon (Dp^2)^{-\epsilon}$. Finally $p^{\delta_d/\varphi(d)}$ is bounded uniformly since $\delta_d$ can be positive only at $d=p-1,N$. This proves (1).

## 6. What the discriminant and the base class number imply

For $h_K>1$ the same [enhanced product](R2119-many-trace-planes-and-the-class-number-divisor-in-the-whole-enhanced-product.md) and [prime-supply theorem](R2119-two-largest-prime-factors-of-the-actual-discriminant-and-the-quarter-power-bound.md) as for the odd angular regulators give $D\ge p^{16/3-o(1)}$, since integrality permits the modulus $p^2$. If $H\le p^{2+o(1)}$, as holds for varying $K$ at $p\equiv1\bmod3$ or $p\equiv1\bmod8$ by [R2069](R2069-determinant-cubic-and-quartic-units-near-quadratic-integral-height-and-depth-exclusions.md), then uniformly
$$
 (h_d^*)^{1/\varphi(d)}\ \ge \begin{cases}
  p^{2/3-o(1)} & d>1\text{ ramified at }p,\\
  p^{-1/3-o(1)} & d=3\text{ unramified at }p .
 \end{cases}
$$
Here $Q^{1/2}/\log^{14}(2Q)$ is increasing for all sufficiently large $Q$, so larger conductors never spoil the bounds. The possible exceptional order costs just two characters. Consequently
$$
                  h(M)/h_K\ \ge\ p^{(2/3-o(1))N}.
$$
The same exponent per nontrivial character applies on any unbounded-degree sequence of intermediate fields. For bounded degrees use the individual products (1), keeping the cubic exception.

There is also a comparison valid for arbitrarily large discriminant. Write $\Delta=|\operatorname{disc} M|$ and $Q=Q_N$. Then
$$
 \log\frac{h(M)}{h_K}=
 \frac12\log\frac{\Delta}{D}
 +O\left(N\big(\log(2pH)+\log\log(3Q)\big)+\log Q\right).           \tag{10}
$$
Indeed $Q_d\le Q$ by passage to a quotient. The lower bound in (10) follows by multiplying (1) for $d\mid N$, $d>1$, using for example $\epsilon=1/4$ at the one quadratic character. The conductor-discriminant formula gives $\Delta/D=\prod_{d\mid N,d>1}Q_d^{\varphi(d)}$. For the reverse bound Minkowski gives a representative of norm at most $2^N\sqrt\Delta$ in every ideal class of $M$. Bounding the count of such ideals by $X^{1+1/\log X}\zeta(1+1/\log X)^{2N}$, $X=2^N\sqrt\Delta$, and using $\log\Delta\le N\log Q$, proves the upper estimate even with $h_K\ge1$.

At every finite place entering the conductor of the faithful character, at least half the characters of $C$ have that same local exponent: these include all characters nontrivial on the last nontrivial image of the local unit filtration. Thus $\log\Delta\ge (N/2)\log Q$. In particular if $\log(2pH)=o(\log Q)$ then $h(M)=\Delta^{1/2+o(1)}$.

The factor $h_K^{-1}$ in (10) cancels the base field contribution to the discriminant on the lower-bound side as well. A larger $D$ alone does not give a contradiction by this comparison. The rank and the integral index calculation also show why extra multiplicative dependencies among these difference ratios do not follow from large $D$. After quotienting by the indicated integral relations, the logarithm map is invertible in every nontrivial angular direction. A smaller upper bound for a class-number factor, or another input controlling the primitive indices, would be needed for an absolute exclusion.

The fixed-power saving in [the improved discriminant comparison](R2119-a-fixed-power-below-three-eighths-for-every-actual-enhanced-product.md) sharpens the last power estimates as in [the odd regulator calculation](R2119-all-odd-angular-regulators-and-their-exact-order-class-number-factors.md). If $P\ll D^{3/8-c}$, choose a fixed $0<\delta<1/(3/8-c)-8/3$. Then $P\ge p^2$ implies $D\gg p^{2/(3/8-c)}$. In the range $h_K>1$, $H\le p^{2+o(1)}$ one obtains $p^{2/3+\delta}$ per character at each ramified order and $p^{-1/3+\delta}$ at the possible unramified order three, on taking the arbitrarily small loss in (1) sufficiently small. In particular
$$
                  h(M)/h_K\ge p^{(2/3+\delta/2)N}
$$
for all sufficiently large $p$ in such a sequence.
