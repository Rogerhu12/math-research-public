# R3534 — One cuspidal Hecke difference at every two-power level and four reciprocities of the same weight-one autocorrelations

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-cuspidal-hecke-difference-at-every-two-power-level-and-four-reciprocities-of-the-same-weight-one-autocorrelations.md)。以下保留全部证明正文。

# One cuspidal Hecke difference at every two-power level and four reciprocities of the same weight-one autocorrelations

Retain $k$ at level $32$, $\chi=(\cdot/41)$, $\eta=\chi_{-8}$, $L=41q$ and a nontrivial complex character $\psi$ of an odd $p$-power quotient of $\mathbf F_q^\times$, with $q>41$, $p>3$. Put $\xi=\chi\psi$, and write $D/(2K)$ as $C$ in the normalization of the [two old traces](../notes/2026-12-14-the-two-old-traces-of-the-complete-bernoulli-and-eisenstein-intersection-and-its-single-fricke-sign-at-every-angular-depth.md). These characters are even except for $\eta$. A bar on a holomorphic form below means conjugation of its coefficients. Write $E_{\alpha,\beta}$ for the weight-one divisor series with first coefficient $1$ and its full constant term.

For $b\ge3$ put $n=b+3$ and use unnormalized traces at the two indicated primes to define a pure $2$-power-level form
$$
 C_b=\operatorname{Tr}_{41q}
     \left(E_{1,\eta\xi}(2^b z)E_{\eta,\xi^{-1}}(z)\right)
      \quad\text{at level }2^n .
$$
Then
$$
       A_b=(T_3-4)C_b\in S_2(2^n),\qquad J_b=A_b\otimes\eta .       \tag{1}
$$
The twist here acts on the full Fourier expansion. For odd $t$, a single Fricke transform gives the exact levels of the cusp forms occurring in $J_b$:
$$
  a_{2^{n-m}t}(J_b|W_{2^n})=-2^{n-m}a_t(J_{b,m}),\qquad
  J_b=\sum_{m=5}^n J_{b,m},\quad J_{b,m}\in S_2^{\rm new}(2^m).
                                                                    \tag{2}
$$
In particular, at the original marked component,
$$
 a_{2^{b-3}t}(J_b|W_{2^n})=2\,C\,\eta(t)a_t(k).                    \tag{3}
$$
The factor $2$ is a unit at every study prime. The use of $T_3-4$ in (1) takes account of actual nonzero cusp constants that can arise once the dilation exceeds four.

A second identity gives four exact arrangements of the same positive-index coefficients at the original small level. For $T\subseteq P=\{41,q\}$ write $d_T=\prod_{\ell\in T}\ell$, $\xi_{41}=\chi$, $\xi_q=\psi$, $\xi_T=\prod_{\ell\in T}\xi_\ell$, $z_T=\xi_{T^c}(2)$. Define
$$
 B_T=E_{\eta\xi_T^{-1},\,\xi_{T^c}},\qquad
 c_T(r)=a_r\big(B_T(z)\,\overline{B_T}(4z+1/2)\big).
$$
For all $V\subseteq P$ one has
$$
            C=\sum_{T\subseteq P} z_T^{-2}\,
                         c_T(d_{T^c\triangle V}).                  \tag{4}
$$
Each product uses one weight-one series and its own coefficient conjugate, with a specified half-translation. All constant terms are retained. Every primitive positive solution at the largest index occurs identically in each of the four sums. This permits a direct check of the rank of the equations on the unknown primitive part.

## The cusp correction

At level $2^nL$ the two weight-one cusp-constant support conditions are those used in the two-old-traces calculation. The first factor can contribute a constant at a cusp of denominator $c$ when $v_2(c)\ge b+3$ and $L\mid c$, or when $v_2(c)\le b$ and $(c,L)=1$. The second can contribute when $c$ is odd and $L\mid c$, or when $8\mid c$ and $(c,L)=1$. Thus the product has possible residues precisely in the range
$$
                3\le t=v_2(c)\le b,\qquad (c,L)=1 .
