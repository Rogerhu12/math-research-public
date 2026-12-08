# R2118 补充：两种真实正接触、同一个观察损失与全部原Cartan深度


## 已证明的最强版本与依赖

设 $E/\mathbf Q$ 非CM，$J=j(E)$，并令下文的 $U,R$ 是原 $J$ 的两种实际正接触支撑。对每个原异常素 $p>37$，$h_p\ge1$ 表示其实际非裂Cartan正规化子深度；这些素的二次域可以全部不同。记 $S=UR$，$L=2^8 3^5S^2$。

若 $U>1,R>1$，则对每个 $\epsilon>0$，存在可有效计算、仅依 $\epsilon$ 的常数，使
$$
 \log\prod_{p>37\ {\rm exceptional}}p^{h_p}
 \ll_\epsilon (UR)^{2+\epsilon}.                                  \tag{A}
$$
这里包括 $p\mid UR$ 的全部深度；原分母、每个极点大小与估值、极点个数及所有原二次域的判别式均未附加界。更精确地，有一个根据原曲线的真实整数迹计算的非零整数 $C_{E_0,L}$，满足
$$
 \prod p^{h_p}\le C_{E_0,L}B_L,\qquad
 \log C_{E_0,L}\ll \dim S_2(\Gamma_0(L))\log(2L).                  \tag{B}
$$
$B_L$ 在下文给出，其常数有效。整个乘积只付这**一个**观察整数。若 $J$ 为整数，则对任意 $U,R$（允许等于一）直接有 $\prod p^{h_p}\le B_L$。

 §§1–7保留先处理二扭好残余素的完整论证；§8使用已经证明的[全部原局部型下降§9](R2118-one-lower-elliptic-curve-for-the-original-finite-representations.md)，逐项补上 $p\mid UR$，得到(A)–(B)。不能把下面较早的 $p\nmid S$ 语句当作最后范围的限制，也不能删去非整 $J$ 时 $U,R>1$ 的假设。

来源为 notes 的 commit 211f4c56a84502502a1fbcc2e0c0c4faa628e226、blob 6fe7288ee864178878a5d0e1326b410dc426840f。root 已读全文、同一有限表示下降的全部证明、R1838完整原周期格论证，以及 von Känel 刊本命题6.1；本页补全所有残余局部型的接合及范围核定。

Let $E/\mathbf Q$ be non-CM, $J=j(E)$ and let $h_p\ge1$ be an actual depth at which the image normalizes the unramified nonsplit Cartan at an exceptional prime $p>37$. The quadratic quotient fields $K_p$ may be different. Use the two coprime squarefree positive integers
$$
 U=\prod_{\substack{q\ge5,\ v_qJ>0\\3\nmid v_qJ}}q,\qquad
 R=\prod_{\substack{q\ge5,\ v_q(J-1728)>0\\2\nmid v_q(J-1728)}}q,\qquad S=UR.
$$
Neither product contains poles. Arbitrarily many primes may occur to cubic multiplicities in the positive numerator of $J$ and to even multiplicities in the positive contact divisor of $J-1728$. There is no upper bound on any pole, its order, the discriminant of the original sign field of $E[2]$, or the class numbers of the $K_p$ in the hypotheses below.

**Theorem.** Write
$$
 L=2^8 3^5 S^2,\qquad d_0=2^{3+\omega(R)},\qquad
 H_L=20+\tfrac14 L(\log L)^2,\qquad
 B_L=\sqrt{10^7}\,d_0\bigl(\max\{985,H_L\}+4\log d_0\bigr).
$$
Let $C(L)$ be the effective integer of [the simultaneous integral Hecke separation, §8](../notes/2026-12-08-non-cm-hecke-coordinates-and-the-removal-of-deep-poles-from-the-original-representation.md). Fix $U>1$ and $R>1$. For any finite collection $\mathcal P$ of exceptional primes $p>37$ outside $S$,
$$
 \prod_{p\in\mathcal P}p^{h_p}\ \le\ C(L)B_L.                         \tag{1}
