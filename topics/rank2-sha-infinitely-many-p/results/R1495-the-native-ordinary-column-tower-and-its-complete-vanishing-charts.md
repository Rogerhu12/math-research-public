# R1495 — 原始列塔ordinary测度、真实谱分量及全部条件消失坐标

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-native-ordinary-column-measure-and-the-complete-elliptic-directions-of-its-first-unit-mask.md)。以下保留全部证明正文。

# The native ordinary measure on the column tower and its projective Hecke operators

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$. The original sections in [the conditional identities](R1449-two-conditional-logarithmic-identities-and-noncommuting-distribution-relations.md) are the two full graphs $H_X,H_S$ in degree $(72,72)$ and their transforms under $B=\left(\begin{smallmatrix}1&-2\\2&1\end{smallmatrix}\right)$ in degree $(360,360)$. Their ordinary measures use $E_1:y^2=x^3+1$ and one fixed formal group chart at each study prime. Take $p$ sufficiently large on the split ray of [the complete good Hecke actions](../notes/2026-12-08-one-ordinary-brandt-table-at-every-study-prime-and-the-complete-good-hecke-identities-of-the-original-theta-sections.md), hence $\pi,\bar\pi\equiv1\bmod 2d$ for the relevant degrees $d$. Write $\alpha=\bar\pi$ at the embedding where $\pi$ has valuation one. Below $q$ denotes an independent auxiliary good prime. We use coordinate measures rather than an identification of a weight-shifted evaluation with its augmentation.

Let $\mathcal O_D=\mathcal O_K+j\mathcal O_K$, $j^2=-1$, $ja=\bar a j$, the maximal order in the definite quaternion algebra ramified at 3. A quaternion $x+jy$ is represented by $C=(\begin{smallmatrix}x&-\bar y\\y&\bar x\end{smallmatrix})$. Keep the old level $H=(\mathcal O_D/2d)^\times$ and its subgroup $H^1$ from the same proof. The section $W(h)s$ for $h\in H^1$ is the *actual* one in its common theta frame. Entries outside $H^1$ are extended by zero. It suffices to work with the part $s^+$ invariant under simultaneous negation, as all four indicated sections already have this invariance. At $h\in H^1$ define the bounded measure
$$
 X=\mathbf Z_p^2\setminus p\mathbf Z_p^2,\qquad
                  m_s(h)=\mu_{W(h)s}|_X .
$$
Here the variable of a measure on $X$ is a column $v$. The central weight algebra $\Lambda=\mathcal O[[\mathbf Z_p^\times]]$ acts on columns by scalar pushforward $[u]:v\mapsto uv$. An integral matrix $C$ of nonzero determinant acts by the direct image followed by restriction to $X$. This is a semigroup action: a column discarded by the first matrix is in $p\mathbf Z_p^2$, which the next integral matrix preserves. For a nonnegative integer $k$ there is also the actual bounded tensor-valued measure
$$
                  m_s^{(k)}(h)(dv)=v^{\otimes k}\,m_s(h)(dv).
                                                               \tag{1}
$$
The coefficient action on this table uses $\operatorname{Sym}^k C$ together with column pushforward. In formulas acting on the resulting measures, $[u]$ alone denotes plain pushforward, without any extra scalar from the tensor.

## The integral ordinary operator

At every finite level $n\ge1$, put $X_n=(\mathbf Z/p^n)^2_{\rm prim}$ and take masses on the residue balls. With the column convention this is the finite table at $K^{\rm col}_1(p^n)=\{g\in\operatorname{GL}_2(\mathbf Z_p):ge_1\equiv e_1\bmod p^n\}$. At $h$ the arithmetic operator sums $C_*m_s(h C)$ for the $p+1$ norm-$p$ right ideals represented by $C$ modulo the twelve right units. More generally it sums $(\operatorname{Sym}^k C)C_*m_s^{(k)}(h C)$, retaining only primitive output. The integral unit covariance cancels the choice of the right generator. For a right unit $\epsilon$, simultaneous change of the label and input column gives $m_s^{(k)}(h\epsilon,\epsilon^{-1}C)=(\operatorname{Sym}^k\epsilon^{-1})m_s^{(k)}(h,C)$ on a column ball $C$; the tensor factor from the chosen generator cancels this change. These are identities in the lattice of finite column tables, compatible with the sum over lifts.

This operator on $X_n$ is the degree-$p$ double coset of $\operatorname{diag}(1,p)$ at $K^{\rm col}_1(p^n)$. For a given primitive output there is precisely one possible image lattice of index $p$: its reduction is the line spanned by the output. In an integral local basis taking the output to $e_1$ and the image lattice to $\mathbf Z_p e_1+p\mathbf Z_p e_2$, the $p$ input lifts are the classes $e_1+b p^{n-1}e_2$, $b\bmod p$. Equivalently, for $K'=K^{\rm col}_1(p^n)$, $K'\cap\operatorname{diag}(1,p)K'\operatorname{diag}(1,p)^{-1}$ imposes the single extra factor $p$ on the lower-left entry. One can take the lower unipotents with entries $b p^n$ for the $p$ cosets. A change of local column frame changes the marked input and its old state together, exactly as the formula $hC$ prescribes. This is also the usual old quaternionic description: multiplying an adelic representative by these local cosets fixes the underlying right ideal shape, and returning by its global generator yields the specified lifts.

In the full arithmetic covariance (13) of [the integral unitary group](R1451-the-arithmetic-unitary-group-and-a-finite-ordinary-brandt-model-for-three-original-logarithmic-periods.md) use $g=C/\alpha$. It is unitary, of physical determinant valuation one; its old action is precisely the one with label $C$ on the stated ray, including its scalar. The subsets $X\cap g\mathbf Z_p^2$ for these $C$ are the disjoint $p+1$ first-direction cells of $X$. A preimage of a primitive output is primitive. Thus for any continuous test on $X$, summing the covariance formula over these cells gives the exact identities
$$
              U_p m_s=\alpha[\alpha]m_s,\qquad
              U_p m_s^{(k)}=\alpha^{k+1}[\alpha]m_s^{(k)} .
                                                               \tag{2}
