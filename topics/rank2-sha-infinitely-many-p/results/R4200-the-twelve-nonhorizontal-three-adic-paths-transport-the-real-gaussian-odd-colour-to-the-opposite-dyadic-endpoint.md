# R4200 — The twelve nonhorizontal three-adic paths transport the genuine Gaussian quartic colour to the opposite dyadic endpoint

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-twelve-nonhorizontal-three-adic-paths-transport-the-real-gaussian-odd-colour-to-the-opposite-dyadic-endpoint.md)。以下保留全部证明正文。

# The twelve nonhorizontal three-adic paths transport the genuine Gaussian quartic colour to the opposite dyadic endpoint

Use the [four right ideal classes at the dyadic place](../notes/2026-12-14-four-ideal-classes-and-the-four-explicit-inert-neighbours-of-the-genuine-dyadic-order-of-the-gaussian-rank-two-projector.md). Put $t=(1+i)^3$, $R=\mathbf Z[i]+t\mathbf Z[i]j$; write $I_0=R,I_1,I_+,I_-$ for those classes with their explicit adelic representatives of unit ideal norm. The [actual inert-three trace](../notes/2026-12-14-the-complete-inert-three-table-removes-the-tame-trace-and-its-odd-part-is-exactly-one-half-of-the-original-gaussian-derivative.md) has an outer shell of norm $9n$ primitive at three and an inner shell of norm $n$, for $3\nmid n$. The following calculation transports the complete three colour when summing over these two shells. At a separate split prime the row line of a primitive singular matrix is preserved. Conditions imposed on its column instead require a separate terminal calculation.

At three identify a quaternion $y=b+ta j$ with the linear map
$$
      z\longmapsto bz+c a\bar z,\qquad c^2=-8,\quad c\equiv1\bmod9.
$$
Indeed $j$ acts by $(c/t)$ times conjugation with norm $-1$. Put $\omega(1+i)=\zeta_8$, $\theta=\omega^4$, $\zeta=\omega^{2k+4}$ on $\mathbf F_9^\times$, with $k$ the odd exponent from the genuine Artin input. Both $\theta,\zeta$ descend to projective lines over $\mathbf F_3$. Use trace pairing and write $y^*v=bv+\bar a\bar v$ modulo three. For $y$ invertible there put
$$
  C(y)=\sum_{v\in\mathbf F_9^\times/\mathbf F_3^\times}
                          \theta(v)\zeta(y^*v\bmod\mathbf F_3^\times).
$$

## The twelve generators and the entire local colour

The four primitive norm-nine right subideals of $R$ with class $I_0$ are $gR$ for $g=1+t u j$, $u\in\mu_4$. The eight others are $gI_1$ with $g=v+2j$ and $Nv=5$. In the first case the norm equation $Nb+8Na=9$ gives $a,b$ units, after excluding scalar multiples of three, and we quotient by the four right units. In the second case the local condition for the morphism is $g(1+2j)\in R_2$, or for $g=v+w j$ the condition $2v+w\in t\mathcal O_2$. Half-integral Hurwitz elements cannot occur, since the second coefficient then still has valuation $-1$ after multiplication (Gaussian valuation $v_{1+i}$). Thus $w=2u$ with $u$ odd and $Nv+4Nu=9$, giving $Nu=1,Nv=5$. Multiplying on the right by a unit of the left order of $I_1$ normalizes $w$ to $2$, with the listed eight remaining values of $v$. Each inclusion is primitive at three. These twelve distinct inclusions exhaust the $|\mathbf P^1(\mathbf Z/9)|=12$ possibilities. Every outer quaternion factors uniquely through one of them as $g y$, with $y\in I_0$ or $I_1$ of norm $n$. This follows by taking the image submodule modulo nine at three; the primitive image modulo nine is a free rank-one summand there.

For a rank-one residue $g$ write its map as $z\mapsto w\operatorname{Tr}(v z)$. Then its linear and conjugate-linear coefficients are $wv,w\bar v$. The bare outer character $\omega^{k+4}(a)\omega^{-k}(b)$ on $g y$ is precisely
$$
                        \theta(w)\zeta(y^*v).