$$
Consequently the product of **all distinct** exceptional primes $p>37$, including those dividing $S$, is at most $S\,C(L)B_L$. The statement is effective for each $U,R$. The integer $C(L)$ is used only once for the entire product. The estimate does not assert polynomial growth for this integer. For integral $J$ the stronger depth bound $B_L$ holds for all exceptional primes, even when $U=1$ or $R=1$, including the primes of $S$.

## 1. One twist and its actual level

At $q\ge5$ of potentially good reduction, take a minimal discriminant $\Delta$ of the original elliptic curve. The tame inertia image on any prime-to-$q$ Tate module is cyclic, of order
$$
 e_q=12/\gcd(12,v_q\Delta).
$$
This follows by good reduction after the change of variables scaling a minimal differential by valuation $v_q\Delta/12$ over the maximal unramified extension (or by the Kodaira table in residue characteristic at least five). The equalities $J=c_4^3/\Delta$ and $J-1728=c_6^2/\Delta$ imply
$$
 q\mid U\ \Longleftrightarrow\ 3\mid e_q,\qquad
 q\mid R\ \Longleftrightarrow\ 4\mid e_q.                            \tag{2}
$$
The two conditions use only the even and cubic remainders, and are invariant under quadratic twist: a twist multiplies the tame generator by a scalar sign, preserving divisibility of its order by $3$ and by $4$. Outside $S$, the finite inertia is scalar of order one or two. An exceptional $p>37$ itself is potentially good by the original inertial criterion R15 (equivalently potential multiplicative inertia would have too large a split diagonal ratio). If $p\nmid S$, it therefore admits a quadratic twist with good reduction. At each pole an independent parity for the twisting valuation makes the curve multiplicative. Choose one global twisting squareclass making all these changes at once. At an odd place only the specified valuation parity is needed. An original pole $q$ satisfies $q\equiv\pm1\bmod p$ at each exceptional $p$ by the Tate criterion, so in any nonempty application neither $2$ nor $3$ is a pole. One can simply take the squarefree product of the required odd primes and make no further prescription at $2,3$.

Call the twist $E_0$. Its potential-good conductor part $N_0$ divides $L$. Outside $6S$ the only remaining bad primes are multiplicative. At $q\mid S$ inertia stays finite tame and the conductor exponent is at most two. At $2,3$ the absolute exponents are at most eight and five, respectively, by Brumer–Kramer (also von Känel, §2.2, (2.2), below). This one level works for every choice of $\mathcal P$. The quotient-field labels did not enter the construction.

## 2. Recover both supports on the same integral curve

For nonintegral $J$ and each $p\in\mathcal P$, put $a_p=\min_{v_qJ<0}v_p(-v_qJ)$. The Tate criterion gives $a_p\ge h_p$. Thus $\Sigma(p)=\varnothing$ in the cited §8. Take $G=\prod p^{a_p}$ and $M=G/\gcd(G,C(L))$. If $M=1$, (1) holds directly. Otherwise there is a single elliptic curve $A/\mathbf Q$ with integral $j$, conductor $N_0$ and $E_0[M]\simeq A[M]$ over $\mathbf Q$. It is good at every original pole and at every retained prime $p\mid M$. Write
$$
 P'=\prod_{p\in\mathcal P}p^{\min(h_p,v_p M)}.
$$
The original product in (1) divides $C(L)P'$. At all levels in $P'$ the Cartan conditions and quadratic quotient labels of $E$ pass to $A$: the original change from $E$ to $E_0$ is scalar at each level.

