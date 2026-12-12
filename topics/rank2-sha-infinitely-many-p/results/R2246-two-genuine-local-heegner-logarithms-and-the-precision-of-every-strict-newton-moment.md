# R2246 — Two genuine local Heegner logarithms and the precision of every strict Newton moment

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-two-genuine-local-heegner-logarithms-and-the-precision-of-every-strict-newton-moment.md)。以下保留全部证明正文。

# Two genuine local Heegner logarithms and the precision of every strict Newton moment

Use the fixed $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$, and a sufficiently large split study prime $p$ of the [binary moment theorem](../notes/2026-12-12-arbitrary-simultaneous-quadratic-blocks-and-two-actual-tame-generators-for-the-whole-divisible-group.md). Let $D/F$ be one of its tame fields with $G=C_q^2$, $q=p^B$, let $R=\mathbf Z_p[G]$, and let $P\in E(D)$ be its actual Heegner trace. The two places $v_1,v_2$ of $F$ over $p$ split completely in $D$. Choose embeddings into $\mathbf Q_p$ above both and normalize both local elliptic logarithms by the same basis of $E(\mathbf Q_p)^\wedge_p$. Set
$$
                h_l=\sum_{g\in G}\lambda_l(gP)g^{-1}\quad(l=1,2).
$$
Both augmentations vanish since the complete Heegner trace is torsion. A single principal logarithm ideal on a full field has the automatic Smith entries of the [one-place calculation](../notes/2026-12-12-the-third-smith-exponent-of-one-actual-semilocal-heegner-logarithm-and-the-spectra-of-its-cyclic-projections.md). The two-place ideal can have two independent equations, and its entire integral Smith group has an explicit upper bound under a condition on their actual initial forms. We also give restrictions at every integral group coordinate that remove a forced low-degree part of the one-place test.

## Both places with one loss on positive marks

Let $L=(\mathbf Q_p[G]P)\cap E(D)^\wedge_p$ and let $\Lambda$ be the ordered pair of the semilocal logarithm maps. It is $G$-equivariant, maps $P$ to $(h_1,h_2)$ and is injective on the rational point orbit by the one-place proof. Put
$$
 W=\mathbf Q_p[G](h_1,h_2),\qquad J=W\cap R^2,\qquad C=J/R(h_1,h_2).
$$
There is an exact sequence
$$
             0\longrightarrow L/RP\longrightarrow C
                     \longrightarrow J/\Lambda(L)\longrightarrow0.   \tag{1}
$$
The elementary divisors of $C$ are the nonunit nonzero Smith entries of the column map $R\to R^2$, and equally those of the torsion subgroup of $R/(h_1,h_2)$. The transpose of the coefficient matrix for multiplication by $h_l$ is multiplication by $h_l^*$, with $*$ inversion on $G$. Transposing the column gives the row ideal $(h_1^*,h_2^*)$, and inversion gives the stated ideal.

Suppose $L$ realizes $Y\subset\operatorname{Sel}_{p^b}(E/\mathbf Q)$. Write $m_j$ for the number of elementary divisors of $Y$ of order at least $p^j$. The two localizations come from the same class over $\mathbf Q_p$. Their joint image lies in one diagonal cyclic group. A subgroup $(\mathbf Z/p^j)^{m_j}$ therefore contains $m_j-1$ independent order-$p^j$ elements vanishing at both places if $m_j>0$. For such a strict mark represented by $Q\in L$, all entries of $\Lambda Q$ are in $p^bR^2$. Assignment to $\Lambda Q/p^b+\Lambda L$ injects the strict subgroup into $J/\Lambda L$: two choices of representative differ by $p^bL$ by saturation, and a vanishing image implies $Q\in p^b L$. Cohomological restriction from $F$ to $D$ is injective since $E(D)[p]=0$, and from $\mathbf Q$ to $F$ it is injective on $p$-primary coefficients by transfer. Hence
$$
 \#\{\hbox{Smith exponents of }C\ \ge j\}\ge m_j-1,\qquad
 \ell(C)\ge\ell(L/RP)+\sum_{j=1}^b\max(m_j-1,0).                 \tag{2}
$$
For the positive divisible marks $m_b=2+\delta$, where $\delta$ is the original usual corank. For the [full positive finite group](../notes/2026-12-12-all-positive-finite-marks-in-one-bicyclic-heegner-orbit-by-the-smith-filtration.md), $m_j$ also counts the reduced elementary divisors of order at least $p^j$. Thus at a thickness actually realized, fewer than three Smith exponents of size at least $b$ forces finiteness, since $\delta$ is even. Two unrelated choices of the local period change the two columns by units and preserve the conclusion. We need no choice of Atkin–Lehner normalization.

## An exact two-equation upper bound over the integral group ring

