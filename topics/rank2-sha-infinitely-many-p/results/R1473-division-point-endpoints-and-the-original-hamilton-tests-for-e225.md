# R1473 — E225除点端点与原Hamilton对数的实际Frobenius支撑

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-division-point-endpoints-for-the-hamilton-logarithms-of-the-curve-with-coefficient-225.md)。以下保留全部证明正文。

# Division-point endpoints for the Hamilton logarithms of the curve with coefficient 225

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and fix a prime $q>5$ inert in $K$ and a depth $h\ge1$. For every index prime to $30$ use the marked Hamilton function
$$
 F_N(U)=\prod_{\beta=x+b y\in\mathcal P_N}
 \left(\frac{xU-2\bar y}{yU+\bar x}\right)^{W(\beta)},\qquad
 F_N(\infty)=V_N,\quad \bar F_N=F_N^{-1}.
$$
The bar acts on coefficients. The finite weight $W$ is the same integral imaginary coefficient of the old toric vector of $E_{300}$, with the two primitive factors $E,E_{400}$. An endpoint made out of actual division points of $E$ gives a sequence $Y_N\in K^\times$ with $\bar Y_N=Y_N^{-1}$. For every good prime outside a finite set depending on $q,h$ the only permitted prime divisors of any $Y_N$ are
$$
      r\ \text{split in }K,\qquad  q^{2h}\mid\#E(\mathbf F_r).       \tag{1}
$$
At all remaining sufficiently large primes the single rational dilogarithm constructed below retains the two original logarithm tests. In particular the split-prime set in (1) involves the actual CM character of $E$. The construction also describes the ordinary Weil reciprocity pairing of a marked shell with those division points.

## An explicit separating coordinate on the elliptic curve

Put $m=q^h$ and $\mathcal T=E[m]\setminus E[m/q]$, the points of exact order $m$. Its size is $d=q^{2h}-q^{2h-2}$. Choose a nonzero rational integer $a$ such that the $x(T)+a y(T)$ for all nonzero $T\in E[m]$ are pairwise distinct. Two distinct points either have different $y$ and exclude at most one $a$, or have equal $y$ and unequal $x$ and exclude none. Clear the denominators of all these finitely many algebraic numbers by a positive integer $B$. Take a positive integer $C$ large enough that in every complex embedding the numbers
$$
              \tau_T=C+B(x(T)+a y(T))
$$
have absolute value greater than $2$. Thus they are algebraic integers, no product of any two of them equals $-2$, and the complete endpoint set is stable under the absolute Galois group of $\mathbf Q$. The polynomial $\Delta(U)=\prod_{T\in\mathcal T}(U-\tau_T)$ is integral and separable. Its splitting field is the full division field $\mathbf Q(E[m])$: fixing all the roots is equivalent to fixing all marked points. Over $K$, the $m$-torsion is free of rank one over $\mathcal O_K/m$. This ring is local with uniformizer $q$, so every point in $\mathcal T$ is a generator of that module.

For every inert $q>5$ there is no $q$-torsion over $K$: at either place of $K$ over $7$, good reduction injects the prime-to-$7$ torsion into $E(\mathbf F_7)$, of order $12$ (here $225\equiv1\bmod7$). For sufficiently large $q$, CM inertia at $q$ also contains an element nontrivial on $E[q]$ acting by a scalar in $(\mathcal O_K/q)^\times$. Such a scalar fixes no primitive point. Thus no $\tau_T$ lies in $K$, and it never equals a zero or pole of any of the $F_N$, whose divisors have $K$-rational support. Equivalently it is enough here that $E(K)$ have no point of order $q$, excluding the finite torsion of this fixed number field. Separation of the coordinates then proves the assertion. Define
$$
                 Y_N=\prod_{T\in\mathcal T}F_N(\tau_T).
$$
This equals a quotient of two polynomial resultants with $\Delta$, with the same normalization of $F_N$ at the numerator and denominator. Automorphisms fixing $K$ permute the factors. Conjugating all coefficients sends each factor to $F_N(\bar\tau_T)^{-1}$, so $\bar Y_N=Y_N^{-1}$. In particular $|Y_N|=1$ at the complex place. Individual endpoint values need not have this absolute value.

For good $r\nmid q$ outside the discriminant of $\Delta$, Frobenius permutes its roots exactly as it permutes the corresponding $m$-torsion. If $r$ splits in $K$, choose one prime $\mathfrak r\mid r$ and set $\pi=\varphi_E(\mathfrak r)$ with arithmetic Frobenius convention. It acts on $E[m]$ by the scalar $\pi$. Therefore
$$
 \begin{split}
 \Delta\text{ has a root modulo }r
 &\ \Longleftrightarrow\ \pi\equiv1\bmod q^h\mathcal O_K\\
 &\ \Longleftrightarrow\ E[q^h]\subset E(\mathbf F_r)
 \ \Longleftrightarrow\ q^{2h}\mid\#E(\mathbf F_r).                 \tag{2}
 \end{split}