$$
For example the argument of the test in the first sum becomes $\alpha v$, while the tensor in the second sum becomes $(\alpha v)^{\otimes k}$. These equations hold before finite specialization. In the projective description each depth-$n$ column neighborhood above a line belongs to the primitive part $L_n\setminus p L_{n-1}$; pushing forward without weights gives precisely the vertex minus $\alpha^{-1}$ times its parent in (14) of that source. Dropping the discarded nonprimitive columns in (2) is the integral form of this same subtraction. Thus the module generated by each of these actual measures under the commuting tame Hecke operators is ordinary, with a unit eigenvalue at every finite weight character.

For $q$ splitting in the fixed field $E_0$ of the complete Hecke actions, write $q=\lambda\bar\lambda$ in the prescribed ray normalization. Identity (24) there is an equality of full Amice germs, and $C$ is a $p$-unit matrix. Its restriction to $X$ gives
$$
    T_qm_s^{(k)}
       =\big(\lambda^{k+1}[\lambda]+\bar\lambda^{k+1}[\bar\lambda]\big)
            m_s^{(k)}.                                           \tag{3}
$$
The unweighted statement has $k=0$. At an inert good $q$, (23) with the actual output coset gives zero. Higher tensor weights in (2) and (3) use polynomial moments of the same original measure. A $\Lambda$-linear projection followed by evaluating a variable close to zero would not by itself produce these shifted weights.

## Characteristic-zero support and the bounded integral separation

Fix $k\ge0$ even and a finite character $\xi$ of scalar multiplication at the study prime, using the convention $[u]\mapsto\xi(u)$. Every eigensystem occurring in the table (1) at a finite column level and this character is of the form
$$
       \operatorname{AI}_K^{\mathbf Q}
             \big(\psi^{\,k+1}(\xi\circ\psi_{\mathfrak p})\chi_i\big),
                                                               \tag{4}
$$
where $\psi$ is the algebraic CM character of $E_1$ and the possible $\chi_i$ form a finite list factoring through the same finite $\operatorname{Gal}(E_0/K)$. Here $\xi\circ\psi_{\mathfrak p}$ is read on ideals prime to the conductor and $p$ by applying $\xi$ to the physical $p$-adic unit $\psi(\mathfrak a)$. It is a finite Hecke character, since the finite character and the ray modulus of $\psi$ can be imposed along with a sufficiently deep power of $\mathfrak p$. Its value at a prime of the full ray is the value in (3). In particular the finite study twist in (4) is an actual character of ideals. The list of $\chi_i$ is independent of $k,n,\xi$; at this stage it is an upper bound.

Indeed the finite quaternionic table has the usual weight $\operatorname{Sym}^k$ and finite column level. A one-dimensional norm character is impossible: for $k>0$ the infinity type excludes it; for $k=0$ its unramified eigenvalue has complex absolute value $q+1$, whereas the specialized right side of (3) has absolute value at most $2\sqrt q$. The definite transfer is therefore cuspidal. For good primes splitting in $E_0$, (3) identifies all traces on $G_{E_0}$ with those of the explicit induced representation without $\chi_i$ in (4), by Chebotarev and continuity. The two restricted characters are distinct by their Hodge--Tate weights. In characteristic zero the restriction to the open normal subgroup is semisimple, and its two lines are preserved by $G_K$ and exchanged by complex conjugation. Their ratios to the prescribed characters on $G_K$ are trivial on $G_{E_0}$. This proves (4). A study-prime right translate in the tower commutes with all tame Hecke operators, so it cannot introduce additional tame systems into this span.

There is an integral way to separate any distinct members of (4) on the actual span over the wild branch, meaning that $\xi$ is now trivial on $\mu_{p-1}$. Fix an even base exponent $k_0$ with $k_0+1\ne0$, and consider nonnegative $k\equiv k_0\bmod(p-1)$. For each pair of distinct $\chi_i,\chi_j$, choose a fixed good prime split in $K$ distinguishing the traces induced by $\psi^{k_0+1}\chi_i$ and $\psi^{k_0+1}\chi_j$. Such a prime exists by the two distinct infinity types and Chebotarev on $G_K$. Negative $k_0+1$ is allowed in this fixed trace comparison. At this $q_{ij}$ let $\lambda_{j,q}$ be the sum over the two primes of $K$ above $q_{ij}$ of $\psi(\mathfrak q)^{k+1}\chi_j(\mathfrak q)[\langle\psi(\mathfrak q)\rangle]$ in the wild weight algebra. The difference $\lambda_{i,q}-\lambda_{j,q}$ has unit augmentation for every sufficiently large $p$: its reduction is the chosen fixed, nonzero trace difference. It is a unit on the entire local group ring. Consequently
$$
    \prod_{j\ne i}
       \frac{T_{q_{ij}}-\lambda_{j,q_{ij}}}
            {\lambda_{i,q_{ij}}-\lambda_{j,q_{ij}}}                 \tag{5}
$$
is an integral projector on this CM span, uniformly over its finite wild characters and column levels. These claims require only semisimplicity of the good Hecke actions in characteristic zero; the displayed polynomial acts on the integral lattices themselves. Its operator need not project onto the CM quotient in an unrelated ordinary deformation ring. In particular no claim about non-CM systems in that larger ring has been used.

## A two-step operator at every split auxiliary prime

For any sufficiently large split $q\ne p$, primary $\lambda$ of norm $q$, put $r_q=\lambda/\bar\lambda$. Nothing in this section imposes $\lambda\equiv1$ on the old ray. Let $S_q=T_{qI}^{-1} T_q^2$ with $T_{qI}$ the *actual* central quaternion $qI$, acting on the old label, the study column and the weight tensor. Thus its two-step sum uses the rational norm-one matrices $g=C_1 C_2/q$, retaining all backtracking terms. Its old arguments $hg$ belong to $H^1$ when $h\in H^1$. In a weight-$k+2$ eigensystem with Frobenius parameters $u,v$, the arithmetic central eigenvalue is $uv/q$; hence
$$
                   S_q=q(2+u/v+v/u) .                              \tag{6}