Let $X=\sigma-1,Y=\tau-1$ and take lifts $H_1,H_2\in\mathbf Z_p[[X,Y]]$ of $h_1,h_2$ with constant terms zero. The pair can be replaced by any invertible integral linear combination. Suppose the lowest nonzero homogeneous forms of the reductions have degrees $e,f\ge1$, are relatively prime over $\mathbf F_p$, and $e+f-1\le p-1$. Then
$$
             R/(h_1,h_2)\ \simeq\ \mathbf Z_p\ \oplus\
                        (\mathbf Z/p^B)^{ef-1}
                 \quad\hbox{as a }\mathbf Z_p\hbox{-module}.        \tag{3}
$$
All nonunit nonzero Smith entries of the actual joint map are precisely $p^B$, with multiplicity $ef-1$. A linear and a quadratic initial equation with no common factor give just one such direction. The initial forms in this range can be taken in the finite group coordinates, since changes of lift by either defining group relation vanish modulo $p$ through degrees $q-1$.

Set $A=\mathbf Z_p[[X,Y]]/(H_1,H_2)$ and $\mathfrak m=(X,Y)A$. Over $k=\mathbf F_p$ the two initial forms $U,V$ give the associated graded quotient $k[X,Y]/(U,V)$. A cancellation between the lowest terms of two multiples of $\bar H_1,\bar H_2$ is a multiple of the unique syzygy $(V,-U)$ on the relatively prime forms. Subtracting the actual syzygy raises the degree. Induction to any fixed degree proves the equality of initial ideals. The Hilbert series is $(1-t^e)(1-t^f)/(1-t)^2$, with length $ef$ and zero in degrees $\ge m=e+f-1$. Thus $\mathfrak m^m\subset pA$, and $A$ is finite over $\mathbf Z_p$: lift a basis modulo $p$ and use completeness, since the maximal-ideal and $p$-adic topologies coincide by the bound. Also $p$ is a nonzero divisor in $A$. Indeed if $pZ=KH_1+MH_2$, reduction gives a relation on the regular sequence $\bar H_1,\bar H_2$ in $k[[X,Y]]$, hence a multiple of its Koszul syzygy. Subtract a lift of this syzygy, then divide the two remaining coefficients by $p$ in the ambient ring. This gives $Z\in(H_1,H_2)$ and proves that $A$ is free of rank $ef$ over $\mathbf Z_p$.

Augmentation splits $A=\mathbf Z_p\oplus\mathfrak m$. For $j\ge2$ one has $j-1\ge m v_p(j)$; for $p\mid j$ use $j-1\ge(p-1)v_p(j)$. Thus $X^{j-1}$ is divisible by $p^{v_p(j)}$ in $A$ and its quotient still augments to zero. Since $\binom qj/q=\binom{q-1}{j-1}/j$, the polynomial $((1+X)^q-1)/(qX)$ evaluated termwise in $A$ is integral and lies in $1+\mathfrak m$. It is a unit, and the same holds for $Y$. The two finite group relations therefore generate $q\mathfrak m$, proving (3), including at $m=p-1$. Two nonzero Fourier spectra without the information about the two integral equations do not imply (3).

## Every integral coordinate of the strict Newton moments