$$
Here $\#E(\mathbf F_r)=(1-\pi)(1-\bar\pi)$ and the inert valuation gives $v_q(\#E)=2v_q(1-\pi)$. The conjugate choice of $\mathfrak r$ yields the same condition. It is also equivalent to complete splitting in the Galois field $K(E[m])$. At an inert rational prime of $K$ this last splitting is impossible regardless of any linear factor of $\Delta$.

## All inert residue degrees and the split cap calculation

At a nonsplit prime of $K$, the element $Y_N$ has valuation zero by its norm-one identity. To recover the signed logarithm when $p^{2j}\parallel N$ for a good inert $p$, one needs unit denominators *before* taking this product. Exclude $p$ over the discriminant of $\Delta$, its nonzero constant term, and the prime divisors of the nonzero rational integer
$$
                  \prod_{T,U\in\mathcal T}(\tau_T\tau_U+2).
$$
Every $x,y$ in a primitive norm-$N$ quaternion is a $p$-unit when $p\mid N$ is inert. The sole forbidden residue is $-\bar x/y\in\mathbf F_{p^2}$, of norm $-2$, since $x\bar x+2y\bar y\equiv0\bmod p$. If $\tau_T$ reduced to this residue, its $p$th power would be the reduction of $\tau_U$ at the same place for some $U$ by Galois stability. Their product would be $-2$, which the excluded integer prevents. This argument makes no restriction on the residue degrees in the division field. The determinant formula
$$
 \frac{\beta\tau_T}{\beta\infty}
   =1-\frac{N}{xy(\tau_T+\bar x/y)}
$$
now gives $Y_N\equiv V_N^{\,d}\pmod{p^{2j}}$. Consequently for $N=p^{2j}M$, $(p,M)=1$, the original normalization gives
$$
       2\sqrt{-3}\log_p Y_N\equiv-24d\,(-p)^j c(M) A_p
                                                   \pmod{p^{2j}},     \tag{3}
$$
where $c(M)$ is the cyclic Hecke multiplier. A factor of $d$ is the number of marked primitive torsion points, including all their Galois orbits. [Original signed congruence](../notes/2026-12-08-global-norm-one-products-for-every-depth-of-the-principal-hamilton-derivative.md)

At a split $p$ outside (1) and the finite exceptions, (2) shows that *every* endpoint has residue outside $\mathbf F_p$ at a chosen place. A primitive matrix with $p$-depth $j$ and nonaxial initial direction has its bottom row primitive. Its denominator at every endpoint is a unit. Its image modulo $p^j$ is the same unit slope $t_v$ as the image line of its lattice. Along the axes the valuation of each row evaluated at an endpoint equals its minimum coefficient valuation. For a primitive matrix these count successive shadows directed toward $0,\infty$. At each depth the sum of weights in either such cap is zero, by the recurrence for adjacency and its parent, since all axial vertex weights and the root weight vanish. This holds for both complex-conjugate old vectors and for $W$. At $p\nmid N$ both row minima are zero. Hence $Y_N$ is a unit at every split $p$ outside (1) and the exceptions, for all $N$.

Write $S_j=\log_p Y_{p^j M}$, and $C_j$ for the contribution from unit-direction vertices, keeping all $d$ marked arguments. If $\epsilon$ is the old toric phase of the chosen prime element above $p$, put $s_p=\epsilon+\epsilon^{-1}$. Prepending the two axial prime elements to the previous shell, with the backwards caps removed, gives
$$
 S_j-s_p S_{j-1}+S_{j-2}=C_j-C_{j-2}\qquad(j\ge3).
$$
The factor added to the projective argument of each generator is a constant of the prime element. Its logarithm times the total weight of the permitted cap complement vanishes. This accounts for the nontrivial phase without a choice of common old ray. In the unit direction every endpoint contributes the residue slope modulo $p^j$ already identified. For a unit-root stabilization $\alpha$ of the original $E_{300}$ packet, write $\beta_p=p/\alpha$. The $p$ child slopes of each unit parent have logarithm sum $p\log t_{\rm parent}\bmod p^j$. The original measure then gives
$$
 C_j-\beta_p C_{j-1}\equiv24d\,c(M)\alpha^j J_w\pmod{p^j},
 \qquad j\ge2,\qquad C_1\in p\mathcal O.                            \tag{4}
$$
All logarithms here are taken after removing the residue roots of unity in the unramified splitting field. Formulas (3) and (4) are the two native moments, with the slopes and finite measures of [the second endpoint calculation](../notes/2026-12-09-the-ordinary-hamilton-logarithm-from-a-second-endpoint-and-a-rational-frobenius-test-at-both-reduction-types.md).