$$
This convention allows the actual finite nebentype, including at finite study level.

Work temporarily at $q$ itself as an ordinary formal prime for $E_1$. The unitary action at $q$ without a full-ray restriction is needed in just two instances. We give the justification to specify its scalar. Choose $\lambda\equiv1\bmod3$, and $t_0$ with $r_q^{t_0}\equiv1\bmod2d$ and sufficiently divisible to clear the finite phases in the ordinary extension. Extend the measure to compact opens of $\mathbf Q_q^2$ by the central step $r_q^{t_0}$ as in the full unitary covariance. For $g$ unitary and integral outside $q$ define $W_q(g)$ by (13) there using $\bar\lambda^{v_q(\det g)}$, with $q$ in place of the study prime. For an integral local matrix it is $\lambda^{-v_q(\det g)}$ times the full connected subgroup sum in (10). Its proof requires a deep clearing power of $\lambda$ congruent to one on the old level, which exists for every such $q$. It does not require that $\lambda$ itself be one modulo that level. For a general local matrix clear by a power of $r_q^{t_0}I$, whose old operator is trivial. The label conjugacy is thus the same one modulo $2d$ with its reduced half multiplier. The exact composition relation and triviality on the old kernel hold by the same connected-subgroup proof, so the projective intertwiners have finite order. On $H^1$ the action agrees with the fixed $W(h)$. Indeed the quotient for equal residues is scalar by irreducibility and is a root of unity by finite order. The integral evaluation at 3 of $s_*\boxtimes s_*$ with $s_*=(-y\sigma^3)^{d/3}$ gives $(W_q(g)(s_*\boxtimes s_*))(0)\equiv1\bmod3$: the simultaneous six-element orbits, the individual 3-integrality and $\lambda\equiv1\bmod3$ are exactly the three inputs used in (19). Thus the scalar quotient is one. For $h\in H^1$ a norm-one representative integral away from $q$ exists by the same strong approximation. The central operator
$$
                        Z_q=W_q(r_q I)
$$
commutes with $W(h)$ by the exact composition law at $q$. It has finite order, and $W_q(r_q^{-1}I)=Z_q^{-1}$. We do not replace it by the identity when its old residue is nontrivial.

Every two-step $q$-tree path from $L=\mathbf Z_q^2$ gives an exact lattice $gL$ with $g=C_1 C_2/q$. The $q+1$ backtracks give $L$. The other $q(q+1)$ give all lattices of Smith type $(q^{-1},q)$ relative to $L$, once each. Their multiplicities on the layers $q^{-1}L\setminus L$, $L\setminus qL$ and $qL$ before adding the backtracks are respectively $1,q,q(q+1)$. For the middle count the prescribed reduction line modulo $q$ has $q$ lifts modulo $q^2$; on the largest layer the primitive line modulo $q^2$ is unique. Hence the indicator sum with the backtracks is precisely
$$
       \sum_{\text{two-step paths}} {\bf1}_{gL}
                ={\bf1}_{q^{-1}L}+2q{\bf1}_L+q^2{\bf1}_{qL}.      \tag{7}
$$
Now $qL=r_qL$ as sets. The scale in $W_q(r_qI)$ is $\bar\lambda^2$ and the argument is scaled by $r_q$. For instance the $k$th tensor moment on $qL$ is $\bar\lambda^{-2}r_q^k$ times the standard tensor moment for $Z_q W(h)s$. At each $gL$ on the left of (7) the determinant has valuation zero, so the corresponding moment is $\operatorname{Sym}^k(g)$ applied to the tensor for $W(hg)s$. The common invariant-differential period cancels. Thus for all even $k$ the two-step tensor sum equals
$$
 \lambda^2 r_q^k A_{Z_qs,k}(h)+2q A_{s,k}(h)
             +\bar\lambda^2 r_q^{-k} A_{Z_q^{-1}s,k}(h),           \tag{8}
$$
where $A_{s,k}$ is the untruncated derivative table in (20) of the complete Hecke actions. There is also a full-germ identity: apply (8) to each Taylor coefficient. Odd coefficients of the simultaneously even input and its transforms are zero. The entire analytic functions on the left use substitutions $g^t z$, and on the right use $r_q z,z,r_q^{-1}z$, respectively. Consequently on returning to the original study prime $p$, passing to the Amice measures and restricting to primitive columns is legitimate: $q\ne p$ makes every one of these matrices invertible at $p$. With the tensor in (1), this gives
$$
 S_q m_s^{(k)}
   =\lambda^2 r_q^k[r_q]m_{Z_qs}^{(k)}
       +2q\,m_s^{(k)}+\bar\lambda^2 r_q^{-k}[r_q^{-1}]
                                      m_{Z_q^{-1}s}^{(k)} .        \tag{9}
$$
Neither of the end terms alone is the whole good Hecke operator. In particular no multiplicity-one statement for a compact toric line has been applied to the individual translated vertices of (7).

## The primitive projective systems of the two raw graphs

We explain why each of the two **untranslated** original graphs, as well as its $B$ transform, is an eigenvector of every $Z_q$. This is the part where the old marking of the vector matters. On the reduced finite theta group, $Z_q$ acts by sending a mark $P$ to $\bar r_qP$ in each coordinate. This follows from the label transfer in the unitary covariance proof with the same lifts modulo $2d$. In the finite Schrödinger variables the mark is proportional to $\bar a$ for wave label $a$, so this is conjugation induced by the same torus operator $a\mapsto r_qa$ in both slots. Equivalently use the two primitive Heisenberg pairs separately; the normalization of the rational shift lattice and of the half-pairing is given in [the full binary comparison](R1405-the-positive-binary-comparison-and-the-three-complete-old-projections-for-the-two-cubic-curves.md). The torus is unitary for each form, hence preserves the reduced cocycle. In the finite theta model its action and the two local Weil torus actions have the same conjugation on every label; an overall scalar is permitted here. To justify use of the model, at each old place the space fixed by the periodic translation lattice is the space of functions on a finite lattice quotient, with the translation and modulation pairs generating its full matrix algebra by finite Fourier inversion. The rational Weyl evaluation sends these functions to the geometric sections and intertwines the same pairs, with the conjugate label convention just specified. On a common level this is the usual Schrödinger realization of the geometric theta representation; multiplicity one follows from the dimension $d$ in each geometric coordinate and the irreducibility of the finite translation-modulation model of that dimension. On harmless rational pullbacks to a common greater degree one can instead transport the smaller geometric section space: multiplication by the fixed isogeny commutes with the scalar on the ordinary formal chart at $q$ because its determinant is a $q$-unit. This avoids identifying the lower- and higher-degree central scalars independently.

