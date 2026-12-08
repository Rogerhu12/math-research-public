# R2117 补充：两个真实极点因子的四次方支撑界与固定五同源

**状态：已证明。** 本页保留原异常曲线及其同一个有理half；不假定每个原输入必有half。设 $p>37$ 为本课题负平方共域支的原首素，$K=k=M=\mathbf Q(\sqrt{-3})$，$u=a^{2p},v=b^{2p}$，$a,b$ 为互素、异于彼此且素于6的正整数。原 $P_-$ 有有理half时，真实order-labelled两因子 $XY=b$ 满足 $X,Y>1$。对每个 $\epsilon>0$，
$$
 \operatorname{sf}(X),\operatorname{sf}(Y)\gg_\epsilon p^{4-\epsilon},
 \qquad \operatorname{sf}(b)\gg_\epsilon p^{8-\epsilon}.             \tag{A}
$$
常数可能无效。若原half指标 $3\mid N$，则实际三倍分母块满足
$$
 \operatorname{sf}(b_0)\gg_\epsilon p^{8-\epsilon},\quad
 \operatorname{sf}(b)\gg_\epsilon p^{16-\epsilon},\quad
 \max(a,b)\gg_\epsilon p^{72-\epsilon}.                              \tag{B}
$$
$P_+$ 交换两端点。固定任一个因子的平方自由部分，或任意固定 $k\ge2$ 的 $k$ 次幂自由部分，都只剩有限原half参数；这一较弱有限性已在第一部分完整证明，不重复计作新加强。

同时对**所有** $p>37$，而非仅足够大p，真实Frey曲线
$$
 F:y^2=x^3+4zx^2+2\cdot3^jX^{4p}x,\qquad
 3^jX^{4p}-Y^{4p}=2z^2,\quad j\in\{1,5\},
$$
都有 $F[p]\simeq E_*^{(e)}[p]$，其中 $E_*:y^2=x^3+4x^2+6x$、$e=(z/3)$。绝对不可约使正文的半单表示同构就是完整剩余模块同构。固定五同源字符及所有原极点的共同迹条件见第二部分；第三部分给完整768谱证书，第四部分补列短理想和的全部关键估计。

来源：第一部分为6a983240相关源/blob435bbc的完整模16基础；第二部分为2a2aa0a8f3c507eb32c5325c35d281a17a6ac955/blob48ad018df98fbb0490260775f5962c0e8f60f1d2的完整21021字。root逐段核读并独立执行固定768整数证书，核过Bennett–Skinner的真实case(ii)/降层和Darmon–Granville定理2原文。后续d82e8a7e源新增的其它加强没有混入本页未核结论。

## I. 原半点的两个因子与模十六迹


Let $p>37$ be an original exceptional first prime with $K=k=M=\mathbf Q(\sqrt{-3})$ on the negative-square family. Write $u=a^{2p}$ and $v=b^{2p}$ with distinct positive coprime $a,b$ prime to six. Put $S=u^2-v^2$. Suppose $P_-=(-S,2uS)$ on
$$
 C:y^2=x^3-3S^2x+2(u^2+v^2)S^2
$$
has a rational half. The result for $P_+=(S,2vS)$ exchanges the endpoints. No condition on the index modulo three or on a Mordell–Weil rank is needed.

There are two coprime integers $X,Y>1$, with $XY=b$, that are defined by the actual half. Put $S_X=\operatorname{sf}(X)$ and $S_Y=\operatorname{sf}(Y)$, where $\operatorname{sf}$ takes the product of primes having odd valuation. For either choice $Z=X,Y$ the following hold.

* Fixing $S_Z$ leaves only finitely many original half parameters, including the possible $p$. In particular, for all sufficiently large $p$, there is a prime of odd valuation in each of the two disjoint factors. One factor may have arbitrarily many further primes of even valuation in this assertion.
* The associated trace test modulo $16$ has a finite Galois field $L_Z/\mathbf Q$ of absolutely bounded degree. Its ramified primes outside $6$ are **exactly** the primes dividing $S_Z$. At each one of them there is an inertia element that changes the trace, on a specified coset, by $8\bmod16$. The tests for $X$ and $Y$ use the two curves in a rational $2$-isogeny.
* For $S_Z>1$ the discrepancy from a rational newform at the fixed level $768$ can be witnessed at a prime $\ell$ of size at most $(2 S_Z)^{O(1)}$, effectively. If GRH is assumed for the Dedekind zeta functions of the bounded-degree comparison fields below, then $\log(2S_Z)\gg\sqrt p$ for each factor and all sufficiently large $p$. Unconditionally the original Tate sign already gives $S_Z\ge2p-1$ whenever $S_Z>1$.

### The original factorization and the finite cases

On the fixed curves $E:y^2=x^3+3x$ and $E':y^2=x^3-12x$ set $G=(1,2)$ and $H=(6,12)$. Under the dual $2$-isogeny, $H$ maps to $G$. For the actual odd index $N$ of the half, the two EDS factors of the denominator on the integral scaling of $E'$ are $X^p,Y^p$. More explicitly, $X$ contains exactly the primes $q\mid b$ for which the reduction order of $H$ is twice that of $G$, with its full $b$-valuation. At the primes of $Y$ these two orders agree. The factorization of the difference of squares on $y^2=x^3+243x$ gives
$$
        3^j X^{4p}-Y^{4p}=2z^2,\qquad
        j\in\{1,5\},\qquad (z,6XY)=1.                         \tag{1}
$$
Both factors exceed one by the quartic Pell calculation. In particular $(-2/q)=1$ for $q\mid X$ and $(6/q)=1$ for $q\mid Y$. The order identification is needed when transferring the separate conclusions back to the original endpoint. [Fixed-point factorization, (3), (4), (7), (8)](../notes/2026-12-08-two-prime-divisors-and-the-prime-index-of-an-original-rational-half.md)

Fix $S_Y=d$ and write $Y=d w^2$. Equation (1) becomes
$$
  3^j (X^p)^4-d^4\big(d^{(p-1)/2}w^p\big)^8=2z^2 .
$$
The three integer variables are pairwise coprime. For either value of $j$ this is a fixed proper generalized Fermat equation with reciprocal exponent sum $7/8<1$. Theorem 2 of Darmon–Granville gives finitely many possible triples. With $S_X=d$ the same proof uses signature $(8,4,2)$. Since $X,Y>1$, finiteness first bounds $p$, then bounds both factors and $b$. The denominator of the fixed multiple $NG$ is now supported on a fixed finite set (on the scaled model it is exactly $b^p$). Siegel's theorem bounds the set of such rational multiples. The fixed rational function evaluated at $((N-1)/2)G+\tau$, $\tau=O$ or $(0,0)$, gives the original endpoint ratio and hence finitely many $a$. This finiteness argument gives no numerical cutoff. More generally, for any fixed $k\ge2$ the same argument works with the $k$th-power-free part of either factor fixed: write $Z=dw^k$, separate $p\bmod k$, and apply the fixed signatures $(4k,4,2)$ or $(4,4k,2)$. [Darmon–Granville, *Bull. London Math. Soc.* 27 (1995), Theorem 2, pp. 515, 526–527](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf)

### The two isogenous Frey curves

Apply Bennett–Skinner to $(A,B,C)=(-1,3^j,2)$, the power bases $(Y^4,X^4)$ and the square root $z$. The coefficients and the variables meet the pairwise coprimality conditions, $C$ is squarefree, $p\nmid6XY$ by the original Tate condition and $p>j$. Their case (ii) gives
$$
  F:y^2=x^3+4zx^2+2\cdot3^jX^{4p}x,\qquad
  F':y^2=x^3-8zx^2-8Y^{4p}x.                                  \tag{2}