$$
Here only the support inclusion is needed. Unlike the dilation-four case, this range is nonempty. These two alternatives for a primitive weight-one series follow from Dasgupta–Kakde, Theorem 4.5(2). [Primary source](https://services.math.duke.edu/~dasgupta/papers/Eisenstein.pdf)

At the old cusp $a/2^t$ the lifts are indexed by $d\mid L$, with denominator $2^t d$. This follows from the cusp parameter modulo $\gcd(2^td,2^{n-t}L/d)$, whose odd part is $1$ since $L$ is squarefree. There is a single possible contributing lift, of denominator $c=2^t$. Its cusp width depends on $t$ alone. Write $\gamma_a=\left(\begin{smallmatrix}a&B\\c&d'\end{smallmatrix}\right)$ and similarly $\gamma_{a'}$ with lower right $d''$. For the first factor the argument after dilation has cusp $2^{b-t}a/1$, an integer. Its constant after slashing depends only on the power of $2$ in this change of denominator, since translation by an integer acts trivially. Explicitly, in an upper triangular times cusp decomposition the leading scalar is determined by $\gcd(2^b,c)$ and $2^b$; the residual upper translation has no effect on a constant.

For the second factor choose $s$ so that $cs+d''=d'\bmod L$. The matrix $\delta=\gamma_{a'}\left(\begin{smallmatrix}1&s\\0&1\end{smallmatrix}\right)\gamma_a^{-1}$ lies in $\Gamma_0(8L)$. Its lower right entry is $1\bmod L$ and $a/a'\bmod8$, since $8\mid c$. Thus changing the cusp numerator multiplies the constant by $\eta(a/a')$. This is well defined on the old cusp parameters because $\min(t,n-t)\ge3$. Residues of a trace differential are the sums of the residues at its lifts. This proves that at each supported $t$ the old residue of $C_b$ is a constant times $\eta(a)$.

The good-prime correspondence $T_3$ sends a cusp parameter to numerators multiplied by $3$ or $3^{-1}$ at its fixed denominator exponent, with total multiplicity $4$. This also follows from the four maps on rational cusps $a/c\mapsto3a/c$ and $a/c\mapsto(a+jc)/(3c)$ for $j=0,1,2$; reduction to the old denominator changes the label by $3$ or its inverse. The two have the same value under $\eta$, and $\eta(3)=1$. The push-pull on the residue divisor is therefore multiplication by $4$, proving (1). Even mere dependence on the numerator modulo $8$ would suffice for $T_3^2-16$ since $3^2=1\bmod8$. The exact character gives the single Hecke action in (1).

## Isolation by the power of two in the Fourier index

All cusp newforms of trivial character and pure power-of-two level have level at least $32$; this follows from the genus formula for $X_0(2^e)$, $e\le4$. Each such primitive form $h$ has zero coefficients at every even index since its $U_2$ eigenvalue is zero. Its normalized old lifts $2^j h(2^jz)$ at level $2^n$ are pairwise orthogonal. One can check this directly by the level traces: at each transition from $2^s$ to $2^{s+1}$ the trace of the last old vector toward the preceding first degeneracy is the adjoint of $U_2$ on the old newvector, and the end-to-end traces are zero. Equivalently the same conclusion follows by Rankin unfolding the Petersson product against the weight-zero Eisenstein series at infinity and taking its residue: the two Fourier expansions have disjoint supports in $v_2$ for distinct $j$. The norm squared of each normalized lift is the index $2^{n-m}$ times the norm squared at the primitive level $2^m$, by change of variables for the Petersson integral.

To determine the contributing systems, the kernel $E_{1,\eta\xi}(2^b z)$ unfolds at the single infinity cusp of level $2^nL$. Its support primes are exactly those of $\eta\xi$, just as at $b=2$. For any primitive $h$ at pure $2$-power level, unfolded against $h$ itself, the Dirichlet series at good primes is
$$
         L(h\otimes\eta,s)L(h\otimes\xi^{-1},s)/
                                L(\eta\xi^{-1},2s-1).