Select **one** $p_0\mid M$. At every potentially good prime $q\ge5$ different from $p_0$, the finite inertia on the $p_0$-adic module injects into its reduction, since its order divides twelve. Therefore the orders of finite inertia for $E_0$ and $A$ at $q$ coincide. At $q=p_0$ both curves are good; at an original pole $A$ is good. This proves that $3\mid e_q(A)$ occurs precisely on $U$, and $4\mid e_q(A)$ precisely on $R$, including places of good reduction of one of the curves. In particular, whenever $j(A)\ne0,1728$, the two positive contact supports computed from the integer $j(A)$ equal the two original ones.

Here is also an integral equation recovering the sizes of the local exponent remainders that have survived the comparison. For $j(A)\ne0,1728$ there are $a>0$ cubefree, $d$ signed squarefree and signed integers $t,y$ with
$$
 j(A)=at^3,\quad j(A)-1728=dy^2,\qquad a\mid36U^2,\quad |d|\mid6R.
$$
Consequently $(X,Y)=(ad t,ad^2 y)$ is an integral point of
$$
                            Y^2=X^3-1728a^2d^3.                       \tag{3}
$$
The equations hold for the integral companion; the original denominator has not been transferred into $d$. For a direct effective bound for (3), von Känel's Corollary 7.4 is sufficient. The degree estimate below instead uses his bound on the Faltings height of $A$.

## 3. Why a CM companion cannot survive both contacts

Suppose $A$ has CM by an imaginary quadratic field $F$. Over $F$ its endomorphisms are defined. Its CM Hecke character at a finite place maps local units into $\mathcal O_F^\times$ (CM main theorem, the algebraic Hecke character of a CM elliptic curve over a field containing its endomorphism field; at a place away from the representation prime this local finite character gives the inertial action). This uses the roots of unity of the **same** $F$ at every place. For $q\mid U$ the intersection of inertia with $G_F$ has index at most two, so its image still has order divisible by three. This forces $F=\mathbf Q(\sqrt{-3})$. At each $r\mid R$ this field is unramified since $r\ge5$, so its full inertia lies in $G_F$. But $\mu(F)$ has order six, whereas (2) gives an element of order four. This excludes all CM companions at once, including integer $j=0$ and $1728$.

The same reasoning identifies the one-contact exceptions. If $U>1$, a CM companion can only have $F=\mathbf Q(\sqrt{-3})$. If $R>1$ and $F\ne\mathbf Q(i)$, then either $F=\mathbf Q(\sqrt{-3})$ (already impossible) or every $r\mid R$ must ramify in $F$. Rational CM implies $h_F=1$ in the class-number sense. The imaginary quadratic fields of class number one have at most one odd ramified prime, among $3,7,11,19,43,67,163$. Thus if $R$ contains two primes or any prime outside $\{7,11,19,43,67,163\}$, the only possible CM field is $\mathbf Q(i)$. For each retained prime, a CM companion necessarily has $F=K_p$: the prime-to-$p$ rotation subgroup has projective order greater than two and is the unique cyclic subgroup of index two of this dihedral image. Equivalently the nonsplit regular rotations determine the quadratic CM algebra, as proved in §8 of the level-lowering source. In particular a single retained field distinct from the allowed CM field gives the same non-CM conclusion. This last statement concerns a prime that survives division by $C(L)$.

## 4. One period inequality

For all the levels in $P'$ let $d_T$ be the degree of the compositum of their quadratic quotient fields. These quadratic characters are unramified outside $6R$. Indeed at an original potentially good $q\ge5$ outside $R$, projective inertia at $q$ has order one or three, hence trivial image in a quotient of order two. At every original pole the residual projective inertia is trivial by Tate and quadratic twisting. At a retained representation prime its quadratic quotient is unramified by the original local fundamental-character criterion (R5/R15), so this argument also covers those primes. Equivalently the sum of the character spaces is contained in the space of rational squareclasses supported on $2,3$ and the primes of $R$. Allowing the sign costs one further generator, so $d_T\le d_0$.