$$
The studied trace multiplies it by nine. For the four returns $w v=1$, $\bar v/v=u$, so $v$ runs through the four projective lines and $\theta(w)=\theta(v)$. For the eight nonreturns $w v$ ranges over the norm-five integers. Their residues have norm $-1$ at three and each of the four occurs twice, whereas $w\bar v=2/t$ is fixed. Consequently all four $v$ occur twice and $\theta(w)=-\theta(v)$. The respective transported outer sums are therefore $9C(y)$ and $-18 C(y)$.

The inner weight equals $9C(y)$. If $a$ or $b$ vanishes modulo three, $y^*$ is multiplication or multiplication followed by conjugation, whence character orthogonality gives $C(y)=0$. Otherwise $b/a\in(1+i)\mu_4$; the character is covariant under independent unit rotations and common scaling. For an explicit check scale $a=1$; under common scaling by $a$ the sum changes by $\theta(a)$, by substituting $v'=a v$. For $b=1+i$, since the two even $\theta$-lines are $1,i$ and the total $\zeta$-sum is zero, $C=2(\zeta(-1+i)+\zeta(-1))=2(1+i^k)$. Replacing $b$ by $i^e b$, $e=1,2,3$, gives respectively $2(i^k-1),-2(1+i^k),2(1-i^k)$, using the same two-line evaluation. These are exactly the values of the divided inner weight in the linked table. Thus, after adding the inner shell, the old weights on $I_0,I_1$ are $+18C(y),-18C(y)$.

At $13$ and at $p$, represent $b+ta j$ at a split place by the matrix with rows $(b,ta),(-\bar t\bar a,\bar b)$. The line coordinate is the second entry divided by the first. Every displayed norm-nine generator is invertible at these places; hence the row module is preserved by its left multiplication, including modulo $p^s$ at any depth. The extra condition that the output have both rows nonzero modulo $p$ varies with the left multiplier and cannot be imposed on all transported inputs by fiat.

## Which endpoint the sign selects

Write $\sigma_0=1,\sigma_1=-1$. On the two opposite-genus ideal classes define $\epsilon(I_+)=-1,\epsilon(I_-)=1$. For any source $I_A$, $A=0,1$, and line $l\subset I_{A,3}\bmod3$ in the two-dimensional column representation, let $(I_A)_l$ be the subideal specified at three by that image line. Then
$$
                     \sigma_A\,\theta(l)=\epsilon([(I_A)_l]).             \tag{1}
$$
To verify it let $d_\pm=1\pm i$. For $A=0$ the two arrows to $I_\pm$ are $(1-d_\pm j)I_\pm$ and its left multiple by $i$. For $A=1$ the two are $(1+\bar d_\pm j)I_\pm$ and its left multiple by $i$. For the latter, at two the second coefficient after multiplication by $(1+2j)^{-1}$ on the left and by $1+d_\pm j$ on the right is divisible by $t$: modulo $t$ its numerator is $d_\pm+\bar d_\pm-2=0$. At three the inclusions have norm three, and the two lines in each pair are distinct since $i$ has no rational eigenline there. At the remaining primes they are unit changes. For a rank-one map with coefficients $1,h/t$ modulo three the image line $w$ has $w/\bar w=h/t$, hence $\theta(w)=(h/t)^2$. Using $t=1-i\bmod3$ gives on the ordered endpoints $(I_+,I_-)$ respectively the signs $(-,+)$ and $(+,-)$ from the two sources, proving (1).

For a covector $v$ the line $\ker\operatorname{Tr}(v z)$ is $i v^{-1}\mathbf F_3$ and has $\theta$-value $\theta(v)$. Hence in the transported sum $\sigma_A C(y)$ the entire old quadratic sign is the endpoint sign of the image of the fixed input kernel $\ker\operatorname{Tr}(w z)$, after writing $w=y^*v$. This identifies the original coupled three-and-thirteen test with the other genus of the same genuine dyadic ideal class module. The native angular derivative still requires its marked ordinary row integral.