For completeness choose an integral primitive element of the *Galois* extension $K(E[m])/\mathbf Q$ and let $P$ be its monic minimal polynomial. Outside its discriminant and the finite ramification set, $P$ has a linear factor exactly at completely splitting primes, as the action on the conjugates is regular. Accordingly $P(n)$ is a $p$-unit for every integer $n$ at every remaining $p$ outside (1), including inert primes where $\Delta$ happens to have a linear factor. This use of $P$ is distinct from the use of $\Delta$ for the actual projective endpoints. Apply the commuting split factors $1-s_r E_r^{-1}+E_r^{-2}$ for $r^2\mid n$ to $Y_n$, multiplicatively, to obtain $\widehat Y_n$. With $e_n=\prod_{r\mid n}(r^2-1)$ over distinct primes and $O_-(n)$ the full odd-exponent inert part, set
$$
 u_n=\frac{\operatorname{rad}(n)^4 O_-(n)^2
 (2-\widehat Y_n^{\,e_n}-\widehat Y_n^{-e_n})}{P(n)^8},\qquad
 D(X)=\sum_{n\ge1}\frac{X^n}{n^2}\sum_{s\mid n}u_s .
$$
Use $u_n=0$ for $(n,30)>1$. These are rational coefficients because of the complete Galois markings. At the real place the trace term is between zero and four. For every sufficiently large $p$ outside (1), the difference $D(X)-p^{-2}D(X^p)$ is integral over $\mathbf Z_p$ exactly when the corresponding original moment (3) or (4) vanishes. Indeed at $p^j s$ with $(s,p)=1$, the numerator of its coefficient for $j>0$ is $\sum_{k\mid s}u_{p^j k}$. When the moment vanishes, (3) gives the depth $j$ on an even inert index, the mask supplies an odd index, and (4) gives depth $j-2$ on the split logarithmic difference. The exponent kills the constant roots of unity and $2-B-B^{-1}=-(B-1)^2/B$ doubles the logarithmic valuation. The radical supplies four further powers. Conversely the pure coefficients give $v_p(u_{p^j})\ge2j$. On the even inert tower (3) detects $A_p$ in the limit. On the split tower the difference of two consecutive stabilized logarithms of $\widehat Y$ tends after scaling to $24d(1-\alpha^{-2})J_w$, by subtracting (4) also at $j-2$. The factor is nonzero. The [ordinary comparison](../notes/2026-12-09-the-ordinary-hamilton-logarithm-and-the-usual-primary-group-of-the-curve-with-coefficient-225.md) and its signed inert counterpart identify the native nonintegrality criterion with a sufficient condition for finiteness of the usual primary group.

## The pairing of the pulled-back divisor

The coordinate used on $E$ is the rational function $\tau=C+B(x+a y)$, with pole divisor $3[O]$. Write $\operatorname{div}(F_N)=\sum_z n_z[z]$ on $\mathbf P^1_K$. All these marked points are finite, have sum of coefficients zero, and are $K$-rational. Let $D_z=\operatorname{div}_0(\tau-z)$ on $E$, with multiplicities. It has degree three and is linearly equivalent to $3[O]$. As an equality of divisors,
$$
       \operatorname{div}(F_N\circ\tau)=\sum_z n_z D_z.              \tag{5}
$$
For $T\in E[m]$ take a Miller function $f_{m,T}$ with divisor $m[T]-m[O]$. At disjoint supports, Weil reciprocity on $E$ gives the exact identity
$$
 \prod_z f_{m,T}(D_z)^{n_z}=
          \left(\frac{F_N(\tau(T))}{V_N}\right)^{m}.                 \tag{6}
$$
Scaling $f_{m,T}$ does not change the left side. All marks above have disjoint support in characteristic zero by the choice excluding $E(K)[q]$. At a good completely splitting $r$ where a fiber meets $T$ after reduction, local parameters give the leading-coefficient version of (6) with the tame signs. The signs from the Miller orders are $m$th powers since $m$ is odd. Equivalently the reduced Tate pairing with the complete divisor (5) is trivial, as its class in $\operatorname{Pic}^0(E)$ is zero.

At an auxiliary $r$ satisfying (1), the nontrivial horizontal Weil value used on this curve is instead the pairing of $[(\varphi_E(\mathfrak r)-1)/m]\widetilde P$ with $[(\varphi_E(\mathfrak r)-1)/m]\widetilde Q$ for the independent $P=(-6,3)$ and $Q=(6,21)$. Its use in the split-prime symbol follows from the two genuine Kummer classes and Robert reciprocity. Formula (6) identifies the result of applying ordinary Weil reciprocity to the Hamilton pullback exactly. It supplies neither that two-point value nor the scalar multiplying it in the physical split-prime symbol. The role of (2) is to select the correct Frobenius support for that comparison. [Horizontal Weil pairing and the physical symbol, equations (1)–(4)](../notes/2026-12-08-the-horizontal-weil-pairing-of-the-two-rational-points-and-the-order-of-the-actual-split-prime-symbol.md)