For each non-CM companion, R1838 §1 gives
$$
 P'\le\sqrt{10^7}\,d_T\{\max(985,h_F(A))+4\log d_T\}.
$$
Rafael von Känel, *Integral points on moduli schemes of elliptic curves*, Trans. London Math. Soc. **1** (2014), 85–115, Proposition 6.1 gives the relative Faltings height bound $h(A)\le N_A(\log N_A)^2/4+9$, and the stable height is at most the relative one. The harmless additive margin in $H_L$ also covers the standard archimedean normalization difference. This proves $P'\le B_L$. For integral $J$ choose the same twist $E_0$ outside $6S$ to make its conductor divide $L$, take $A=E_0$ itself, and use R1838 for the entire original collection, whether or not some primes divide $S$. No integral reduction step or CM exception is needed then. [Published height and conductor estimates, §§2 and 6](https://doi.org/10.1112/tlms/tlu003).

## 5. Scope

For $U,R>1$ and $S$ in a finite set, (1) gives a uniform effective bound on the original first exceptional prime with all denominators allowed and all quadratic quotient fields allowed. Only first powers of the primes dividing $S$ have been inserted in the consequence about all distinct primes. R2099 instead uses one full positive radical at one endpoint, R2094–R2098 distinguish additional support such as the odd part of a denominator or the discriminant of the original sign field, and the original period bound requires a height for the non-CM curve to which it is applied. Here the two nontrivial positive inertial types force that non-CM hypothesis on the **same integral** curve for a simultaneous family of primes. The Hecke separation cost remains a function of $UR$. A sequence with unbounded $UR$, and the possible one-contact CM comparisons above, still require further input.

## 6. A bound as the two supports grow

Assume $U,R>1$. Write $D=N_0$, and set
$$
 B=\max\left(2,\left\lceil \frac{D}{6}\prod_{r\mid D}(1+1/r)\right\rceil\right).
$$
There is an effective absolute constant $c$ such that
$$
 \log\left(\prod_{\substack{p>37\ {\rm exceptional}\\ p\le B}}p\
            \prod_{\substack{p>37\ {\rm exceptional}\\p>B}}p^{h_p}\right)
       \ \le\ c B\log(2B)+\log(S B_L).                            \tag{4}
$$
In the second product one may omit any $p\mid S$ if one uses only the quadratic-good argument; in fact every $p\mid S$ is $\le B$. Indeed its square divides $D$ by (2), and $p>37$. Thus (4) uses only §8 of the cited level-lowering note. In particular, for all $\epsilon>0$,
$$
              \log\prod_{p>37\ {\rm exceptional}}p
                    \ll_\epsilon (UR)^{2+\epsilon}.                 \tag{5}
$$
This estimate applies when the supports grow with the input. For example, given $\delta>0$, all sufficiently large exceptional $p$ on this two-contact branch satisfy $UR>(\log p)^{1/2-\delta}$. No hypothesis is made on $\operatorname{den}(J)$. Here and below all assertions for products follow by applying the same bound to an arbitrary finite set.

For integral $J$, §4 already bounds the whole product by $B_L$. Suppose $J$ is nonintegral; use exactly the twist $E_0$ of §1. At a potentially good prime, determinant one on finite inertia implies the invariant space is either two-dimensional or zero: if there were a fixed line, semisimplicity in characteristic zero and determinant one would make the finite action trivial. Thus every positive conductor exponent in $D$ is at least two, including at $2,3$. In particular $D$ is squarefull. Take only the remaining primes $p>B$ in what follows. They divide neither $S$ nor $D$ and have quadratic-good normalization. The integral deformation point at each $p$ is still evaluated at depth $a_p$ of §2 with $\Sigma=\varnothing$. On every characteristic-zero factor after untwisting, minimality fixes the conductor at every prime away from $p$, by faithful reduction on the finite inertia and equality of all the invariant dimensions of ramification groups. The factor is good at $p$. Hence the exact conductor of **each** such factor is $D$.