At 2 and 5 retain the original source wave of $E_{-648}\boxtimes E_{81}$ or $E_{-648}\boxtimes E_{324}$. These are the prescribed complete compact toric lines before the binary change. At 5 they are the two scalar-one vacuum waves. At 2 they are the stated first dyadic high row and the vacuum or its selected cubic row in the second slot. Thus the simultaneous torus preserves each product line, even though individual noncentral motions in the two old groups need not preserve it. At 3 the replacement is the actual full projection of the binary calculation. In geometric notation the two subgroup sums in it range over $(T,-2T)$ for $T\in E[\delta]$ and $E[\delta^3]$, with weights $1/6$ and $-1/18$. Multiplication by the same $q$-unit of $\mathcal O_{K,3}$ preserves each subgroup and commutes with $T\mapsto-2T$. In the reduced Weyl convention the phases are transported with their labels; at this odd primary torsion the half division on the torsion group is unique. The parity in either coordinate commutes with the simultaneous scalar as well. One may check directly on its two six-element graphs. With $w=\delta/9$ and the two high labels $wg$ and $wh$ one has $h=-\omega^j g$, $j=1,2$. Modulo $3$, the norm-one scalar is a common $u\in\mu_6$. A change from $r_q wg$ to $uwg$ in its wave coset has half-pairing depending on $g$ only through $N(g)=1$; the same holds for $h$. The two graphs are permuted internally with a common scalar, keeping their two true coefficients. This checks the entire projected block, not only its angular average. The change $B$ commutes with scalar multiplication and is invertible at $q$; (13) on its Amice pullback therefore also gives $Z_{q,5d}B_*s=B_*Z_{q,d}s$ with the indicated frames. We conclude that for each of these inputs $Z_qs=z_{s,q}s$, where $z_{s,q}$ is a root of unity. Only its equality for all spectral constituents of this single input is used.

Fix $k,\xi$ as in (4) and suppose the specialized table is nonzero. Formulas (6) and (9) give the same unordered pair of projective Satake roots at each split $q$ for every constituent of this table. For a constituent $i$ let the first quotient be $u_i/v_i$ with the prime $\mathfrak q$ chosen in $K$. It is $r_q^{k+1}$ times a root of unity: all finite inducing factors and the unit ambiguity of a primary generator are included in this statement. If $u_i/v_i=v_j/u_j$, then $r_q^{2(k+1)}$ is a root of unity. This is impossible since the valuations at the two primes of $K$ above $q$ have opposite nonzero signs. Hence $u_i/v_i=u_j/v_j$ for the same orientation. The factors from $\xi$ are common to $i,j$. Chebotarev on $G_K$, tested at all good degree-one prime ideals, now gives
$$
                       \chi_i/\chi_i^c=\chi_j/\chi_j^c .            \tag{10}
$$
In fact its labeling is coherent even on the different finite characters of the second coordinate. The four sections here are invariant under simultaneous $\epsilon I$ for $\epsilon\in\mu_6$. This holds on the full table, since this central element commutes with $W(h)$ and has determinant valuation zero in (13) of the unitary calculation. Thus scalar pushforward by $[\epsilon]$ acts on (1) as $\epsilon^{-k}$. The only finite scalar characters with a nonzero specialization satisfy $\xi(\epsilon)=\epsilon^{-k}$. The positively oriented quotient in (9) is $r_q^{k+1}\xi(r_q)z_{s,q}$. Write $\psi(\mathfrak q)=u\lambda$ at the chosen prime with $u\in\mu_6$. The quotient of the two untwisted factors in (4) is $(u^2r_q)^{k+1}\xi(u^2r_q)$. Therefore the quotient from $\chi_i/\chi_i^c$ is $u^{-2}z_{s,q}$ independently of both $k$ and $\xi$. Here all weights and all finite scalar characters with a nonzero specialization use the same old labels. This calculation uses the full finite scalar projection; on a tame character incompatible with the central action the table itself is zero. The two separate raw graphs are not asserted to give the same projective system as one another. Formula (10) uses no guessed absolute identification of $z_{s,q}$ with an individual local splitting character.

## Recovering the first jet on an actual representative of the norm-twist orbit

The character $\chi_i/\chi_j$ in (10) is invariant under conjugation. It extends to a finite character $\nu$ of $G_{\mathbf Q}$: use the actual element of order two given by complex conjugation to extend over the semidirect product, giving it either sign. Since the quotient of the two characters is trivial on $G_{E_0}$, this extension factors through $\operatorname{Gal}(E_0/\mathbf Q)$. Equivalently the difference between the two inducing characters in (4) is $\nu\circ N_{K/\mathbf Q}$. This does not assert that an arbitrary Dirichlet twist appearing in a finite-level extension of a Brandt table is a new elliptic curve over $\mathbf Q$.

Take the fixed finite group $\mathcal D$ of all Dirichlet characters through this Galois group. Enlarge the tame level by its fixed conductors if needed. At the finite level in use put
$$
      D_\nu F(g)=\nu(\operatorname{Nrd}g)F(g),\qquad
      F'=\frac1{|\mathcal D|}\sum_{\nu\in\mathcal D}D_\nu F .
                                                               \tag{11}
$$
We use the full idele interpretation of the determinant character. This multiplication is well defined on the old compact quotient at a common deeper level, including the tame diamond factors. Its sign at infinity is harmless on the definite norm. At the identity old argument and every study argument $g_p$, every multiplier in (11) equals one: every $\nu$ is unramified and trivial on $\mathbf Q_p^\times$ because $p$ splits completely in $E_0$. It follows that (11) preserves all the actual finite column values with those fixed old coordinates. In measure language equality holds on each residue ball, including its coefficient tensor, before choosing a weight or integrating a test. At the original old level the determinant mask may have been invisible; this argument retains the mask in an actual deeper-level table.

