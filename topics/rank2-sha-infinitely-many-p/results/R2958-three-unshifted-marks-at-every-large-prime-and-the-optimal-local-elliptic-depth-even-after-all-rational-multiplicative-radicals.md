# R2958 — Three unshifted marks at every large prime and the optimal local elliptic depth even after all rational multiplicative radicals

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-three-unshifted-marks-at-every-large-prime-and-the-optimal-local-elliptic-depth-even-after-all-rational-multiplicative-radicals.md)。以下保留全部证明正文。

# Three unshifted marks at every large prime and the optimal local elliptic depth even after all rational multiplicative radicals

Use the curve $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, independent rational points $P,Q$, and $\delta=\sqrt{-3}$. Put $Z_t=P+(t+\delta)Q$ and $X_{t,a}=K(E[p^a],p^{-a}Z_t)$. For **any three distinct fixed integers** $i,j,k$ and every sufficiently large rational prime $p$, at least one of these three marks has the full compatible everywhere unramified $\mathrm{UT}_3(\mathbf Z/p^a)$ extension of R2954 at every $a$, with all study, old bad, and inert auxiliary reflection primes split as there, and without a toric base change or a depth increase. In any fixed list at most two members fail the constructive test at each sufficiently large $p$. This assertion also holds uniformly for every integer interval of diameter at most $c p^{1/4}$ for a sufficiently small absolute $c$, independently of the starting point.

The elliptic shift $e_{\rm ell}(p)$ of the single-mark elliptic–toric construction in R2954 satisfies the stronger uniform bound
$$
                         e_{\rm ell}(p)\ll_{E,P,Q}p/\log p.           \tag{1}
$$
In the indicated construction it is optimal for retaining the two-point translation quotient with complete splitting at the ordinary study prime. Even over the entire local elliptic division field, after adjoining all roots of all rational local multiplicative elements, a smaller shift leaves an explicitly determined nonzero decomposition group at high depth. The optimality concerns the indicated relative translation quotient and makes no assertion about other unramified extensions of the same base.

## The common square in both exceptional tests

We recall the actual local data from R2946 and R2954. Write $x,y$ for the rational local point logarithms and let $(x_0,y_0)\ne(0,0)$ be their leading pair modulo $p$, after dividing by their common minimum power of $p$. The fixed integral local relation column $A$ is proportional modulo $p$ to $(x_0,y_0)$. In the three-dimensional center with coordinates $X^2,XY,Y^2$, choose an integral primitive functional $l$ killing the two local columns $A^2,k$ throughout the tower. Its reduction is nonzero, and kills $(x_0X+y_0Y)^2$. The possible failures of the central test are roots of the nonzero polynomial
$$
                   f_l(T)=l\big((T^2+3)X^2-2TXY+Y^2\big).
$$
At an inert study prime there is no local translation failure. At a split prime there can also be a failure when $x_0+(t\pm\delta)y_0=0$ in $\mathbf F_p$, where either residue embedding of $\delta$ may be used. Every mark free of both failures has all the conclusions of R2954.

If $y_0=0$ there are no local translation failures. Otherwise put $s=-x_0/y_0$. If two distinct tested integers $i,j$ fail locally, one has $(i-j)^2+12=0\bmod p$, as long as their residues are distinct. This nonzero positive integer has size $O(1+|i-j|^2)$. We may thus assume that there is at most one local failure in the indicated interval, and consequently any three failures would require one local failure $i$ and two central failures $j,k$.

The commutator vectors at $j,k$ are independent. The functional vanishing on them must reduce to a scalar multiple of
$$
                         (1,(j+k)/2,jk-3).
$$
Evaluating this functional on $(x_0X+y_0Y)^2$ gives $(s-j)(s-k)=3$. Since $i$ is a local failure, $s=i\pm\delta$. In particular $p$ divides the rational norm
$$
 \left((i-j)(i-k)-6\right)^2+3\left(2i-j-k\right)^2.                \tag{2}
$$
This positive integer never vanishes. If the second square vanishes, $i$ is the midpoint of $j,k$, and $(i-j)(i-k)<0$. If the diameter of the menu is $B$, (2) is at most $(B^2+6)^2+12B^2$. For $B\le cp^{1/4}$ with a sufficiently small fixed $c$ and $p$ sufficiently large, the right side is strictly less than $p$. The two-local-failure integer is also below $p$. This proves the asserted uniform and fixed-menu results. In particular for any fixed $M>2$ distinct tested integers one mark has upper natural density of success at least $1-2/M$ among all rational primes, by summing the success indicators along the primes.

## An elliptic shift of size at most a constant times $p/\log p$