Let $\mathcal F$ contain the normalized weight-two trivial-character newforms at **exact** level $D$, with all coefficient embeddings. Write $b=\#\mathcal F$. The valence formula gives injectivity on the first $B$ coefficients and hence $b\le B$: the distinct normalized newforms are linearly independent. For a nonzero weight-two difference the bound follows, for instance, by taking the norm of the form to level one, of weight $2[\mathrm{SL}_2(\mathbf Z):\Gamma_0(D)]$. Every $r\mid D$ has $r^2\mid D$, so the weight-two primitive Euler factor at $r$ is one. This is the usual newform relation at a square divisor of the level with trivial nebentypus; equivalently a generic local representation with trivial central character and conductor exponent at least two has a constant Euler factor (ramified principal-series characters come in inverse pairs, ramified Steinberg twists and supercuspidals also have constant factor). For the good primes the Hecke recurrence determines all prime-power coefficients from $a_r$. Multiplicativity now shows that the finite vectors $(a_r(f):r\le B,\ r\nmid D)$ separate all $f\in\mathcal F$. If $\mathcal F$ is empty there are no such modular points.

There exist integers $0\le c_r\le b^2$ such that the $\xi_f=\sum_{r\le B,\ r\nmid D}c_r a_r(f)$ are pairwise distinct. Each pair excludes a hyperplane, which occupies at most $1/(b^2+1)$ of this coefficient grid by varying any coordinate with nonzero coefficient. Put $F(Z)=\prod_{f\in\mathcal F}(Z-\xi_f)\in\mathbf Z[Z]$. At the original elliptic curve set
$$
 x=\sum_{r\le B,\ r\nmid D}c_r t_r,\qquad
 t_r=\begin{cases}
 a_r(E_0),&E_0\text{ good at }r,\\
 \pm(r+1),&E_0\text{ multiplicative at }r
 \end{cases}
$$
with the actual split or nonsplit sign. Each summation here is over rational primes. The integer $x$ is independent of $p$ because every summation prime is strictly smaller than every $p$ in this comparison. The Hasse and Ramanujan bounds give $|x|,|\xi_f|\le 2(B+1)^4$, also for all conjugates. These estimates can instead use the elementary Petersson operator norm $|a_r(f)|\le r+1$.

At each $p$, the integral characteristic-zero identity $F(X)=0$ in the deformation Hecke order, for $X=\sum c_rT_r$, gives $p^{a_p}\mid F(x)$. This is the *one observed value* of $x$, so when $F(x)\ne0$ the entire $\prod_{p>B}p^{a_p}$ divides an integer of size at most $(4(B+1)^4)^b$. If $F(x)=0$, the separated root indexes one rational newform $f_0$ independent of $p$. Set $D_x=|F'(x)|\ne0$, of size at most $(4(B+1)^4)^{b-1}$. Outside the loss $D_x$, the same one rational elliptic curve $A$ as in §2 realizes every finite module simultaneously. Explicitly, $F(Z)/(Z-x)$ vanishes on every other form and takes the value $F'(x)$ on $f_0$. If the factor is absent from a particular localized order, $p^{a_p}\mid F'(x)$ there. If $a_p>v_p F'(x)$, it is present, and multiplication by this polynomial annihilates the difference of universal traces and $A$'s traces throughout that order. Evaluation at the finite point, followed by the integral trace-pairing lemma of §8, gives
$$
 E_0[p^{a_p-v_pD_x}]\simeq A[p^{a_p-v_pD_x}].
$$
If some prime survives, $A$ has integral $j$ and its two actual contacts exclude CM by §§2–3. Apply §4 at the minimum of the surviving and original Cartan depths. This bounds the remaining product of original powers by $B_L$. If none survives the original powers already divide $D_x$. In either branch the logarithmic cost is at most $B\log(4(B+1)^4)+\log B_L$. The first powers of the smaller primes cost $O(B)$ by the elementary Chebyshev bound. Since $D\mid L$ and $\prod_{r\mid D}(1+1/r)\ll_\epsilon S^\epsilon$, this proves (4) and (5).