The tame spectrum of $F'$ lies in the single norm-twist orbit of (10), since (11) only adds the twists from that orbit. For fixed $k,\xi$ write $P_i$ for its tame isotypic projectors. On the wild branch in the weight progressions of (5) one may use that integral polynomial, with the finite enlarged list including the twists from (11). At an arbitrary tame character of the second coordinate use the characteristic-zero spectral projectors on this finite space. No uniform integral interpolation denominator for those latter projectors is needed below. Multiplication by $D_\nu$ permutes the projectors by $\pi_i\mapsto\pi_i\otimes\nu$, by the good Hecke transformation or directly by automorphic twisting. Also $D_\nu F'=F'$. Thus at identity old arguments and any marked study argument the values of the projected forms $P_i F'$ all coincide, including for arbitrary study-prime right translates. Summing the projectors gives the original $F'$; if a specialization is nonzero, every distinct member of the orbit occurs in it. The orbit cardinality is constant on the fixed progression: a self-twist in $\mathcal D$ must restrict trivially to $G_K$, since an interchange of the two $K$-lines is impossible for $k+1>0$ by the Hodge--Tate weights. The two possibilities are $1,\epsilon_K$. Write $b$ for the number of distinct twists. The precise evaluation identity is therefore
$$
       (P_i F')(1,g_p)=b^{-1}F(1,g_p).                              \tag{12}
$$
The formula is also true at zero specializations. Here $b$ is prime to every sufficiently large study $p$. The finite-layer proof is valid at arbitrarily high column levels; at each level (12) applies at every finite scalar character, including the tame characters allowed by the simultaneous sixfold action. The label in (10) is independent of this character, as just checked. Finite Fourier inversion identifies the corresponding *based* component on the whole column group ring with the original based table divided by $b$. This latter element is already integral on every ball and compatible under passage to parents. The inverse limit thus gives equality of bounded measures on the original columns. This last integrality is a statement about those based values; it does not identify all tame spectral projectors as integral operators on the ambient algebra. A separated fixed tensor weight or a contracted row is taken only after that equality. No vanishing on classical weights of an unspecified or torsion-bearing quotient is being lifted to the integral module.

For the original raw $H_X,H_S$ the native first rank-two factor is the curve with coefficient $-648$; its zero mass has the same implication on every complementary test, and its logarithmic vanishing under the bad-primary assumption is the native equation of the conditional source. For $B_*H_X$ the first factor is $E_{-200}$ with the nonzero reference $E_{5625}$. The separate angular projection of $B_*H_S$ has the two terms $E_{-20000}\boxtimes E_{225}$ and $E_{-200}\boxtimes E_{22500}$. The first slot in its first term is rank zero. Its logarithm must be kept with the centering constant; there is no unconditional separate first-slot vanishing for that term. These labels are unchanged when (12) is evaluated on the designated base old fiber. We did not impose a bad-primary hypothesis on any rank-zero curve, on the second variable, or on higher-order Dirichlet twists.

More explicitly, on the two-unit locus define $\beta$ by pushing the actual column measure to $(\langle x/y\rangle,y)$; only the first variable forgets its Teichmüller residue. Let $I$ denote the augmentation ideal in its first wild group algebra. Whenever the original row has the two conditional vanishings for $\mathbf1_{x\in\mathbf Z_p^\times}$ and $\mathbf1_{x\in\mathbf Z_p^\times}\log_p x$, both with arbitrary continuous complementary function of $y$, one has
$$
             \beta\ \in I^2\,\mathcal O[[1+p\mathbf Z_p]]
                         \widehat\otimes\mathcal O[[\mathbf Z_p^\times]] .
                                                                    \tag{13}
$$
Indeed evaluation at the first augmentation is zero as a measure in the second variable. The linear coefficient there, scaled by $\log_p(1+p)$, is the $\log_p(x/y)$ integral with arbitrary complementary test. The term $\log_p y$ multiplies the already zero first-slot unit mass. Both conclusions hold in the integral algebra by torsion-freeness, after a common fixed normalization. In applying this argument to the raw rows, the conditional full mass can be converted to the conditional unit mass on the original ray: the exact scaling of the first coordinate by $\pi/\bar\pi$ fixes the complementary variable, with nonunit proportion $\alpha^{-1}$ by the unary distribution formula. Thus (13) applies to the two uncentered rank-two first-slot cases above under their respective bad assumptions. In particular it applies componentwise after the *based* projection (12). For $\xi$ of finite order and any permitted $k$, testing the second coordinate by $\xi(y)y^k$ is an exact specialization of (1) in its $y^k$ coordinate, with no change to (13). This uses the entire family of complementary tests; the vanishing of a single unweighted logarithm would not suffice.

There is a quantitative extension near the native chart. Use the finite doubled axis filter $Q_H^2$ of [the finite split-axis calculation](../notes/2026-12-09-finite-split-axis-operators-on-the-original-ordinary-table-and-the-integral-auxiliary-oldspace.md) in its raw two-coordinate version, with all exponents $1,\ldots,H-1$. It kills the moments in $t=x/y$ of all powers $0<|j|<H$ and their products with $\log_p t$, with any complementary $y$ test, on the two units. At $j=0$ it keeps the original mass and logarithm. Its fixed denominator has valuation $2e_H$ there. In the study chart for the finite character group of $y$ of order dividing $p^r$ on $1+p\mathbf Z_p$, let
$$
        g=\begin{pmatrix}a&b'\\c&d'\end{pmatrix},\qquad
        a,d'\in\mathbf Z_p^\times,\qquad
        B_0=b'/a,\ C_0=c/d'\ \in p^{r+1}\mathbf Z_p .
$$
The two-unit locus is preserved, and $g$ changes the variables to $t'=(at+b')/(ct+d')$, $y'=(ct+d')y$. Since $1+C_0t\in1+p^{r+1}\mathbf Z_p$, its image in that finite scalar group is exactly trivial. The translated weight-$k$ cotangent thus reads, up to the finite unit factor $\xi(d')(d')^k$,
$$
 \int \xi(y)y^k(1+C_0t)^k
 \big\{\log_p t+\log_p(a/d')+\log_p(1+B_0/t)-\log_p(1+C_0t)\big\}
                                                       \,d\beta_{\rm full}.
                                                                    \tag{14}
$$
Here $\beta_{\rm full}$ denotes the measure after the indicated squared finite filter, retaining the full unit $t$ including its Teichmüller residue. Expand the polynomial and the two convergent logarithms. The coefficient from polynomial degree $i$ and logarithm degree $j$ has valuation at least $(r+1)(i+j)-v_p(j)$. Every term surviving the filter has $i+j\ge H$, since its $t$ exponent is $i\pm j$; the polynomial terms alone satisfy the same bound without the denominator. The terms of exponent zero vanish by (13) with the actual weight in $y$. For $i+j\ge H$ the lower bound is at least $(r+1)H-\lfloor\log_p H\rfloor$, by monotonicity of $m-\lfloor\log_p m\rfloor$. Including the axis denominator gives this precision less $2e_H$. This argument also applies to the finite group ring itself with its integral basis, since the discarded finite character factor is the identity there. It introduces no discrete Fourier inversion denominator. In particular $k=(p-1)p^r$ is a genuine weight, without discarding $(1+p)^k-1$ in the coefficient algebra.

Finally (12) compares components at the **same** argument. It cannot make (13) invariant under all study rotations. In fact the distinction can be checked on this particular $H_X$. Equation (26) of the complete Hecke actions gives a genuine old state with $e(W(h)H_X)\ne0$, reached by a true study vertex. Its total mass on primitive columns is $(1-\alpha^{-2})e(W(h)H_X)\ne0$. At that vertex the compact study rotations move the complement of the two residue directions $0,\infty$ through the complements of every pair of distinct first directions. If all these masses were zero, every pair would have the entire total mass, so the $p+1$ first-direction masses would all be half the total. Summing forces the total to be zero, a contradiction. Thus even on the single projective orbit there are genuinely uncontrolled translated functionals. What (12) and (13) pay is the original marked conditional cotangent on a single isotypic representative, together with the translated comparisons and the explicit near-chart estimate (14). An additional arithmetic relation is still needed to force a nonzero first logarithm at a designated rank-two base row for infinitely many study primes.

## The complementary elliptic direction of the unit mask

Write the two rows of an arbitrary study matrix in $\operatorname{GL}_2(\mathbf Z_p)$ as $(a,b)$ and $u^t=(c,e)$, and set $\ell_1=ax+by$, $\ell_2=cx+ey$. Suppose the full raw section $s$ satisfies
$$
 \int {\bf1}_{\ell_1(v)\in\mathbf Z_p^\times}\phi(\ell_2(v))\,d\mu_s(v)=0
                    \qquad(\phi:\mathbf Z_p\to\mathbf C_p\text{ continuous}). \tag{15}
$$
The entries may depend on $p$ or be nonalgebraic. Choose the norm-$p$ generator $C$ whose study image lattice is $\{\ell_1\in p\mathbf Z_p\}$. Put $g_0=C/\alpha$, $s'=W_p(g_0)s$. Pulling the test on this lattice back by $g_0$ in (13) of the unitary source gives it coefficient $\alpha^{-1}$, since the determinant exponent is one. The equality of the unrestricted and sublattice integrals in (15) thus gives the exact Amice germ
$$
                        s(uz)=\alpha^{-1}s'(g_0^t u z).             \tag{16}
$$
Both slots have the same ordinary logarithm coordinate. Its period cancels separately at every homogeneous degree. The possibilities for $s'$ lie in a fixed finite list of nonzero algebraic sections independent of $p$, and $g_0^t$ is unitary in the complex realization.

Choose a nonzero homogeneous Taylor term $P_l$ of $s$ at the origin; for the two graphs we compute $P_6$ below. The algebraic polynomial $P_l-\alpha^{-1}P_{l,s'}\circ g_0^t$ is nonzero for sufficiently large $p$. Indeed its second summand on the complex unit sphere has supremum at most $p^{-1/2}\max_{s'}\|P_{l,s'}\|$ while $\|P_l\|>0$. Its zero $[u]$ therefore belongs to $\mathbf P^1(\overline{\mathbf Q})$ at the physical embedding. Homogeneity in all degrees of (16) permits replacing $u$ by an algebraic representative and passing to the entire theta identity on that complex line. Its two Hermitian metric factors coincide, since $g_0^t$ preserves the squared length of $uz$ and the original product line has equal degrees. Consequently
$$
 \sup_{z\in\mathbf C}\|s(uz)\|\le p^{-1/2}\max_{s'}\sup_{E(\mathbf C)^2}\|s'\|. \tag{17}
$$
For fixed $s$ the left member has a positive uniform lower bound outside directions contained in its divisor. In fact a complex line of slope outside $\mathbf P^1(K)$ is dense in the complex torus $E^2$: a nontrivial real character trivial on the whole line would give a relation between its coordinates with coefficients in the period-dual lattice, homothetic to $\mathcal O_K$. For a $K$-slope choose primitive $\mathcal O_K$-coordinates and write $C_u$ for its elliptic image. The Haar probabilities on these $C_u$ tend to full Haar probability as their slopes leave every finite set: the integral of a fixed nontrivial character is zero except possibly on its unique orthogonal complex direction. Finite Fourier sums approximate $\|s\|^2$ uniformly, and its full Haar integral is positive. Hence only finitely many slopes have restricted integral less than half that integral. The nonzero restricted suprema in that finite list have a positive minimum. This proves the uniform bound. For all sufficiently large $p$, (17) therefore forces $C_u\subset\operatorname{div}(s)$. Intersecting the effective divisor with the product principal polarization gives
$$
             \sum_{C_u\subset\operatorname{div}(s)}(Nu_1+Nu_2)\le 2d, \tag{18}
$$
since its degree on the primitive elliptic direction is $Nu_1+Nu_2$. The same holds for the finitely many $s'$.

To check the marking geometrically, the annihilator $J$ of the index-$p$ lattice is the line in $E[\pi]^2$ specified by $(a,b)\bmod\pi$, using the same primitive connected coordinate in the two slots. Finite Fourier inversion with the reduced theta translates of (10) of the unitary source gives the masked germ
$$
       s_1=(1-p^{-1})s-p^{-1}\sum_{0\ne w\in J}T_w^d s .
$$
The $p$ terms have pairwise distinct relative flat multipliers under period translation: their differences are distinct $p$-primary labels and the polarization has kernel $E[d]^2$. In particular $s_1\ne0$. Pullback by $[\bar\pi]$ kills these relative characters because its dual $[\pi]$ kills $J$. Thus the pullback is a nonzero algebraic section of the one product line of degrees $(dp,dp)$, with the semicharacter pulled back from $s$. Its restriction to $u$ is the masked germ of (15) reparametrized by $\bar\pi$; its divisor gives a preliminary intersection bound $2dp$. The original divisor in (18) is independent of $p$. If $a\bar u_1+b\bar u_2\ne0\bmod\pi$, those relative multipliers remain pairwise distinct along $C_u$, since dualizing $z\mapsto(u_1z,u_2z)$ sends a label to $\bar u_1w_1+\bar u_2w_2$ up to the common polarization factor $d$. Vanishing along $C_u$ would then force $s$ to vanish along all $p$ translates by $J$. These are distinct: $C_u[\pi]$ has direction $u\bmod\pi$, independent of $(a,b)$. Their intersection with the principal polarization would be $p(Nu_1+Nu_2)>2d$ for $p>2d$. Thus
$$
                         a\bar u_1+b\bar u_2=0\bmod\pi.              \tag{19}
$$
Alternatively, since both restrictions in (16) vanish, $g_0^t u=k u'$ with primitive elliptic directions $u,u'$ of $s,s'$. Their positive squared lengths are at most $2d$. At $\pi$, the vector $C^t u$ is primitive since $\operatorname{im}(C_\pi)=\ker(a,b)$ and the frame rows are independent. Hence $k$ is a $\pi$-unit; the norm ratio of the two bounded lengths makes it a $\bar\pi$-unit as well for $p>2d$. Now $C^t u=\bar\pi k u'$ is zero modulo $\bar\pi$. The image of $C_{\bar\pi}$ annihilates $\operatorname{im}(C_\pi)$ under transpose, by $C^* C=pI$ and rank one in both reductions. Conjugating gives the same (19).

## The two actual sixth-degree polynomials

Let $A,B_1$ denote the entries of $u$, and keep $B$ for the binary matrix. At $R=\Omega/3$ write $r=x(R)$ and $s_R=y(R)$ on $y^2=x^3+1$, $x'=2y$. Then $r^3=-4$, $s_R^2=-3$. In the notation $S_T(z)=\exp(-\bar Tz/A_\Lambda)\sigma(z+T)/\sigma(T)$ of the binary source one has
$$
             h=\zeta^*(-R)=\frac{r^2}{2s_R},\qquad
             r=3h^2,\qquad s_R=\tfrac92 h^3 .
$$
The zeta identity follows by doubling at the point of order three and using $2(-R)=R$. From $x(\delta z)=-(x^3+4)/(3x^2)$ one obtains $x(\delta R)=0$, $y(\delta R)=-s_R/\delta$ by differentiation. Doubling now gives $\zeta^*(\delta R)=0$. Put $t=3hz$ and $v=6hz$. Then
$$
 \frac{U(z)}{zU'(0)}=1-t+2t^2-\tfrac{19}{6}t^3+\tfrac{17}{3}t^4-\tfrac{28}{3}t^5+O(t^6),
$$
$$
 V_X(z)/V_X(0)=1+v+2v^2-\tfrac43v^3+\tfrac76v^4+\tfrac13v^5+O(v^6),\quad
 V_S(z)/V_S(0)=1-2v-v^2+\tfrac53v^3+\tfrac23v^4+\tfrac43v^5+O(v^6).
$$
Indeed the second through fifth logarithmic derivatives of $S_T$ at zero are $-x(T),-2y(T),-6x(T)^2,-24x(T)y(T)$. Thus $\log S_{-R}(t/h)=t-3t^2/2+3t^3/2-9t^4/4+27t^5/10+O(t^6)$ and $\log S_R(v/h)$ is the same polynomial at $-v$. In $U=\sigma(9z)/(9S_{-R}(3z))$ the factor $\sigma(9z)/(9z)$ first changes degree six. In $V_X/V_X(0)=S_{\delta R}(6\delta z)/S_R(6z)$ the log of the numerator is $-9v^3/2+O(v^6)$ by the computed sign of $y(\delta R)$. Finally $V_S/V_S(0)=S_R(6z)^2$. Exponentiating these three logarithmic expressions gives the displayed coefficient lists.

In degree six let $j$ be the degree in the second variable. For $H_X$ the multiplier from the two graphs is $(-1)^j(\omega^{2+j}-\omega^{1+2j})$. Since $U(0)=0$, only $j=0,2,3,5$ contribute. With the common nonzero scalar removed the polynomial is
$$
 A(7A^5-19A^3B_1^2-16A^2B_1^3-8B_1^5)
 =A(A-2B_1)\{7[A(A+B_1)]^2+2A(A+B_1)B_1^2+4B_1^4\}.             \tag{20}
$$
A $K$-root of the last factor would give $(2A/B_1+1)^2=(3\pm12\delta)/7$. The norm on the right is $9$. Writing $2A/B_1+1=x+y\delta$ over $\mathbf Q$ gives $x^2=(3+3/7)/2=12/7$, impossible. The point at infinity is not a root. Both remaining slopes vanish to every order: $A=0$ uses the center of $E_{-648}$ and $(2,1)=B^t(0,1)$ uses the zero first factor of the true projected tensor $E_{-200}\boxtimes E_{5625}$. Indeed contraction by the first-coordinate mass is invariant under its separate sixfold average. These are all the elliptic components through zero of the divisor of $H_X$.

For $H_S$ the multiplier is $(-1)^j(\omega^{1+j}-\omega^{2+2j})$. The surviving degrees $j$ are $0,1,3,4$. The degree-six polynomial is proportional to
$$
                  A^2(7A^4+17A^3B_1+20AB_1^3-8B_1^4).              \tag{21}
$$
The quartic has no $K$-root. At the completely split prime 13 its affine values on $0,1,-1,2,-2,3,-3,4,-4,5,-5,6,-6$ are respectively $5,10,1,7,6,12,1,1,5,1,10,12,7$. Its leading coefficient is a unit. The sole remaining direction $A=0$ is the actual $E_{-648}$ row. Thus the other graph does not acquire an uncentered rank-two constraint after the binary change; both summands in its centered output are needed.

Conversely these listed directions really give (15) for all frames with the indicated reduction (19). At $u=(0,1)$ the first row reduces to a nonzero multiple of $(1,0)$; at $u=(2,1)$ it reduces to a nonzero multiple of $(1,-2)$. The unit masks therefore coincide with the two genuine masks, and arbitrary unit scaling of the complementary coordinate preserves the entire conditional mass equality. The native rank-two mass and the output $E_{-200}$ mass vanish by the conditional source and the unit conversion above. This finishes the classification of the **mass** constraint. In the native chart a first row $(a,b')$ with $b'/a\in p\mathbf Z_p$ has the same mask, but adds $\log_p(1+(b'/a)y/x)$ to the logarithm there, apart from the constant $\log_p a$. A general variation of the first row on the other slope has the same issue. The actual rank-two bad conditions control the originally marked normals. If a fixed $K$-matrix gives (15) at infinitely many of these primes, (19) forces exact Hermitian orthogonality of its two rows; its first normal is then a scalar multiple of the original one. The additional scalar logarithm multiplies the zero conditional mass. This leaves the genuinely centered two-term output of $H_S$ in place.

## A single sheared normal and the full set of complementary tests

On each of the native or binary output charts used above the full section satisfies the separate radial covariance
$$
       \int_{y\in\rho^n\mathbf Z_p}f(x,y)\,d\mu(x,y)
           =\alpha^{-n}\int f(x,\rho^n y)\,d\mu(x,y).
$$
Indeed $\operatorname{diag}(1,\rho^n)$ belongs to the old congruence group on the original ray; in an output chart use the original degree-360 section there. Also the first unit mass contracts to $(1-\alpha^{-1})$ times the full first mass, as a measure in $y$.

Let $a\in\mathbf Z_p^\times$, $b\in\mathbf Z_p$, and put $l(X)={\bf1}_{X\in\mathbf Z_p^\times}\log_p X$. Suppose that for some scalar $m\in\mathbf C_p$ the complete conditional identity
$$
      \int l(ax+by)\phi(y)\,d\mu=m\int\phi(y)\,d\mu
                                  \qquad\hbox{for all continuous }\phi        \tag{22}
$$
holds. Take the test supported on $y\in\rho^n\mathbf Z_p$ whose pullback there is any fixed test. Removing the common factor $\alpha^{-n}$ gives the same equation with $b$ replaced by $b\rho^n$. Thus (22) at $b$ implies it at all these infinitely many approaching marks. For large $n$ the mask is the original $x$-unit mask; continuity as $n\to\infty$ gives the native centered equation with constant
$$
                       m-(1-\alpha^{-1})\log_p a.                  \tag{23}
$$
Subtract the limiting equation. At $s=b\rho^n/a$ the resulting analytic germ is
$$
     D_\phi(s)=\sum_{j\ge1}\frac{(-1)^{j-1}s^j}{j}
                \int_{x\ {\rm unit}}(y/x)^j\phi(y)\,d\mu .
$$
The series converges on $|s|_p<1$ for every bounded test. If $b\ne0$ the points $b\rho^n/a$ are distinct with interior accumulation point zero. Then all coefficients of all these germs vanish.

For the sections $H_X,H_S,B_*H_X$ the latter assertion contradicts a specific coefficient. They have a nonzero term of bidegree $(r,l)=(1,5),(2,4),(1,5)$ respectively in their sixth Taylor polynomial. For the output substitute $B^t(A,B_1)=(A+2B_1,-2A+B_1)$ in (20): the simple factor $A-2B_1$ becomes $5A$ and all other factors at $A=0$ are nonzero. For each indicated pair the mixed ordinary unit moment $\int_{x,y\ {\rm units}}x^r y^l\,d\mu$ is a $p$-unit after the common fixed normalization for all sufficiently large study primes. Its full moment is the corresponding nonzero algebraic mixed derivative times the unit ordinary period to power $r+l$. The two radial identities multiply by $1-\alpha^{-1}\rho^r$ and $1-\alpha^{-1}\rho^l$ upon restriction to the two units, both units since $r,l>0$. Put $h=p-1-r>0$. On units $x^{-h}\equiv x^r\bmod p$. With $\phi(y)={\bf1}_{y\ {\rm unit}}y^{l-h}$ the coefficient of $s^h$ in $D_\phi$ is therefore a unit. This proves $b=0$ in (22). The same reasoning applies to any fixed original-coordinate ordinary section having one nonzero mixed Taylor coefficient in positive bidegree, outside fixed primes.

For the two raw graphs this excludes even a single sheared first normal in a fully vanishing chart: after the classification of the unit mass, the only possible complementary directions are the listed elliptic components, and (22) excludes all shears on each. Arbitrary unit multiples of the designated first normal change its cotangent by its unit-mass multiple alone, as in (23). Conversely those designated normals do satisfy the known full first-log vanishing under their respective genuine bad-primary assumptions. This uses the nonunit annuli of the complementary variable; a single unconditional projective logarithm, or an identity given solely on $y$-units, would not supply the sequence in (22). For positive-mass centered comparisons the same argument fixes the scalar change of center whenever the complementary direction and physical section truly agree. It gives no identification of centers measured on different sections or along different directions.