$$
Here $F'$ is the quotient by $(0,0)$. The exact lowered level is $2^6\,2^2\cdot3=768$. The exponent at $3$ survives since $p\nmid2j$. The nontriviality required by the level-lowering result follows from $X,Y>1$. The same residual representation occurs for both curves, the isogeny having degree prime to $p$. [Bennett–Skinner, *Canad. J. Math.* 56 (2004), §2 case (ii), Lemmas 2.1, 3.2 and 3.3](https://doi.org/10.4153/CJM-2004-002-2)

Write $K_0=\mathbf Q(\sqrt{-2})$, $K_1=\mathbf Q(\sqrt6)$. The quadratic factors after removing $x$ in (2) have discriminants $-8Y^{4p}$ and $32\cdot3^jX^{4p}$. Thus the full $2$-division fields are $K_0$ and $K_1$, respectively. Both rational kernels are the indicated points $(0,0)$. For $q\mid XY$ the reduction is multiplicative and the displayed equation minimal since $c_4$ is a $q$-unit. The valuations of the minimal discriminants are
$$
\begin{array}{c|cc}
  & q\mid X & q\mid Y\\ \hline
 F  &8p v_qX&4p v_qY\\
 F' &4p v_qX&8p v_qY .
\end{array}                                                       \tag{3}
$$
At a prime in a $4p$ column the rational point $(0,0)$ is smooth, so its reduction spans the toric line mod $2$. Indeed the order-two point in the smooth torus is unique over the algebraic closure. In an $8p$ column it reduces to the node. These statements also hold for nonsplit multiplicative reduction after unramified base change.

### The trace field and its actual inertia

For measuring $Z=Y$ set $(A,A',J,J')=(F,F',K_0,K_1)$; for $Z=X$ use $(F',F,K_1,K_0)$. Write $\rho$ for the $2$-adic Tate module of $A$. Define the subgroup
$$
  D=\{g\in G_J:\ \operatorname{tr}(\rho(gh))\equiv
              \operatorname{tr}(\rho(h))\pmod {16}\quad\forall h\in G_J\}.
$$
This is the stabilizer of the trace function on $G_J$ under left translation. It is normal in $G_\mathbf Q$ by conjugacy invariance and normality of $G_J$. It contains the kernel on $A[16]$, since $J=\mathbf Q(A[2])$. Take $L_Z=\overline{\mathbf Q}^{D}$. The trace on $G_J$ is a conjugacy-invariant function of its image in this bounded-degree quotient.

At a bad prime $q\mid XY$ the inertial tame generator on the Tate module is $1+v_q(\Delta_A)U$, with $U$ a primitive traceless rank-one nilpotent, up to a $2$-adic unit in the coefficient. This follows from the Tate uniformization, including its unramified quadratic twist. For $h\in G_J$ we have $\rho(h)\equiv1\bmod2$ and $\operatorname{tr}(U)=0$. Thus a coefficient divisible by $8$ kills the trace difference modulo $16$. This disposes of the whole opposite column and all even valuations in the measured column.

For $q\mid S_Z$, take the first vector of a basis to lift the rational $2$-point. Then $U\bmod2$ is the matrix unit $e_{12}$ because its image and kernel are the toric line. A matrix for $h\in G_J$ is $\left(\begin{smallmatrix}\alpha&\beta\\2c&\delta\end{smallmatrix}\right)$. Passing to the isogenous lattice by adjoining half the first basis vector gives $\left(\begin{smallmatrix}\alpha&2\beta\\c&\delta\end{smallmatrix}\right)$. Thus $c$ is odd precisely when $h$ acts nontrivially on $J'$. Such $h$ exist because $J\ne J'$ are distinct quadratic fields. For every such $h$ one has
$$
 \operatorname{tr}\big(U\rho(h)\big)
  =2\operatorname{tr}\big(U(\rho(h)-1)/2\big)\equiv2\pmod4 .
$$
As $v_q(\Delta_A)\equiv4\bmod8$, multiplication by a generator of inertia changes the trace at $h$ by $8\bmod16$. This proves the asserted exact set of ramified primes away from $6$ for each individual field. Good reduction away from $6XY$ accounts for all the remaining primes.

There is also a full $8$-division proof of the finite square case. If $S_Z$ is fixed, (3) makes $A[8]$ unramified away from $6S_Z$, before passing to any trace quotient. The degree is absolutely bounded, hence Hermite–Minkowski places every such full division field in a fixed number field. A basis with its fixed Weil pairing then yields a point on the same genus-five curve $X(8)$ over that field (enlarge it by $\mu_8$ if necessary). Faltings gives finitely many $j(A)$. The two-isogeny gives finitely many $j(F)$ also when $A=F'$. For $F:y^2=x^3+u_2x^2+u_4x$, set $s=u_2^2/u_4=4(1-Y^{4p}/(3^jX^{4p}))$. Since $j(F)=256(s-3)^3/(s-4)$, finiteness yields the same bounded ratios and the same endpoint conclusion as above.

### Comparison with the lowered system

There are finitely many weight-two newform orbits at level $768$ and trivial character. For each nonrational orbit fix a good prime $r$ with $a_r(f)\notin\mathbf Q$. Such a prime exists by strong multiplicity one applied to $f$ and its coefficient conjugates. When $p$ is large enough $r<p$ and $r\nmid XY$ by the original Tate congruence, so the residual comparison puts $p$ in the prime support of
$$
  \prod_{\substack{n\in\mathbf Z\\|n|\le2\sqrt r}}
          N_{\mathbf Q(f)/\mathbf Q}(a_r(f)-n)\ne0 .
$$
All these exceptions form an effective fixed finite set. The orbits and their coefficients are computable by modular symbols, and enumeration of good primes for each nonrational orbit terminates by the preceding existence argument. No tabulation of original exceptional primes enters.

For all other sufficiently large $p$, take a rational newform furnishing the residual representation and its elliptic curve $A_0/\mathbf Q$. All such $A_0$ can be chosen from a fixed finite list, with good reduction away from $6$. Form the Galois extension
$$
          L=L_Z\,\mathbf Q(A_0[16],\zeta_{24}).
$$
Its degree is absolutely bounded, it is unramified outside $6S_Z$, and $\log |\operatorname{disc}(L)|\ll\log(2S_Z)$. Indeed all primes larger than the uniform degree are tame and the local different exponents at the finitely many smaller primes are bounded in bounded degree. The cyclotomic factor ensures $2,3$ are ramified. If $q_0\mid S_Z$, choose $h$ and an inertia generator $g$ at $q_0$ as above. Since $A_0[16]$ is unramified at $q_0$, the reference traces at $h$ and $gh$ agree. The two measured traces differ by $8$; at least one of the two conjugacy classes in $\operatorname{Gal}(L/\mathbf Q)$ therefore has a discrepancy.