The inert shift is zero. For a large split $p$, at either place $v$ of $K$ let $\pi_v\in\mathcal O_K$ be the CM endomorphism lifting the Frobenius of the reduction at $v$. The existence of this lift is the good ordinary CM Frobenius theorem; here all endomorphisms are defined over $K$ and the CM order is maximal. The endomorphism $\pi_v-1$ sends $Z_0$ into the formal group at $v$. Its tangent multiplier is a unit, since the derivative of the reduction of $\pi_v$ is zero. Its degree is $N(\pi_v-1)=\#E(\mathbf F_p)=O(p)$ by the Frobenius polynomial. For $R_v=[\pi_v-1]Z_0$, the nonzero formal parameter satisfies
$$
 v_p(t(R_v))=v_p(\log_v Z_0),\qquad
 v_p(t(R_v))\log p\le h(x(R_v))
             =2N(\pi_v-1)\widehat h(Z_0)+O_E(1).
$$
Here the denominator of the absolute Weil height is $[K:\mathbf Q]=2$, and $v_p(x(R_v))=-2v_p(t(R_v))$. This proves (1) by the defining difference of valuations. The argument applies at the two embeddings separately, with their respective CM Frobenius lifts.

## The exact surviving formal translation over every rational toric radical

At a split study completion write $F=\mathbf Q_p$, let $D=F(E[p^\infty])$, and let $D^{\rm tor}$ be its compositum with the full fields of $p$-power roots of all elements of $F^\times$. The prime-to-$p$ torsion in $E(F)$ is infinitely $p$-divisible. Its pro-$p$ completion is the rank-one formal group line, since the rational point $(0,15)$ has order three and for large $p$ Hasse gives $0<\#E(\mathbf F_p)<2p$ and hence $p\nmid\#E(\mathbf F_p)$. Choose an actual primitive point $U$ of the formal group. Define $k\ge0$ by the closed span of the rational $P,Q$ being $p^k\mathbf Z_p U$. At the chosen place the marked point $Z_0$ generates $p^{k+e}\mathbf Z_p U$ for $e=e_v\ge0$ from R2954. These integers are finite, since the points concerned are nontorsion and the kernel of the local logarithm is torsion.

The Kummer extension of all divisions of $U$ over $D$ has full translation group the rank-one connected ordinary Tate module $T^+$. Indeed the pro-$p$ points belong to the connected part. With split CM the connected and étale parts of the $p$-divisible group split integrally by the two idempotents. The residual Kummer class of $U$ in $H^1(F,T^+/p)$ is nonzero, by primitivity and the preceding local group decomposition. Restriction to $D$ preserves this nonvanishing: the abelian group $\operatorname{Gal}(D/F)$ contains an inertia element acting by a scalar different from one on $T^+/p$, by its cyclotomic tame inertia action. The central-element cohomology lemma gives $H^1(\operatorname{Gal}(D/F),T^+/p)=0$. Compactness and Nakayama then give the full $\mathbf Z_p$ translation line.

On this translation group conjugation by $\operatorname{Gal}(D/F)$ is the character $\chi_{\rm cyc}\alpha^{-1}$, where $\alpha$ is the unramified étale character; the determinant pairing gives the formula. Its unramified unit Frobenius value is different from one modulo $p$, since otherwise the Frobenius polynomial $1-a_p+p=\#E(\mathbf F_p)$ would vanish modulo $p$. In contrast the Galois group over $D$ of the compositum of all the indicated multiplicative Kummer fields is an abelian pro-$p$ subgroup of a product of copies of $\mathbf Z_p(1)$, on which conjugation acts by $\chi_{\rm cyc}$. This uses the fact that the radicands belong to $F$. A nonzero common quotient of the two extensions would give a common quotient of order $p$ carrying the same conjugation action: every quotient of the single formal translation line is procyclic. The displayed residual characters differ. The intersection is therefore $D$, and the full primitive formal translation still survives over $D^{\rm tor}$.

For $b\ge0$ the Kummer field of level $b$ of a point generating $p^u\mathbf Z_p U$ over this enlarged base is the layer of degree $p^{(b-u)_+}$ in the same single $\mathbf Z_p$-tower. To see this for a $p$-adic unit coefficient, reduce the coefficient modulo $p^b$ and apply the local Kummer map; a unit multiple generates the same field since all torsion is in the base. The level-$a$ joint field of $P,Q$ has degree $p^{(a-k)_+}$ and the level-$(a+d)$ marked field has degree $p^{(a+d-k-e)_+}$. Their compositum over the latter field thus has exact degree
$$
                    p^{\min((e-d)_+,(a-k)_+)}.                       \tag{3}
$$
For $d<e$ and all sufficiently large $a$ this group has order $p^{e-d}$. Passing to $D^{\rm tor}$ could only decrease the surviving translation over the original finite marked base. Formula (3) proves that the maximum of the two local shifts is necessary for complete splitting if the full two-point translation quotient is retained. R2954 proves that the maximum suffices after the stated toric correction to the center. In particular the obstruction to a shortened elliptic shift at these ordinary primes already occurs before the central choice.

The menu argument exploits the relation between the two possible local failures and the square in the central constraint; separate root counts only give five marks. The degree estimate uses the CM Frobenius endomorphism of degree $O(p)$ in place of multiplication by the reduction group order. Neither the menu nor the optimal local shift is an upper bound for the full usual primary group.