Write the representatives as
$$
      Q=p^{b-s}\sum_{i+j\le r} c_{ij}D_{ij}P,\qquad
      D_{ij}=\sum_{m,n=0}^{q-1}{m\choose i}{n\choose j}
                               \sigma^{\epsilon m}\tau^{\epsilon' n},
       \qquad B\ge s\ge b,                                         \tag{4}
$$
with integral coefficients and fixed coordinate signs. For the divisible packet use the top degree $i+j=\delta+1$ with $s=b+w$ of the binary theorem. The full positive theorem uses $r=\dim\operatorname{Sel}_p(E/\mathbf Q)-1$ and its stated $s$. In both cases the indicated division is in the actual point lattice.

For $z=\sum z_{ab}\sigma^a\tau^b\in R$, with $0\le a,b<q$, put
$$
          C_{uv}(z)=\sum_{a,b=0}^{q-1}{a\choose u}{b\choose v}z_{ab},
                      \qquad 0\le u,v<q.
$$
These are the coefficients in the ordinary augmentation coordinates of the representative of bidegree $<q$. For each such pair define
$$
 K_{uv}=\max\!\left(0,\
   \min_{i+j\le r}\left\{
     (B-\lfloor\log_p(i+u+1)\rfloor)_+
       +(B-\lfloor\log_p(j+v+1)\rfloor)_+-s\right\}\right).        \tag{5}
$$
The minimum may be restricted to the prescribed support of (4). Define a $G$-stable lattice $T\subset R$ by the integral tests
$$
                    C_{uv}(gz)\in p^{K_{uv}}\mathbf Z_p
                \qquad\hbox{for all }g\in G,\ 0\le u,v<q.           \tag{6}
$$
It contains $p^{2B-s}R$. Each strictly local represented mark satisfies
$$
                    \Lambda Q/p^b\in T^2\cap J=:J_{\rm high}.       \tag{7}
$$
Thus the lower bound $m_j-1$ for every $j$ in (2) holds even for
$$
                   J_{\rm high}/(J_{\rm high}\cap R(h_1,h_2)).       \tag{8}
$$
Indeed the strict group injects into the image of $J_{\rm high}$ in $J/\Lambda L$ and (8) surjects onto this image. The same result holds at either place separately using its single logarithm column and saturation.

To prove (7), consider the one-coordinate circular sum
$$
     S_{i,u}(c)=\sum_{n=0}^{q-1}{n\choose i}
                      {\,(\epsilon n+c)\bmod q\,\choose u},
$$
where the reduced argument is in $[0,q-1]$, with $0\le c<q$. Before reduction the summand is an integer-valued polynomial in $n$ of degree at most $i+u$, including for the negative sign. Its binomial basis coefficients are integral by finite differences. Summation uses $\sum_{n<q}\binom nk=\binom q{k+1}$, zero for $k+1>q$ and divisible by $p^{B-v_p(k+1)}$ otherwise. Reducing the argument changes it by $q$, $-q$ or zero. The binomial translation identity introduces correction coefficients $\binom{\pm q}{j}$, $1\le j\le u$, each divisible by $p^{B-v_p(j)}$ since $j\binom{\pm q}j=(\pm q)\binom{\pm q-1}{j-1}$. This bound applies on every summand where wrapping occurs. Therefore
$$
                       v_p S_{i,u}(c)\ge
                           (B-\lfloor\log_p(i+u+1)\rfloor)_+ .
$$
In a translated moment of $D_{ij}h_l$, the contribution of each coefficient of $h_l$ is a product of two such sums. Dividing by $p^s$ as prescribed by (4)–(7) proves (5). Strict localization guarantees integrality even where (5) gives zero precision.

For instance, all moments with $u+r+1<p$ and $v+r+1<p$ vanish modulo $p^B$ on (7). For an individual term it suffices that $u+i+1<p$ and $v+j+1<p$. When $p>r+2$ this removes from the image of the strict classes, in particular, the automatic one-place quotient consisting of the augmentation terms through total degree $p-2-r$: at a full trace-zero orbit the strict representatives lie in the kernel of that quotient. The tests continue with decreasing precision at larger indices. The remaining Smith entries of (8) depend on the actual values.

## What the absolute character valuations determine

For one normalized logarithm $h\in I=\ker(R\to\mathbf Z_p)$ suppose the first nonzero homogeneous form modulo $p$ has degree $m<p-1$ and equals $H$. An order-$p^j$ geometric character sends $(\sigma,\tau)$ to $(\zeta^a,\zeta^b)$ with $\zeta$ primitive and at least one of $a,b$ a $p$-unit. With $t=\zeta-1$,
$$
                      h(\chi)/t^m\equiv H(\bar a,\bar b)\pmod t .
$$
Indeed $\zeta^a-1\equiv at\bmod t^2$, and the $p$-divisible lower terms vanish through degree $m$ since $v_t(p)=p^{j-1}(p-1)>m$. Thus outside at most $m$ directions in $\mathbf P^1(\mathbf F_p)$ every lift and every level has exact valuation $m$ in its own uniformizer. If $H$ has no rational projective zero, every nontrivial character is active and
$$
             \ell(I/Rh)=m\,\frac{(p+1)(p^B-1)}{p-1}-2B.            \tag{9}
$$
There are $p^{j-1}(p+1)$ rational character orbits of exact order $p^j$, each contributing $m$ to the valuation of the determinant on $I\otimes\mathbf Q_p$. Their sum is $\ell(I/hI)$. Since the annihilator of $h$ in $R$ is $\mathbf Z_pN$ with $N=\sum_g g$, multiplication identifies $Rh/hI$ with $R/(I+\mathbf Z_pN)$, of length $2B$. This proves (9).

Even (6) cannot give a universal upper bound for arbitrary integral elements of full support. Fix $B,b,s,r$ and put $h=X+p^M Y$ for arbitrarily large $M$. Every nontrivial character is active: if $\chi(\sigma)\ne1$ its first term has valuation at most $1/(p-1)$, and otherwise the second term is nonzero. Reduction $\sigma\mapsto1$ maps $I/Rh$ onto $(\tau-1)\mathbf Z_p[C_q]/p^M(\tau-1)\mathbf Z_p[C_q]$. The one-place group in (8) maps to a subgroup containing $q-1$ independent directions of order $p^{M-(2B-s)}$ whenever $M>2B-s$, because $p^{2B-s}I\subset T\cap I$. This is a group-ring example. An upper bound for the actual two local logarithms or their specified moment classes at infinitely many study primes remains open.