$$
The Euler adjustments at $2,41,q$ are regular at $s=1$: $a_{2r}(h)=0$, and at $41,q$ the second divisor variable is required to be prime to the respective prime. Removing these local factors preserves any zero of the first central value. The Dirichlet denominator is nonzero there. The factor in the primitive-coset unfolding, in the parameter convention of Dickson–Neururer (18), is common to the cusp tests. An old shift introduces just $\xi(2)^{-j}$ at the center, because $a_{2r}(E_{\eta,\xi^{-1}})=\xi(2)^{-1}a_r(E_{\eta,\xi^{-1}})$. The good Hecke difference multiplies the pairings by $a_3(h)-4$. In particular only systems with $L(h\otimes\eta,1)\ne0$ can occur in $A_b$. For unfolding and continuation see [Dickson–Neururer, §4 and Proposition 5.5](https://arxiv.org/pdf/1603.00774).

Twisting kills every strictly positive old shift. The primitive quadratic twist of an unshifted $h$ has level a power of $2$ dividing $\operatorname{lcm}(2^n,64)=2^n$. It also has level at least $32$, so again its $2$-Euler factor is trivial. Consequently the Fourier coefficient twist is the primitive form itself, with no remaining $2$-depletion term. This uses the classical twisting theorem, e.g. Shimura, *Introduction to the arithmetic theory of automorphic functions*, Proposition 3.64, and newform uniqueness. Thus $J_b$ is a sum of unshifted primitive forms $h\otimes\eta$ of exact levels $2^m$. A contributing twist has nonzero central value and hence positive root number. In weight two and trivial character this means Fricke eigenvalue $-1$. Viewing a primitive form $v$ of level $2^m$ at level $2^n$ now gives $v|W_{2^n}=-2^{n-m}v(2^{n-m}z)$. Its support at finite positive indices has $2$-valuation exactly $n-m$, proving (2).

For (3), the genus of $X_0(64)$ is $3$ and its oldspace from level $32$ has dimension two. The one normalized newform at $64$ is $k\otimes\eta$ (the congruent number curve of parameter $2$, with conductor $64$). Equivalently its level divides $64$; it cannot be the level-$32$ form since the twist changes the nonzero coefficient at $5$. Only $k$ can supply this primitive twist. With the unnormalized Petersson product, the pairing of $C_b$ with $k$ equals that at $b=2$. In fact the common infinity-coset Eisenstein family has the same scalar at its holomorphic value: its $m=0$ lattice row, its primitive common-divisor Dirichlet factor, and the character are unchanged when $E_{1,\eta\xi}(4z)$ is replaced by $E_{1,\eta\xi}(2^b z)$. The unfolded Dirichlet sum against $k$ is unchanged as well. Equivalently in the normalized lattice expression $8L/\tau(\overline{\eta\xi})$ is constant, and dilation simply replaces the level in the bottom-left entry of a primitive row. The $b=2$ double trace is $Ck$. At level $2^n$ the unshifted $k$ therefore has coefficient $C/2^{n-5}$ in the cuspidal projection. After $T_3-4$ multiply by $-4$ since $a_3(k)=0$. Inserting this in (2) with $m=6$ proves (3).

## The four arrangements and their common primitive part

For $U\subseteq P$ write $W_U=\prod_{\ell\in U}W_\ell$ at the original level $32L$. Let $F=E_{1,\eta\xi}(4z)E_{\eta,\xi^{-1}}(z)$. The first traces proved for the prime $q$ also hold for $41$ before tracing either prime. Indeed $a_{d_U r}(E_{\eta,\xi^{-1}})=\eta(d_U)a_r(E_{\eta,\xi^{-1}})$ for all $r$. Unfolding against $d_U k(d_Uz)$ instead of $k$ multiplies the critical pairing by $\eta(d_U)$. Therefore
$$
             \operatorname{Tr}_{41q}(W_U F)=\eta(d_U)\,Ck.          \tag{5}
$$
The calculation includes all four rational old test vectors and does not average out their signs.

For an individual $U$ let $A_U=E_{\xi_U^{-1},\,\eta\xi_{U^c}}=\overline{B_{U^c}}$. The primitive partial Fricke scalars in the two-old-traces formula give
$$
 W_U F=\eta(d_U)\xi_U(4)^{-1} A_U(4z)\overline{B_U}(z).
$$
At any odd positive index $r$, $a_r(B_U)=\eta(r)a_r(A_U)$ by twisting the two divisor variables. If $i+4j=r$ with $i$ odd then $\eta(i)=\eta(r)(-1)^j$. There is no $i=0$ solution; $j=0$ is included with its full constant. Consequently
$$
 a_r(W_U F)=\eta(d_Ur)\xi_U(4)^{-1}\,c_{U^c}(r).                  \tag{6}
$$
The coefficient of index one in (5) is the sum over $S\subseteq P$ of $a_{d_S}(W_{S\triangle U}F)$ by the two prime trace formulas. Applying (6) gives (4), since $\eta(d_S d_{S\triangle U})=\eta(d_U)$. At the all-switched row $B_P=E_{\eta\xi^{-1},1}$ has constant $L(0,\eta\xi^{-1})/2$. Its conjugate supplies the original Bernoulli term: $a_d(B_P)=1$ for every $d\mid L$. Thus that term is included identically in all four arrangements.

These identities hold for every nontrivial angular specialization of the finite group ring. They give the same native quadratic identity over $\mathbf Z/M$ for a cyclic quotient of order $M=p^a$, including the behavior at the trivial character, without applying a residual character projector. Indeed all four coefficient packets have integral group-ring definitions through their divisor sums and Bernoulli constants (using the unit indicator at $q$). If the difference of two such packets vanishes at every nontrivial character, it is an integral scalar multiple of $\sum_{g\in G}g$. The coefficients of degrees $0,1,2$ of its angular substitution are $M,\binom M2,\binom M3$, all zero modulo $M$ for $p>3$. The characteristic-zero assertions about $C_b,J_b$ above use the stated nontrivial primitive angular character.

Finally let $i+4j=L$ with $i,j>0$ and $\gcd(ij,L)=1$. Divisor-by-divisor,
$$
      a_i(B_U)=\xi_U(i)^{-1}a_i(B_\varnothing),\qquad
      a_j(\overline{B_U})=\xi_U(j)a_j(\overline{B_\varnothing}).
$$
Thus the normalized summand of $z_U^{-2}c_U(L)$ is
$$
 \xi(4)^{-1}\xi_U(4j/i)\,(-1)^j
                     a_i(B_\varnothing)a_j(\overline{B_\varnothing}).
$$
Here $4j/i=-1\bmod L$, and all $\xi_U$ are even. This expression is independent of $U$ **for each individual positive solution**. The same reasoning at index $q$ gives invariance under switching its $q$-label on all $q$-unit solutions. Consequently (4) supplies genuine relations among complete coefficients, but taking differences of its four rows removes the whole fully primitive contribution at index $41q$. Its value modulo the study prime does not follow from those differences.

## The uncorrected coefficient and the cost of increasing the dilation

Even before applying $T_3-4$, the one specific original coefficient can be computed by the four horizontal identities. Write $J^0=C_b\otimes\eta$. The twist commutes with the old traces at the odd primes (the twisting translations at $2$ commute with their adelic coset sums). Since $8\mid 2^b$, twisting the Fourier coefficients of the untraced product by $\eta$ passes through the first factor. Its second factor becomes $(1-V_2)E_{1,\eta\xi^{-1}}$. This equality also holds on the constants, since the difference kills its constant.

Before the odd traces, the $2^n$ Fricke transform of this twisted product is
$$
 -\xi(2)^{-b}\,E_{\eta,\xi}(z)
 \left(E_{\eta,\xi^{-1}}(2^b z)
           -\tfrac12\xi(2)E_{\eta,\xi^{-1}}(2^{b-1}z)\right).      \tag{7}
$$
Here is a direct normalization check. For $w=\left(\begin{smallmatrix}2^n A&B\\2^n L C'&2^n D'\end{smallmatrix}\right)$ of determinant $2^n$, the factor $E_{1,\eta\lambda}(2^s z)$ becomes $E_{\eta,\lambda}(2^{b-s}z)$ times
$$
  2^{n/2-s}\eta(-B)\overline{\lambda}(2^s A)/\tau(\eta).
$$
Indeed in its lattice series put $m'=2^{s+3}A m+C'v$ and $v'=LBm+2^{b-s}D'v$. This change has determinant one. Splitting the two coprime Gauss sums gives the displayed scalar in the first-coefficient-one normalization. Use $\lambda=\xi,s=b$ and $\lambda=\xi^{-1},s=0,1$. Their products give (7) since $\tau(\eta)^2=-8$.

For a set of odd switches $T$, each product $E_{\eta,\xi}(z)E_{\eta,\xi^{-1}}(2^s z)$ in (7) becomes
$\xi_T(2)^s B_T(z)\overline B_T(2^s z)$ by the same two-character lattice change as in the two-old-traces formula. At the index $2^{b-3}d_Tt$, with $t$ odd, remove $2^{b-3}$ from the first Fourier index using $a_{2r}(B_T)=z_T a_r(B_T)$. That first index cannot be zero since the second index is a multiple of $2^{b-1}$. The two terms reduce to dilations $8$ and $4$ with respective factors $-z_T^{-3}$ and $z_T^{-2}/2$. Finally
$$
  2z_T^{-1}\overline B_T(8z)-\overline B_T(4z)
                              =\overline B_T(4z+1/2).
$$
For positive coefficients this is just the same $2$-Euler recursion. A nonzero constant here requires $T=P$ and hence $z_T=1$, giving the equality on the constant as well. We obtain
$$
 a_{2^{b-3}t}(J^0|W_{2^n})
     =-\tfrac12\sum_T z_T^{-2}c_T(d_Tt)
     =-\tfrac12\eta(t)a_t(k)C.                                    \tag{8}
$$
The last step uses (5) at the odd index $t$ with $U=P$, followed by (6), so does not assume cuspidality of $C_b$. This also checks the sign and scale in (3) independently of the spectral extraction. Raising $b$ places every exact cuspidal conductor in its own $2$-adic valuation by (2). The original slot's required index grows as $2^{b-3}$, and its two remaining relative dilations after extracting this power are always $8$ and $4$. In particular (8) recovers one of the four existing horizontal arrangements. An arithmetic bound on the common primitive sum or on another surviving term is still needed for the infinitude assertion.