The least-prime theorem gives an unramified rational prime $\ell$ in this class with $\ell\ll(2S_Z)^{C}$ for an effective absolute $C$. Under the stated GRH one may take $\ell\ll\log^2(2S_Z)$. For $\ell=p$ this witness already has size at least $p$. For $\ell\mid XY$ the original Tate test gives $\ell\ge2p-1$, even when its inertia has disappeared from $L_Z$. Otherwise both elliptic curves have good reduction. Their integer Frobenius traces are unequal by the discrepancy modulo sixteen and are congruent modulo $p$ by level lowering. Hasse gives $\ell\ge p^2/16$. Thus in all three cases $\ell\ge p$ for $p>37$. Combining with the conditional least-prime estimate gives the two separate exponential-in-$\sqrt p$ bounds. The unconditional polynomial estimate here certifies a bounded discrepancy prime; its numerical lower bound on a nontrivial $S_Z$ is already implied by Tate. [Lagarias–Montgomery–Odlyzko, *Invent. Math.* 54 (1979), 271–296](https://deepblue.lib.umich.edu/bitstream/handle/2027.42/46605/222_2005_Article_BF01390234.pdf); [Bach–Sorenson, *Math. Comp.* 65 (1996), 1717–1735](https://digitalcommons.butler.edu/facsch_papers/1121/)

In particular these conditions apply independently at the two endpoints whenever the corresponding halves are tested. If both are excluded, the existing individual descent gives two independent ordinary unramified quadratic classes in the cubic $F_C$ when $v_2(S)\ge8$, and two independent rational two-Selmer classes on the matched Mordell curve when $v_2(S)\ge9$, with the same cubic-field and matching hypotheses as in the original descent. The finiteness result here does not identify the finite set of square cases or give a contradiction when both labelled factors have large squarefree parts.

### A fixed representation and one quadratic character

There is a more precise description of the variation on $G_J$. Choose the integral basis above separately for each measured curve, always with its rational $2$-point first. In $\operatorname{GL}_2(\mathbf Z/8)$ let $u_0=1+4e_{12}$. This order-two matrix centralizes $\rho_8(G_{\mathbf Q})$: the mod-two image preserves the first line and over $\mathbf F_2$ its entire stabilizer centralizes $e_{12}$. For squarefree $d>0$ write $e_d:G_{\mathbf Q}\to\mathbf F_2$ for the additive character of $\mathbf Q(\sqrt d)$, including $e_1=0$. Then
$$
           \rho_8^0(g)=\rho_8(g)u_0^{\,e_{S_Z}(g)}
                                                                    \tag{4}
$$
is an actual representation with bounded finite target. At each $q\mid S_Z$ the two factors agree on inertia, since both take a tame generator to $u_0$. All remaining $q>3$ are unramified by (3). Hermite–Minkowski and finiteness of the target now give a fixed finite list of possible representations (including all compatible choices of bases). Each representation in the list is unramified away from $6$.

Let $\chi_{16}$ be the cyclotomic character modulo $16$. For $h\in G_J$, $\rho_8^0(h)\equiv1\bmod2$, so $M_0(h)=(\rho_8^0(h)-1)/2$ is a well-defined matrix modulo $4$. Put $t_0(h)=1+\chi_{16}(h)-4\det M_0(h)\bmod16$. This class function on $G_J$ comes entirely from bounded-degree fixed fields unramified outside $6$. On $G_J$ the following identity holds for every element:
$$
    \operatorname{tr}\rho(h)\equiv
          t_0(h)+8 e_{S_Z}(h)e_{J'}(h)\pmod {16}.                  \tag{5}
$$
Here $e_{J'}$ is the additive character of the other fixed quadratic field. To verify the identity put $M=(\rho(h)-1)/2\bmod4$. The product in (4) adds $2 e_{S_Z}(h)e_{12}$ to $M\bmod4$, because $\rho(h)\equiv1\bmod2$. Its determinant changes by $-2 e_{S_Z}(h) M_{21}\bmod4$. The isogenous-lattice computation gives $M_{21}\bmod2=e_{J'}(h)$. Finally $\det(1-\rho(h))=1-\operatorname{tr}\rho(h)+\chi_{16}(h)$ gives (5). This also verifies conjugacy invariance of the combination defining $t_0$ under the full rational Galois group.

In particular at every good prime splitting in $J$ and inert in $J'$ the variable bit in the trace is exactly the rational Legendre symbol of $S_Z$. The possible remaining fixed class functions have not been identified as Dirichlet characters. Applying a one-dimensional Burgess bound over $\mathbf Q$ directly on an arbitrary class of those fixed fields would require a further argument.


## II. 固定五同源、实际模四标架与四次方下界


Let $p>37$ be an original exceptional prime with signed Cartan field and two-division field $K=k=M=\mathbf Q(\sqrt{-3})$ on the negative-square family. Suppose $u=a^{2p},v=b^{2p}$ with distinct positive coprime $a,b$ prime to six. Let $S=u^2-v^2$. Suppose the point $P_-=(-S,2uS)$ has a rational half on $C:y^2=x^3-3S^2x+2(u^2+v^2)S^2$. The result for $P_+=(S,2vS)$ exchanges $a,b$. The conclusions apply to every index of the half.

The actual coprime factors $XY=b$ from the two-isogeny of the fixed point satisfy
$$
3^jX^{4p}-Y^{4p}=2z^2,\qquad j\in\{1,5\},\quad X,Y>1,\quad (z,6XY)=1.
$$
Write $\operatorname{sf}(n)$ for the product of primes of odd valuation. Then
$$
 \operatorname{sf}(X),\ \operatorname{sf}(Y)\gg_\epsilon p^{4-\epsilon},
 \qquad \operatorname{sf}(b)\gg_\epsilon p^{8-\epsilon}.                  \tag{1}
$$
Constants in (1) may be ineffective. For a half of index $N=3r$, let $b_0$ be the part of $b$ supported on primes where the order of the reduction of $G=(1,2)$ on $y^2=x^3+3x$ is prime to three, and $b_1=b/b_0$. Then $\operatorname{sf}(b_0)\gg_\epsilon p^{8-\epsilon}$, $\operatorname{sf}(b)\gg_\epsilon p^{16-\epsilon}$, and $\max(a,b)\gg_\epsilon p^{72-\epsilon}$. Each of these bounds is a necessary condition on the actual half. The following fixed residual congruence is valid for **every** $p>37$ in the statement.

### The reference curve and its actual twist

Set $E:y^2=x^3+4zx^2+2\cdot3^jX^{4p}x$ and let $E'$ be its quotient by $(0,0)$, with equation $y^2=x^3-8zx^2-8Y^{4p}x$. Set
$$
 E_*:y^2=x^3+4x^2+6x,\qquad e=(z/3)\in\{1,-1\}.
$$
Then $E[p]^{\rm ss}\simeq E_*^{(e)}[p]^{\rm ss}$ over $\mathbf Q$. In particular the reference in this congruence is determined by the original parameter.

Indeed the primitive Bennett–Skinner equation gives a weight-two newform of trivial character at exact level $768$ as in the [trace calculation](../notes/2026-12-08-the-two-squarefree-pole-factors-detected-by-traces-modulo-sixteen.md). At $5$, the two original terms $X^{4p},Y^{4p}$ both equal one and $3^j=3$ modulo five. Thus $z=\pm1$ modulo five and $E$ reduces to $E_*$ or its twist by $-1$, which is a local square. Direct counting gives $a_5(E)=-2$.

The complete level-$768$ calculation at $T_5$ was performed in the [fourth-power contact certificate, JavaScript section at commit 67cf74ea4cf85b607407c1bdfb48e9397399ffe8](../notes/2026-12-07-the-fourth-power-contact-at-either-end-of-the-square-c4-parameter.md). It computes the norm-five Brandt operator with discriminant three, divides out the two-adic old spaces via the characteristic-polynomial quotient $P_8P_6/P_7^2$, and removes the eight distinct rational systems. A fresh run of its integer JavaScript gave the coefficients $1,0,-40,0,592,0,-3840,0,9216$ at five and at seven. On the remaining degree-eight space the characteristic polynomial is $(T^2-8)^2(T^2-12)^2$. At $T=-2$ it has prime support only at two. Therefore no nonrational system occurs here, including at $p=41$. The eight rational systems are certified again in Part III below using their actual equations, so no agreement between Cremona and LMFDB class letters is assumed. Their traces at five, in the order of that certificate, are $0,-2,0,2,0,2,0,-2$. The two and only two models with trace $-2$ are
$$
                 [0,-1,0,1,3],\qquad [0,1,0,1,-3].
$$
The changes $x=X+1$ on $E_*^{(-1)}$ and $x=X-1$ on $E_*$ give these exact equations. Thus the two possibilities are precisely $d=-1$ and $d=1$. At three the nodal reduction of $E$ is $y^2=x^2(x+4z)$, of splitting sign $(z/3)$, and $E_*$ is split. The discriminant valuations there are $2j$ and $2$, respectively, both prime to $p$. The one-dimensional inertia invariants, with Frobenius equal to the splitting sign times $3$ in the cyclotomic-line convention, distinguish the signs modulo $p$. Equivalently one can use the two Frobenius eigenvalues $\varepsilon,\varepsilon 3$ of the local semisimplification. This gives $d=e$. The same residual comparison holds for the two rational two-isogenous quotients. [Conductor 768 rational elliptic curves](https://www.lmfdb.org/EllipticCurve/Q/768/)

For any prime $q\mid b$, put $t_q=a_q(E_*)$. The original Tate sign gives $q\equiv(-3/q)\pmod p$, with $q\ge2p-1$. At $q$ the semisimplification on the Frey curve has traces $\pm(q+1)$ modulo $p$. Thus the **same** prime $p$ divides the gcd of $t_q$ for all $M$-inert poles and $t_q^2-4$ for all $M$-split poles, interpreted as one combined list. If $q\equiv5,17\bmod24$, then $q\ge p^2$. Indeed $q\equiv1\bmod4$ and it splits in one of $\mathbf Q(\sqrt{-2}),\mathbf Q(\sqrt6)$. Either $E_*$ or its rational two-isogenous quotient has full two-torsion modulo $q$, so $t_q\equiv 2\bmod4$. It is a nonzero even multiple of $p$ and Hasse gives the stated bound.

The rational cyclic five-kernel on $E_*$ is also explicit. Let $\tau=\zeta_{16}-\zeta_{16}^{-1}$ with $\tau^2=-2+\sqrt2$. The point $P=(\tau^2,2\tau)$ lies on $E_*$. Its doubling has coordinates $(-2-\sqrt2,-2(1+\sqrt2)\tau)$, giving $2P=-\sigma_3P$, where $\sigma_a(\zeta_{16})=\zeta_{16}^a$. As $\sigma_3^2P=-P$, this implies $4P=-P$. Also $\sigma_7P=P$. Thus if $c(q)$ takes the respective values $1,3,4,2$ modulo five on the residue pairs $\{1,7\},\{3,5\},\{9,15\},\{11,13\}$ modulo sixteen, then
$$
        t_q\equiv c(q)+q/c(q)\pmod5,\qquad q\nmid30 .
$$
For example an inert pole $q<p^2$ must have $q\equiv-c(q)^2\bmod5$. A split pole $q<(p-1)^2$ must satisfy $c(q)+q/c(q)=\pm2\bmod5$. These tests on the given divisor of $b$ use no search over possible exceptional primes.

### The two fourth-division comparisons

Put $J=\mathbf Q(\theta)$ with $\theta^2=-2$. The roots of the cubic of $E$ are $0,-2z\pm\theta Y^{2p}$. In the norm-Euclidean ring $\mathbf Z[\theta]$ put $\alpha=Y^{2p}+\theta z$. Its norm is $3^jX^{4p}$. Its conjugate is coprime to it: away from two a common prime must divide both $Y$ and $z$, and the norm is odd. At three, reduction at $\theta=-e$ reads $1-ez=0$. All other exponents are multiples of $4p$. Hence
$$
                    \alpha=(1+e\theta)^j\gamma^{4p}.
$$
For the unit sign here, a generator $\gamma=A+B\theta$ has odd norm and odd $A$. The real coefficient of $\gamma^4$ is $1\bmod8$ and its $\theta$ coefficient is zero modulo four; the same holds for $\gamma^{4p}$. The real coefficients of $(1\pm\theta)^j$ are one for $j=1,5$ (the fifth powers are $1\mp11\theta$). Therefore the positive sign is forced by $Y^{2p}=1\bmod8$.

The first nonzero root $\theta\alpha$ and its conjugate now have the squareclasses of the two corresponding nonzero roots of $E_*^{(e)}$, taken in opposite order if $e=-1$. Indeed $j-1$ is even and the corresponding reference root is $\theta(1+e\theta)=-2e+\theta$. Their ordered difference on the two curves has ratio $Y^{2p}$, a rational square.

For $E'$ take $J=\mathbf Q(\theta)$ with $\theta^2=6$, $\theta>0$, and $\beta=2z+3^{(j-1)/2}\theta X^{2p}$. Its norm is $-2Y^{4p}$. The only common prime with its conjugate is the unique one above two, with valuation one. In fact an odd common prime would divide $4z$ and $2\cdot3^{(j-1)/2}\theta X^{2p}$, excluded by the primitive equation, including at three. The class number of $\mathbf Q(\sqrt6)$ is one by the Minkowski bound $\sqrt{24}/2$ and the principal ideal of norm two generated by $2+\theta$. Its unit group is $\{\pm(5+2\theta)^k\}$: norm minus one is impossible modulo three, and $5+2\theta$ is the smallest unit exceeding one under the first embedding (check the coefficient of $\theta$ equal to one; larger positive coefficients start at two). Thus
$$
             \beta=(2+\theta)(5+2\theta)^k\gamma^{4p},\qquad
             (-1)^k=e .
$$
Here $\beta>0>\bar\beta$ since its norm is negative and $\beta-\bar\beta>0$. This fixes the unit sign. Modulo the prime over three the equality gives $z=(-1)^k$ in $\mathbf F_3$. As $(2+\theta)/(-2+\theta)=5+2\theta$, the squareclass of $\beta$ is that of $2e+\theta$. The two roots $2\beta,2\bar\beta$ therefore match those of $(E_*')^{(e)}$ in the same convention, and their ordered difference has ratio $3^{(j-1)/2}X^{2p}$, also a rational square.

In both cases label the roots so that zero is matched and so that the three ordered differences are in the same squareclasses. These identities give the **same fourth-division representation in corresponding bases on $G_J$**. To see the marked assertion, write the roots as $x_1,x_2,x_3$. A half of $(x_i,0)$ is obtained using square roots of $x_i-x_k$ for $k\ne i$; changing one radical sign translates that half by a two-point identified by its root label. This follows either from the chord group law or the usual halving formula with $x$-coordinate $x_i+\sqrt{x_i-x_j}\sqrt{x_i-x_k}$. Fix one $i=\sqrt{-1}$ for opposite ordered differences. The ratios of the three paired radicals may be taken from $J^\times$, so every element of $G_J$ changes the same signs for the two curves. Apply this to halves of the first two labelled two-points. These form bases modulo four and the sign actions just described identify their actual matrices, including the action on $i$. This avoids the ambiguity between conjugation and transposition that would remain if one used only the unordered fields or characteristic polynomials.

### A fixed correction character over the original quadratic field

Take $(A,A_0,J,J',Z)=(E,E_*^{(e)},\mathbf Q(\sqrt{-2}),\mathbf Q(\sqrt6),Y)$ or $(E',(E_*')^{(e)},\mathbf Q(\sqrt6),\mathbf Q(\sqrt{-2}),X)$. Let $s=\operatorname{sf}(Z)$. We recall the trace formula from the [modulo-sixteen calculation](../notes/2026-12-08-the-two-squarefree-pole-factors-detected-by-traces-modulo-sixteen.md). In a frame with $(0,0)$ as first two-point there is a fixed-list representation $U:G_{\mathbf Q}\longrightarrow{\rm GL}_2(\mathbf Z/8)$ unramified outside six, obtained from $\rho_{A,8}$ by the central correction $(1+4e_{12})^{e_s}$, where $e_s$ is the additive quadratic character of $\sqrt s$. For $h\in G_J$ write $\eta=e_{J'}$ in additive notation. Then
$$
 \operatorname{tr}\rho_{A,16}(h)=t(h)+8\eta(h)e_s(h),\quad
 t(h)=1+\chi_{16}(h)-4\det\big((U(h)-I)/2\big)\pmod {16}.          \tag{2}
$$
All possible bases and their comparison maps at this finite level add only finitely many choices. In particular the choices of square roots above do not create an unbounded family of reference representations.

Use the marked identification on $G_J$ to put
$$
 m=(U-I)/2\bmod2=(\rho_{A_0}-I)/2\bmod2,\qquad
 B=(U-\rho_{A_0,8})/4\bmod2 .
$$
Both are additive matrix functions on $G_J$ because both residual matrices are the identity there and the matrices agree modulo four. The determinants modulo eight coincide, so $B$ is traceless. Expanding the determinant of the two matrices $(U-I)/2$ and $(\rho_{A_0,8}-I)/2$ modulo four shows that
$$
             (t-\operatorname{tr}\rho_{A_0})/8
                      =\operatorname{tr}(\operatorname{adj}(m)B)=L
                   \quad\text{in }\mathbf F_2.                     \tag{3}
$$
The fixed function $L$ is a polynomial of degree at most two in additive characters.

For all sufficiently large $p$ one must have $L=0$ on $\ker\eta\subset G_J$. Indeed a failure for a fixed pair is seen at a fixed unramified rational prime splitting in both quadratic fields, by Chebotarev; a conjugate of the witnessing Frobenius has the same trace discrepancy. Once $p$ is sufficiently large that prime is good for $A$ (all bad primes outside six are at least $2p-1$) and residual equality plus Hasse gives equality of the integral traces. This contradicts (2)–(3). There are only finitely many fixed pairs.

On the elementary abelian image of the combined additive character map, take coordinates with first coordinate $\eta$. This is nonzero since $J'\ne J$. The reduced polynomial representing $L$ vanishes on $\eta=0$. Every monomial is consequently divisible by $\eta$, and $L=\eta(c+\beta_0)$ for a linear function $\beta_0$. Replacing a possible constant $c$ by $c\eta$ gives $L=\eta\beta$ with $\beta$ additive. Thus for one of finitely many fixed quadratic characters $\beta$ of $G_J$ unramified outside six,
$$
        \operatorname{tr}\rho_{A,16}-\operatorname{tr}\rho_{A_0,16}
                    =8\eta(e_s+\beta)\quad\text{on }G_J.           \tag{4}
$$
Here an additive character is allowed to be zero.

### A two-factor ideal sum over each field

We give the estimate because the real quadratic field and a possible bad prime of $A$ matter. If $s=1$ along an infinite sequence of original $p$, the fixed squarefree-parameter finiteness in the [trace calculation](../notes/2026-12-08-the-two-squarefree-pole-factors-detected-by-traces-modulo-sixteen.md) is contradicted. Therefore $s>1$ for all sufficiently large $p$, and $s\ge 2p-1$ by the original Tate congruence. In multiplicative notation put
$$
 \eta_J=(-1)^\eta,\qquad \lambda=(-1)^\beta(\chi_s\circ N_{J/\mathbf Q}).
$$
The conductor norms of $\lambda,\eta_J\lambda$ are $\asymp s^2$: outside six each prime of $J$ above $s$ has conductor exponent one. This uses the residue norm at an inert rational prime and the quadratic character on both factors at a split prime. The bounded factors and the real signs belong to a fixed finite list.

Remove Euler factors above $6ps$, denoting this by a star. Compare
$$
  L_+=\zeta_J^* L^*(\eta_J\lambda),\qquad
  L_-=L^*(\eta_J)L^*(\lambda).
$$
Their local power-sum traces differ precisely on $\eta_J=\lambda=-1$ at odd powers. Any prime ideal of this type has rational prime norm $q$ since $\eta_J$ comes from a rational quadratic field and is trivial on the square norm of an inert prime. In particular $q$ splits in $J$, is inert in $J'$, and is inert in $M$. Formula (4) at a prime of good reduction gives a nonzero integral trace difference that is $8\bmod16$ and divisible by $p$, so $q\ge4p^2$. If $q$ is bad, the only general rational condition needed is $q=-1\bmod p$.

For clarity the short-sum estimates used here are the fixed-lattice estimates of [the Eisenstein ideal-sum calculation, §§2–3](../notes/2026-12-07-short-eisenstein-ideal-sums-and-the-fourth-power-conductor-product-of-every-noncube.md), applied to squarefree quadratic characters of conductor norm $\asymp s^2$. For any fixed $\delta>0$, put $Y_0=s^{1/2+\delta}$. For either varying character all partial ideal sums up to $y\ge Y_0$ are $O_\delta(y s^{-c_\delta})$ for some $c_\delta>0$; the truncated value at one differs from its infinite series by $O_\delta(s^{-c'_\delta})$. Both estimates hold after deletion of the indicated Euler factors, with a possibly smaller exponent. Here are details of the geometry and uniformity:
 
* For $\mathbf Q(\sqrt{-2})$ the norm region is a fixed ellipse dilated by $\sqrt y$. For $\mathbf Q(\sqrt6)$ take generators in the two sign sectors up to overall sign, and a half-open fundamental interval for the ratio of the absolute real embeddings under multiplication by the totally positive unit $5+2\sqrt6$. Each norm region is then $\sqrt y$ times a bounded planar domain with piecewise Lipschitz boundary. In particular both embedding sizes are $O(\sqrt y)$. The signs of a fixed Hecke character are fixed on each sector. Congruence classes modulo a fixed multiple of six handle the finite fixed characters. Edges shared by sectors are assigned only once.
* Both fields have class number one. Balanced generators of fixed principal ideals act by linear maps of distortion bounded independently of the ideal (choose a unit translate in the real case). This includes the short shift multipliers of norm $O(U)$. Lattice point counts in the dilation have error $O(1+\sqrt y)$, and a translation by a lattice vector of length $w\le\sqrt y$ changes $O((1+w)\sqrt y+w^2)$ lattice points. These replace the disk bounds in the averaging argument. In the multiplicative energy comparison, whenever two products are congruent and their difference has norm smaller in absolute value than the norm of the modulus ideal, they are exactly equal. Divisor counts are ideal divisor counts; fixing the balanced representative of each generator adds at most a bounded number of unit choices in a product of two such regions. The other embedding or the absolute norm may be small; the bounds here only require upper bounds for both embedding sizes.
* The complete moment for the rational shifts is unchanged. At a singleton shift the quadratic character has a simple zero or pole, so Weil's bound applies. At every split prime there are two nontrivial residue characters and at an inert prime one character over the quadratic residue field. A bad rational prime therefore costs at most that rational prime beyond the generic square-root contribution, as in the squarefree divisor allocation of the cited calculation. With $Q=s^2,V=Q^{1/(2r)}$ and $U$ limited by both the boundary criterion and $yU<cQ$, its proof gives the saving at $y>Q^{1/4}s^\delta$ on these domains. At $y$ above a fixed large power of $s$ tile by congruence parallelograms of size $O(s)$: the full varying character sums vanish and the boundary error is $O(s\sqrt y+s^2)$ with bounded fixed factors. This supplies the summable tail at one. Deleting the primes above $p$ costs at most four divisor terms with squared norm up to $p^2$ in their shift (or delete each such Euler factor once). Large deletion divisors contribute $s^{o(1)} y/D$ per divisor to an ideal sum and small ones use the same saving, starting the undeleted estimate with a smaller $\delta$. At $6,s$ use the original zero extension and fixed residue classes. The same deletion argument for the fixed terms costs $s^{o(1)}$ from their squarefree ideal divisor counts.

Put $X_0=s^{1/2+3\delta}$. The fixed coefficients of $\zeta_J^*$ have sum $\rho y+O(s^{o(1)}(1+\sqrt y))$ for $y\ge1$, with $\rho\gg_\delta s^{-\delta}$ and in fact $\rho\gg_\epsilon s^{-\epsilon}$ for every $\epsilon>0$; the coefficients of $L^*(\eta_J)$ have just the error term. Use the hyperbola with the varying variable cut at $Y_0$. The small-variable fixed error is $O(s^{o(1)}(\sqrt{X_0Y_0}+Y_0))$. For the larger variable, fix the small complementary ideal and apply the varying short bound at the two endpoints. The total is $O(s^{-c}X_0\log(2X_0))$. On the positive side the main term is $\rho X_0 L^*(1,\eta_J\lambda)$ up to the truncated-tail error already bounded. The quadratic residue bound for this fixed base field gives $L^*(1,\eta_J\lambda)\gg_\epsilon s^{-\epsilon}$, ineffectively, by Brauer–Siegel on the quadratic extension of the fixed field (or Hecke–Siegel); the deleted factors lose $s^{o(1)}$. These extensions are normal over $\mathbf Q$: the product $\eta\beta$ in (3) and $\eta$ are invariant under rational conjugation on $G_J$. Thus $\beta^g-\beta$ vanishes on the coset $\eta=1$, which generates $G_J$, proving invariance. Consequently the main term exceeds $X_0s^{-\epsilon}$ for arbitrarily small fixed $\epsilon$ and sufficiently large $s$.

If $X_0<4p^2$ then the coefficient sums can differ only on ideals divisible by a prime above a bad rational prime $q\equiv-1\bmod p$. The two products have coefficients bounded by the ideal divisor function. The number of ideals in such a multiple of a fixed prime ideal is $O(X_0/q)$ uniformly, since the fixed-field ideal count is $O(y)$ for $y\ge1$. The rational primes in this progression, even counted among **all integers** in the progression, satisfy
$$
  \sum_{q\le X_0,\ q=-1\ (p)}q^{-1}\ll \frac{1+\log(2X_0)}p .
$$
The resulting difference is $O_\epsilon(X_0^{1+\epsilon}(1+\log(2X_0))/p)$. To prove (1), suppose $s\le p^{4-\epsilon_0}$ with $\epsilon_0>0$ fixed. Choose $\delta>0$ small enough that $X_0<4p^2$ with a fixed power margin. All the power-saving errors above, including the progression error, are then smaller than the main term, using Brauer–Siegel with a sufficiently small positive exponent. This is impossible for sufficiently large $p$. The finitely many smaller $p$ can be included in (1) by decreasing the constants. Multiplying the two disjoint squarefree factors proves the assertion for $b$.

Finally for $3\mid N$ the [tripling identities and the second-block estimate](../notes/2026-12-08-the-two-pole-products-in-the-tripling-at-an-original-half.md) give the genuine first-block scaled denominator $b_0^p$ at $r=N/3$. The [fixed-point factorization](../notes/2026-12-08-two-prime-divisors-and-the-prime-index-of-an-original-rational-half.md) applies at that index: $r$ is odd, $3\nmid r$, and $r\notin\{\pm1,\pm2,\pm3\}$ as explained in the [preceding two-block theorem](../notes/2026-12-08-a-quadratic-hecke-character-for-each-of-the-two-pole-factors-of-an-original-half.md). Its two factors are both bigger than one, and each actual prime is still a pole of the original $b$ with the same Tate sign. The proof above needs only that signature equation and the original pole congruences. It therefore gives $\operatorname{sf}(b_0)\gg_\epsilon p^{8-\epsilon}$. Use $\operatorname{sf}(b_1)\gg_\epsilon p^{8-\epsilon}$ and $b_0\ll\max(a,b)^{1/9}\exp(O(1)/p)$ from tripling, allowing a smaller $\epsilon$ at intermediate steps, to obtain the stated exponents $16$ and $72$.


## III. 固定导子768的完整谱与明确模型

本段重新给出本次所需的固定辅助计算，未扩展原异常p扫描。使用Cremona模型作为标签，以下八条方程的 $a_5$ 依次为
$$
              (0,-2,0,2,0,2,0,-2).
$$
这与按LMFDB字母排列的列表顺序不同，因此直接按方程匹配，不能混用字母。

八模型均有 $v_2(\Delta)=9,\ v_2(c_4)=5$，其判别式依次为
$$
 (4608,-4608,4608,1536,-41472,1536,-41472,-4608).
$$
这些数的素支撑只有2、3。把 $x$ 换为 $x+1$ 后，全部模型满足
$v_2(a_2)\ge1,\ v_2(a_4)=1,\ v_2(a_6)\ge2$，且 $v_2(b_8)=2$（允许 $a_6=0$）。Tate算法给型III；因 $v_2\Delta=9<12$ 模型极小，Ogg公式给 $f_2=9+1-2=8$。在3处 $c_4$ 为单位而判别式估值分别为2、2、2、1、4、1、4、2，故全为乘性、$f_3=1$。所以它们确为导子768的八个有理系统，而非仅仅在一组小素处有预设迹的模型。代码中的十个固定好素迹向量证明八系统不同。

令 $\omega^2+\omega+1=0$，取定四元数阶
$\mathcal O=\mathbf Z[\omega]+\mathbf Z[\omega]j$，
$j^2=-1,\ j\alpha=\bar\alpha j$。其范数为
$N(\alpha+\beta j)=N\alpha+N\beta$，约化判别式为3，故为该判别式代数的极大阶。它的理想类数为一：分别把两个复坐标取到最近的爱森斯坦整数，范数距离至多 $1/3+1/3<1$，给出范数欧几里得除法。范数一单位恰十二个。

对 $2^e$ 的Eichler层，代码在
$\mathcal O^\times\backslash\mathbf P^1(\mathbf Z/2^e)$
上构造范数q的Brandt算子。范数q元素模左单位有q+1类；代码逐个认证这个数和十二单位。Jacquet–Langlands识别其去常数部分与层 $3\cdot2^e$ 的3-new权二空间。一个在2处最小指数为j的系统，在指数e的旧空间出现 $e-j+1$ 次，所以若 $P_e(T)$ 为全部Brandt特征多项式，
$$
                   P_8(T)P_6(T)/P_7(T)^2
$$
恰为层768完整新空间的特征多项式，常数部分也抵消。商的次数为16。减去上述八个真实有理系统后，$T_5$ 的余多项式为
$$
       T^8-40T^6+592T^4-3840T^2+9216
                     =(T^2-8)^2(T^2-12)^2.
$$
在 $T=-2$ 取值为 $2^{10}$，故对任何 $p>37$ 不能给原 $a_5=-2$ 的剩余系统。剩下的两个模型正是 $E_*^{(-1)}$ 与 $E_*$ 的平移，3处的真实乘性号再唯一选定 $e$。

以下是从已执行旧证书提取的完整768计算；root对提取后的脚本也实际运行，输出逐字与上式一致。计算采用BigInt特征多项式，所有除法均检验余数为零。

```javascript
const rows = [[768,"a",[0,-1,0,-23,51]],[768,"b",[0,-1,0,1,3]],[768,"c",[0,1,0,-23,-51]],[768,"d",[0,1,0,-7,5]],[768,"e",[0,-1,0,-3,-9]],[768,"f",[0,-1,0,-7,-5]],[768,"g",[0,1,0,-3,9]],[768,"h",[0,1,0,1,-3]]];
const mod = (x,n) => ((x % n) + n) % n;
function inverse(x,n) {
  for (let k = 1; k < n; k++) if (mod(x*k,n) === 1) return k;
  throw Error("nonunit");
}
function symbols(q) {
  const v = Array(q).fill(-1);
  v[0] = 0;
  for (let x = 1; x < q; x++) v[mod(x*x,q)] = 1;
  return v;
}
function trace(curve,q) {
  const [a1,a2,a3,a4,a6] = curve, chi = symbols(q);
  let total = 0;
  for (let x = 0; x < q; x++) {
    const disc = (a1*x+a3)**2 + 4*(x**3+a2*x*x+a4*x+a6);
    total -= chi[mod(disc,q)];
  }
  return total;
}

const signaturePrimes=[5,7,11,13,17,19,23,29,31,37];
if(new Set(rows.map(x=>signaturePrimes.map(q=>trace(x[2],q)).join(','))).size!==8) throw Error('rational systems not distinct');
console.log('rational a5',rows.map(x=>[x[1],trace(x[2],5)]));
function brandt(n,q) {
  const residue = x => mod(x,n);
  function product(a,b) {
    return [a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],
            a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]].map(residue);
  }
  const norm = (a,b) => a*a-a*b+b*b;
  const eisenstein = (a,b) => [a,-b,b,a-b].map(residue);
  let beta;
  for (let a=0; a<n && !beta; a++) for (let b=0; b<n && !beta; b++)
    if (residue(norm(a,b))===n-1) beta = [a,b];
  const j = product(eisenstein(...beta),[1,-1,0,-1]);
  function elements(m) {
    const found=[], bound=2*Math.floor(Math.sqrt(m))+2;
    for (let a=-bound;a<=bound;a++) for (let b=-bound;b<=bound;b++)
      for (let c=-bound;c<=bound;c++) for (let d=-bound;d<=bound;d++) {
        if (norm(a,b)+norm(c,d)!==m) continue;
        const x=eisenstein(a,b), yj=product(eisenstein(c,d),j);
        found.push(x.map((v,i)=>residue(v+yj[i])));
      }
    return found;
  }
  const units=elements(1), seen=new Set(), reps=[];
  for (const a of elements(q)) {
    if (seen.has(a.join())) continue;
    reps.push(a);
    for (const u of units) seen.add(product(u,a).join());
  }
  if (units.length!==12 || reps.length!==q+1) throw Error("Hecke cosets");
  function action(m,t) {
    const x=t<n?t:1, y=t<n?1:2*(t-n);
    const u=residue(m[0]*x+m[1]*y), v=residue(m[2]*x+m[3]*y);
    return v%2 ? residue(u*inverse(v,n)) : n+residue(v*inverse(u,n))/2;
  }
  const orbit=Array(3*n/2).fill(-1), points=[];
  for (let t=0;t<orbit.length;t++) {
    if (orbit[t]>=0) continue;
    const k=points.length;
    points.push(t);
    for (const u of units) orbit[action(u,t)] = k;
  }
  return points.map(t=>reps.map(a=>orbit[action(a,t)]));
}
function charpoly(adj) {
  const n=adj.length, coeff=[1n];
  let matrix=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(i===j)));
  for (let k=1;k<=n;k++) {
    const next=adj.map(row=>Array.from({length:n},(_,j)=>
      row.reduce((s,i)=>s+matrix[i][j],0n)));
    const tr=next.reduce((s,row,i)=>s+row[i],0n);
    if (tr%BigInt(k)) throw Error("trace denominator");
    const c=-tr/BigInt(k);
    coeff.push(c);
    for (let i=0;i<n;i++) next[i][i]+=c;
    matrix=next;
  }
  return coeff;
}
function multiply(a,b) {
  const c=Array(a.length+b.length-1).fill(0n);
  for (let i=0;i<a.length;i++) for (let j=0;j<b.length;j++) c[i+j]+=a[i]*b[j];
  return c;
}
function divide(a,b) {
  const rem=a.slice(), c=[];
  for (let i=0;i<=a.length-b.length;i++) {
    const value=rem[i]; c.push(value);
    for (let j=0;j<b.length;j++) rem[i+j]-=value*b[j];
  }
  if (rem.some(v=>v!==0n)) throw Error("polynomial remainder");
  return c;
}
for (const q of [5,7]) {
  const polys=[64,128,256].map(n=>charpoly(brandt(n,q)));
  let poly=divide(multiply(polys[0],polys[2]),multiply(polys[1],polys[1]));
  for (const [n,label,curve] of rows) if (n===768)
    poly=divide(poly,[1n,-BigInt(trace(curve,q))]);
  const factor=multiply([1n,0n,-8n],[1n,0n,-12n]);
  if (poly.join()!==multiply(factor,factor).join()) throw Error("new quotient");
  console.log("residual",q,poly.join(","));
}
```


实际输出：

```text
rational a5 [["a",0],["b",-2],["c",0],["d",2],["e",0],["f",2],["g",0],["h",-2]]
residual 5 1,0,-40,0,592,0,-3840,0,9216
residual 7 1,0,-40,0,592,0,-3840,0,9216
```


上述谱空间识别与旧空间重数亦见[原固定辅助谱证书](../notes/2026-12-07-the-fourth-power-contact-at-either-end-of-the-square-c4-parameter.md)。本页重新列方程、导子算法数据、矩阵构造及精确余多项式，因此不以数据库字母或浮点近似作排除依据。

五同源也可独立核验：对 $\tau=\zeta_{16}-\zeta_{16}^{-1}$ 有
$\sigma_3\tau=(1+\sqrt2)\tau$、$\sigma_9\tau=-\tau$、$\sigma_7\tau=\tau$。
弦切倍点公式给 $2P=-\sigma_3P$，故 $4P=\sigma_9P=-P$；
非零点 $P=(\tau^2,2\tau)$ 的阶正好为5。$\sigma_3,\sigma_7$ 生成
$\operatorname{Gal}(\mathbf Q(\zeta_{16})/\mathbf Q)$，其作用分别为3与1，
得到正文四对剩余类的 $c(q)$。行列式为模5圆分特征，故另一特征值为
$q/c(q)$；这证明迹公式，而不仅给一个可能的五同源核。

## IV. 两固定二次域的短和估计：模数、边界与全部误差

本段把第二部分调用的短和输入写到可逐项核验的程度。$J$ 为
$\mathbf Q(\sqrt{-2})$ 或 $\mathbf Q(\sqrt6)$，均类数一。$s>1$ 是原某一块的平方自由部分，素于6，且 $2p-1\le s$。变化角色为正文 $\lambda$ 或 $\eta_J\lambda$；在每个 $q\mid s$ 上，它在所有剩余域分量均非平、导子指数一，有限模可取 $m_0s\mathcal O_J$，其中 $m_0$ 只来自一个固定有限列表。记 $Q=s^2$。这里不假设一个未证明的通用数域Burgess定理。

**完整矩。** 先按固定模 $m_0$ 及实符号分段，剩下的 $\psi$ 是模 $s\mathcal O_J$ 的变化乘法角色。对固定整数 $r\ge2$、$\gamma>0$，
$$
 \sum_{x\bmod s\mathcal O_J}
       \left|\sum_{v=1}^V\psi(x+m_0v)\right|^{2r}
 \ll_{r,\gamma}Q^\gamma\bigl(QV^r+sV^{2r}\bigr).                 \tag{C}
$$
展开2r个移位。每个值均重复的元组只有 $O_r(V^r)$。否则选一个只出现一次的 $v_i$，置
$\Delta_i=\prod_{j\ne i}(v_i-v_j)\ne0$。在 $q\nmid\Delta_i$ 处有一个简单零或极，因此有限域Weil界对split的两域分别给平方根，或对inert的一个二次剩余域给平方根；两种情形均为 $O_r(q)$。坏q平凡界 $q^2$，所以CRT后的每项至多
$C_r^{\omega(s)}s(s,\Delta_i)$。展开平方自由除数d，并把每个 $q\mid d$ 分配给某个差 $v_i-v_j$。所得互素 $d_j$ 的积为d。固定 $v_i$ 后，因为 $v_j\ne v_i$，每个条件的选择数至多 $2V/d_j$，$d_j\ge V$ 时没有非零差的解；不存在被忽略的“加一”边界项。乘积计数消去d的权，再用有效除数界即得(C)。

**固定域的几何。** 虚域使用范数椭圆；实域按两个范数符号选生成元，模去整体负号和单位 $5+2\sqrt6$，令两个实嵌入绝对值的比处于一个固定基本区间。所得区域为 $\sqrt y$ 倍的有限个有界分片Lipschitz区域，两个嵌入都为 $O(\sqrt y)$。基本区间共边只算一次。固定理想的平衡生成元给有界形变的格，不出现随理想增长的单位失真。区域有 $O(y)$ 个非零格点；平移长度w改变至多
$$
             O((1+w)\sqrt y+w^2)
$$
个格点。两平衡区域的乘积仍在一个固定更宽的比值区间，因此按理想因子计数时每个单位轨只多一个绝对有界因子。

**平均与能量。** 给定 $\delta>0$，取小的 $\kappa=\delta/100$，固定充分大的r，令 $V=\lceil s^{1/r}\rceil$。在
$s^{1/2+\delta}\le y<s^{1+\kappa}$ 时取
$$
 A=\min\left\{\frac{y}{C_0V^2s^{2\kappa}},
                   \frac{s^2}{C_0y}\right\}
$$
并对素于s、范数不超过A的平衡生成元u平均，再对 $1\le v\le V$ 平移 $m_0uv$。$C_0$ 固定足够大，保证边界误差 $O(ys^{-\kappa})$，且
$yA\ge s^{1+3\kappa}$。Möbius计数给可用u数 $\gg A s^{-o(1)}$。

记 $I(x)$ 为原区域中的 $(\alpha,u)$ 满足 $\alpha/u=x\bmod s\mathcal O_J$ 的数目。两个嵌入上
$|\alpha u'-\alpha'u|\ll\sqrt{yA}$，故其绝对范数小于 $s^2$；若它在 $s\mathcal O_J$ 中，只能为零。这对实域也成立：一个非零该理想元素的绝对范数至少 $s^2$，不要求两个嵌入下界相同。按实际乘积 $\alpha u'$ 和理想除数分组得
$$
 \sum I\ll yA,\qquad \sum I^2\ll yA\,s^{o(1)}.
$$
代入(C)的Hölder平均并除以 $y\,\#\{u\}V$，相对误差不超过
$$
 O(s^{-\kappa})+
 s^{o(1)}\left(\frac{s+s^2/V^r}{yA}\right)^{1/(2r)}
       \ll_\delta s^{-c_\delta}.
$$
固定r后再选足够小的除数估计指数，$c_\delta>0$ 有效。对
$y\ge s^{1+\kappa}$ 单取u=1，残类内格点数 $O(1+y/Q)$，同一式改为
$(s+s^2/V^r)(1/y+1/Q)$，仍给幂节省。用到 $y=s^8$ 足够。更大y按完整同余平行四边形铺区域，其内部角色和为零，边界给
$$
                    O(s\sqrt y+s^2).
$$
部分求和因而有可求和的无穷尾；不能把一个恒定的相对节省直接积分到无穷。

**共同删素。** 删掉6ps上方的Euler因子。其平方自由理想除数数目是 $s^{o(1)}$，因为 $p\le s$。小删除除数使用上述较小 $\delta$ 版，大除数用固定域理想数 $O(y/D)$，合计仍节省一个正幂。在字符本模上的零延拓、固定模上的分段和实无限符号已包含。遂对两变化角色有
$$
 S_\nu(y)\ll_\delta y s^{-c_\delta}\quad
       (y\ge s^{1/2+\delta}),\qquad
 L^*(1,\nu)-\sum_{N\mathfrak a\le s^{1/2+\delta}}
       \frac{\nu(\mathfrak a)}{N\mathfrak a}
       \ll_\delta s^{-c'_\delta}.
$$
固定zeta系数的余项为 $s^{o(1)}O(1+\sqrt y)$，固定非平 $\eta_J$ 只有该余项。这给正文的双卷积主项及误差。

**主项与坏素。** 正文的 $\beta$ 在有理共轭下不变，故变化二次扩张在 $\mathbf Q$ 上正规、次数至多四，判别式随s至多为固定幂且确实趋于无穷。固定次数的经典Brauer–Siegel定理适用，给所需任意小幂、可能无效的 $L^*(1,\eta_J\lambda)$ 下界；也可分解成二次或四次Dirichlet L值使用Siegel界。固定删除因子的损失是 $s^{o(1)}$。

取 $X_0=s^{1/2+3\delta}$。如果 $X_0<4p^2$，好约化检测素已被模16的非零迹差排除；坏检测素必须是真原极点且 $q\equiv-1\bmod p$。按真实坏素的并集计数，
$$
 |S_+(X_0)-S_-(X_0)|
 \ll_\epsilon \frac{X_0^{1+\epsilon}(1+\log(2X_0))}{p}.
$$
这里无需声称坏约化处有Hasse迹差，也无需保证最小检测素为好素。假定
$s\le p^{4-\epsilon_0}$，先固定充分小 $\delta$ 使
$(4-\epsilon_0)(1/2+3\delta)<2$，再把Siegel下界和除数估计中的正指数取到小于上述所有节省。此并集界与双卷积的非零主项矛盾，证明(A)的每一块。有限小p与固定s的情况按第一部分的有限性吸收。

## V. 三倍指标、范围及依赖

(B)使用的是[已正式的真实三倍分母块及式(2)](R2117-the-tripling-pole-products-and-three-original-quadratic-twists.md)。这里 $3\mid N$ 自动给 $3\nmid r=N/3$，不是另加条件：对奇数n，固定点G的三进分母满足 $v_3(B_n)=v_3(n)$；原缩放分母素于3使 $v_3(B_N)\le1$，故 $9\nmid N$。在真实r上两因子均>1，应用(A)给 $\operatorname{sf}(b_0)\gg p^{8-\epsilon}$；与已付的 $\operatorname{sf}(b_1)\gg p^{8-\epsilon}$ 相乘，再用
$b_0\le\max(a,b)^{1/9}\exp(O(1)/p)$，得16与72。

半点的存在仍要由原类群或matched Selmer的已证蕴涵强制；本页不把必要半点条件当成所有原输入的无条件存在。$N$ 不被3整除时只用(A)，不可套(B)。任大平方自由块、相容的原p/3双高估值及多个靶同时正秩均可继续存在。本页未证明绝对异常素界。

主要原文：[Bennett–Skinner §§2–3](https://doi.org/10.4153/CJM-2004-002-2)、[Darmon–Granville 定理2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf)；实际固定点因子和三倍分母的完整既有推导见本页第一、二部分的准确链接。短和(C)的有限域输入为[Weil，On some exponential sums](https://doi.org/10.1073/pnas.34.5.204)，其平方自由分配与数域几何已在本页全部展开。