## 7. A uniform loss for all depths, including primes inside the Sturm interval

The following argument works for the general simultaneous lower level of §8 of the Hecke source. Let $L\ge2$ contain the levels of the untwisted characteristic-zero systems in all the relevant integral deformation orders. Assume the one normalized curve $E_0$ has good or multiplicative reduction at the primes outside $L$ used for testing, with trace $t_r$ the good trace or the signed integer $\pm(r+1)$ as in §6. For the modular point at $p$, these are the actual trace evaluations whenever $r\ne p$. Put
$$
 d(L)=\dim S_2(\Gamma_0(L)),\qquad
 B(n)=\max\!\left(2,\left\lceil \tfrac16 n\prod_{r\mid n}(1+1/r)\right\rceil\right).
$$
There is an observed nonzero integer $C_{E_0,L}$ such that
$$
                  \log C_{E_0,L}\ll d(L)\log(2L)                   \tag{6}
$$
with an effective absolute constant. For every chosen prime set and all the depths in the simultaneous descent, replace $C(L)$ by this **single** $C_{E_0,L}$. If $G/\gcd(G,C_{E_0,L})>1$, a single rational eigenform realizes every surviving modulus on the same curve. The integer uses only prime-to-$L$ elliptic observations at primes $\le L^{O(1)}$. It can vary with $E_0$; (6) is uniform.

To prove this, consider all distinct embedded newforms, of weight two and trivial character, at levels dividing $L$, each system counted once. Their number is at most $d(L)$: viewed as oldforms at level $L$ they are linearly independent, as also follows by simultaneous Hecke eigencharacters away from $L$ and strong multiplicity one. We first find a region in which **every pair differs in at least three prime positions**. Regard each form as a form at level $L$. Erase all Fourier coefficients whose indices have a common prime factor with $L$ by applying $1-V_r U_r$ at $r\mid L$. Here $V_r f(z)=f(rz)$ and $U_r$ takes the sequence $(a_n)$ to $(a_{rn})$. Since $r$ divides the current level, the operation raises it by at most a factor $r$. The new level divides $L\operatorname{rad}(L)$. At a good prime $s$ one can similarly erase the multiples of $s$ by
$$
                      f-a_s(f)V_s f+s V_s^2 f.
$$
The coefficients at indices prime to $s$ stay unchanged, and the Hecke recurrence erases all the other indices. This raises the level by a factor dividing $s^2$. Successive erasures at distinct primes commute on Fourier coefficients.

For two distinct embedded forms the depleted difference after any finite list of such erasures is nonzero, since strong multiplicity one distinguishes the systems away from any finite set. Apply the valence bound at the raised level; the first coefficient where the two differ has index coprime to all erased primes. Multiplicativity and the good-prime recurrence give a prime at most this index where the two $a_r$ differ. Put $B_0=B(L\operatorname{rad}(L))$. The first such prime is at most $B_0$. On erasing it, a second is at most $3B_0^3$, as the index multiplier at $s$ is $s(s+1)$. Erasing both gives a third at most $30B_0^9$. These absolute constants accommodate the integer roundings and also $B_0=2$. Thus one may use
$$
                   Y=40B_0^9,\qquad \log Y\ll\log(2L).
$$
Only distinctness is claimed for the three primes for *one pair*; different pairs need not have disjoint test sets.

For each $f$ consider all mismatches $t_r\ne a_r(f)$ at primes $r\le Y$, $r\nmid L$. At most one embedded form has at most one mismatch. Otherwise two such forms would differ at at most two of the primes, contradicting the preceding paragraph. Since the $t_r$ are rational integers, the exceptional individual form $f_0$, if present, is fixed by Galois and has coefficient field $\mathbf Q$.

For each other Galois orbit $\mathcal O$ choose a representative $f$ and two distinct primes $r_1,r_2$ where the observed value differs. These choices work for every conjugate because the observed value is rational. Define
$$
 P_{\mathcal O,r}(Z)=\prod_{f'\in\mathcal O}(Z-a_r(f'))\in\mathbf Z[Z],\quad
 C_{E_0,L}=\prod_{\mathcal O}\prod_{i=1,2}
                               |P_{\mathcal O,r_i}(t_{r_i})|.
$$
Every factor is a nonzero integer. Since $|t_r|\le r+1$ and each conjugate of $a_r(f)$ has absolute value at most $2\sqrt r$, the logarithmic cost for the orbit is at most $2\#\mathcal O\log(4(Y+1))$. Summing proves (6).

For a finite original point at residue prime $p$, use one of the two assigned primes $r\ne p$ in each orbit. Form the product of $P_{\mathcal O,r}(T_r)$ for these choices, using the untwisted universal Hecke traces. It vanishes on every component in a selected orbit; its evaluation on the specified point is the reduction of an integral divisor, up to sign, of the single $C_{E_0,L}$. The integral characteristic-zero faithfulness has already been proved in the level-lowering source. If the unselected $f_0$ does not exist, or does not belong to the localized algebra, the zero identity proves $p^{a_p}\mid C_{E_0,L}$. In the other case the product times $t_g-\operatorname{tr}\rho_{A_{f_0},p}(g)$ vanishes on **all** the factors for every $g\in G_\mathbf Q$. Thus modulo $p^{a_p-v_p C_{E_0,L}}$, when this exponent is positive, all traces agree. Absolute residual irreducibility gives the isomorphism of the finite modules as in §8 of the cited source. The rational $f_0$ was uniquely selected from the same list of observed integers before fixing $p$, which proves simultaneity. Every retained prime contributes its original local conditions, including the pole conclusions of that source.

In the two-contact application $U,R>1$ this gives
$$
             \log\prod_{\substack{p>37\ {\rm exceptional}\\p\nmid UR}}
                                      p^{h_p}
              \ll_\epsilon (UR)^{2+\epsilon}.                        \tag{7}
$$
Apply §8 of the cited source with $\Sigma(p)=\varnothing$, the level $L=2^8 3^5(UR)^2$, and the new integer (6). If a modulus survives, the integral companion is non-CM by §3, and R1838 bounds the remaining depths by $B_L$. Thus all the depth factors above small primes outside $UR$ are charged as well. No tame-type theorem at a non-quadratic-good residual prime is used for (7). If the general tame-type local theorem of §9 of the cited source is used in addition, its specified characteristic-zero type at a retained prime in $UR$ supplies the same exact inertial order there: for each such place either transport along a different retained prime, or use the type at that prime itself. Thus the all-residual-type version includes those depths in (7) too.


## 8. 全部残余局部型：不删去支撑上的深度

取任意有限组原异常素及其全部实际深度。若 $J$ 非整，令
$$
 a_p=\min_{v_qJ<0}v_p(-v_qJ)\ge h_p.
$$
对§1构造的同一全局二扭 $E_0$，所有原极点均半稳定，$6UR$ 外其它地方良好；潜好导子部分 $N_{\rm pg}\mid L$。当 $p\notin UR$，原有限点满足二扭好、权二有限平坦条件。若 $p\mid UR$，实际惯性为已证明的阶 $3,4,6$ 的非标量tame类型，原 $T_pE_0$ 提供其真实整点。引用上面的全局部型下降§9，其 CDT 整 $R=T$ 和 Savitt corrected 6.23–6.24 保证：

- 每个原 $E_0[p^{a_p}]$ 本身给相应最小整变形环的点；不是只保半单化或另造一个特征零提升。
- 其所有特征零模形式有平凡特征、权二和除 $N_{\rm pg}$ 的层，故全部同时在§7的有限列表内。
- 若一个有限层下降到有理新形式 $A$，在 $p$ 本身也保持指定的非标量有限惯性类型；其它潜好处由最小性保持有限惯性，在原极点变为良好。

在§7对全部这些环使用同一个观察整数 $C=C_{E_0,L}$，设
$$
 G=\prod p^{a_p},\qquad M=G/\gcd(G,C),\qquad
 P'=\prod p^{\min(h_p,v_pM)}.
$$
直接按每个素的估值比较得 $\prod p^{h_p}\mid C P'$。若 $M=1$ 无须构造伴随曲线。否则§7选中的**同一**有理新形式给积分 $j$ 的曲线 $A$，并有 $E_0[M]\simeq A[M]$。

必须核对两种接触确实仍在这个 $A$ 上。固定一个留存素 $p_0\mid M$。对每个潜好 $q\ne p_0$，原有限惯性群的阶素于 $p_0>37$，忠实约化把其特征零类型和导子保下来。对 $q=p_0$，若 $p_0\notin UR$，两边都好；若 $p_0\mid UR$，上一段的指定tame类型直接给同一阶。因此 $3\mid e_q(A)$ 与 $4\mid e_q(A)$ 的集合，分别恰为 $U$ 和 $R$。原极点在 $A$ 上良好，未增加任何正接触。故§3对这个同一 $A$ 排除所有CM可能。

在每个留存 $p$，层 $\min(h_p,v_pM)$ 的原Cartan正规化子条件和原二次域均保留。各二次域的合成度不超过 $d_0$；[R1838 的原周期格不等式](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md)连同§4的有效高度界给 $P'\le B_L$。这证明(B)，包含原来在 $UR$ 上的所有深度。

最后
$$
 \dim S_2(\Gamma_0(L))\le
 \tfrac16 L\prod_{r\mid L}(1+1/r)
 \ll_\epsilon (UR)^{2+\epsilon},
$$
且 $\log B_L\ll\log(2L)+\log d_0\ll\log(2UR)$。在前一估计中稍缩小 $\epsilon$ 即吸收 $\log(2L)$，得到(A)。所有常数可从有限Hecke列表、明确的depletion/Sturm界、von Känel高度界及R1838周期常数计算。对任意有限组素的同一上界给出全部乘积的陈述，不假定原集合先有一个一致大小界。

若 $J$ 整，§4直接作用于非CM的 $E_0$，不经过CM伴随排除，故无须 $U,R>1$。若 $J$ 非整而 $U=1$ 或 $R=1$，§7的单一整数及同一伴随仍成立，但§3可能留下指定CM域，本页不把这些情况纳入(A)。任大 $UR$ 仍不能据此推出绝对 Serre 界。

## 9. 可核验的引用与独立接合

- [同一低层曲线与原有限表示，§§8–10](R2118-one-lower-elliptic-curve-for-the-original-finite-representations.md)：整数阶中的迹恒等式、所有局部类型、完整有限模及同一伴随。
- [R1838](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md)：原周期格与多素深度的单次乘积界。
- [von Känel，Integral points on moduli schemes of elliptic curves，刊本](https://doi.org/10.1112/tlms/tlu003)，§2.2及命题6.1：导子指数与 $h\le N(\log N)^2/4+9$；稳定高度不大于相对高度。
- [来源完整记录](../notes/2026-12-08-the-two-positive-contact-supports-after-simultaneous-integral-level-lowering.md)：有限Hecke观察的选择和量化。

三处不能省略的接合是：两种正接触必须同在**一个**留存伴随上；每个Galois轨须选两个不同探针以避开变化的残余素；$p\mid UR$ 必须由其本身的真实局部类型支付。以上各节分别证明，未以单独的剩余新形式存在代替原有限模同构。
