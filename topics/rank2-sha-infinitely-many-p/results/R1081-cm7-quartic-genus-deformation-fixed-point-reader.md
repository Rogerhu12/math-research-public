# R1081：CM−7四次属变形与原固定秩二曲线的单点读者

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

本节保全16个实际平移与两个2-isogeny核，构造真实权一支的归一读者，并在**原固定E的一预先固定Mordell点**证明其非零。最后逐项写出同一数的principal-idele全局返回；它没有被识别为原Beilinson–Flach/Selmer类的非零。根完整审原CM−7函数、角色、二下降及DLR物理共轭。

## 1. The full translated source and the two kernels above 2

Let $K=\mathbb Q(\kappa)$, $\kappa^2=-7$, $\lambda=(1+\kappa)/2$, and $\bar\lambda=(1-\kappa)/2$. Write $A=X_0(49)$, $B=A^{(5)}$, and $E=A^{(10)}$. The earlier note *cm7-real-characters-and-old-cohomology-line* proves by two-descent that $E(\mathbb Q)$ has rank at least two. Coates–Li–Tian–Zhai, Theorem 1.2, gives $L(B,1)\ne0$ and finite usual $\Sha(B)$. Put $F_0=\mathbb Q(\sqrt2)$, $H=KF_0$, $K'=\mathbb Q(\sqrt{-14})$. The isomorphism $\iota:E_{F_0}\to B_{F_0}$ in short coordinates is $(X,Y)\mapsto (X/2,Y/(2\sqrt2))$.

Use on $B$ the original odd conductor $\mathfrak f_B=5\kappa$ and finite character $\epsilon_B=\epsilon_7(\chi_5\circ N)$. Take the full primitive odd marks $T_t=tT_*$. Choose generators $C_+,C_-$ of $B[\lambda^3],B[\bar\lambda^3]$. They can be chosen conjugate under complex conjugation. Put $S_{ij}=iC_++jC_-$ and $b_{ij}=\chi_8(i)\chi_8(j)$, for **all** $i,j\in(\mathbb Z/8)^\times$. Put $T_+=4C_+$, $T_-=4C_-$. These are respectively the nonzero points of the two degree-two CM kernels. Write $t_SG(Z)=G(Z+S)$, using additive notation for multiplication and powers of functions. Define $V,F,U$, with value one at $O$, by the divisors
$$
 \sum_t\epsilon_B(t)[T_t],\qquad
 \sum_{ij}b_{ij}[S_{ij}],\qquad
 \sum_{tij}\epsilon_B(t)b_{ij}[T_t+S_{ij}].
$$
The degree and Abel sum are zero in each case. The previous note proves $U=\mathcal A V$, $\mathcal A=\sum b_{ij}t_{S_{ij}}$, exactly, including the constant. In the physical model $V$ is odd in multiplicative notation and $F$ even. $F$ is defined over $F_0$: on $G_K$ it transforms by $\vartheta=\chi_8\circ N$; complex conjugation interchanges $i,j$ and fixes its divisor and normalization.

In a cyclic group of order eight, write $C=t+t^{-1}-t^3-t^{-3}$. Expanding gives $C^2=4(1-t^4)$. Applying this in the two coordinates gives the exact function identity
$$
 \mathcal A U=16(1-t_{T_+})(1-t_{T_-})V.                    \tag{1}
$$
For clarity, let $f_V=D\log V$, where $D$ is the invariant derivative for the chosen differential of $B$. For either $a=\lambda,\bar\lambda,2$, the norm of $V$ by $[a]$ has divisor $\epsilon_B(a)\operatorname{div} V$, because $a$ permutes all primitive odd marks. Logarithmic derivatives eliminate the possible norm constant. Differentiating the fiber at $O$, in the source coordinate, gives
$$
 \sum_{S\in B[a]} f_V(S)=a\epsilon_B(a) f_V(O)=\psi_B((a)) f_V(O).
$$
Both factors $1-t_{T_\pm}$ are $2-\sum_{S\in B[\lambda_\pm]}t_S$; the composite complete norm uses every point of $B[2]$. Thus
$$
 D\log(\mathcal A U)(O)=16(2-\psi_B((\lambda)))(2-\psi_B((\bar\lambda))) f_V(O)
 =128 f_V(O).                                                \tag{2}
$$
Here $A\bmod2$ has one finite point and the point at infinity. Since $\chi_5(2)=-1$, the trace of $B$ is $-1$, and the two eigenvalues have product 2. This computes the two physical kernel returns on the same $V$. There is no use of a $p$-isogeny in (1) or (2).

## 2. The quartic source and its two weight-one ordinary branches

Class number one, rational units $\{\pm1\}$, and the splitting of 2 identify the ring class group of conductor 16 with
$$
 (\mathcal O_K/16)^\times/(\mathbb Z/16)^\times
 \simeq(\mathbb Z/16)^\times,\qquad (r,s)\longmapsto r/s .
$$
Define the quartic character $\chi$ of the latter group by $\chi(5)=i,\ \chi(-1)=1$. It has conductor 16 and $\chi^2(r/s)=\chi_8(r)\chi_8(s)$. Here $\chi^c=\chi^{-1}$. The projective field of $g=\operatorname{Ind}_K^\mathbb Q\chi$ is $H$; its full image is dihedral of order eight. Choose good odd $p$ inert both in $K$ and in $F_0$; this set has density $1/4$. It splits in $K'$, and $H_w=\mathbb Q_{p^2}$ at either prime $w$ of $H$ above $p$. The local Frobenius on $H_w$ acts nontrivially on both $K$ and $F_0$. The two roots of the Hecke polynomial of $g$ are $+1,-1$: at this inert prime its trace is zero and determinant $\chi_K(p)=-1$. The only real quadratic inducing field is $F_0$, where this prime is inert. These are the regular, weight-étale hypotheses in Darmon–Lauder–Rotger, §2.2. Moreover $g$ is also induced from $K'$; indeed the index-two subgroup of the full dihedral group attached to $K'$ is a Klein group, and either of the two extensions of the nontrivial central character induces the same representation. The ordinary CM branches for the split prime of $K'$ give the two weight germs.

On $G_K$ the off-diagonal character of $\operatorname{ad} g$ is $\chi^2=\vartheta$ in **both** entries. Fix the upper-right entry and its diagonal basis as in DLR (18), (24), (25). In the $\vartheta$-unit line take $u=1+\sqrt2$: its local conjugate is $-u^{-1}$, and $\log_p u\ne0$. Substitution in the actual normalized weight derivative gives, for local units in $H_w$,
$$
 w_\pm(z)=\pm\frac{\log_p z+\log_p(\operatorname{Fr}_p z)}2
   =\pm\tfrac12\log_p N_{H_w/\mathbb Q_p}(z).               \tag{3}
$$
The sign interchanges with the stabilization or a change of eigenframe. The two terms are taken with the **physical** conjugation. The common unit power and the logarithm of the fundamental unit cancel exactly. Formula (3) uses the hypotheses and (24)–(25) directly; splitting in $K'$ follows from the product of the two actual quadratic characters.

For example the fixed weight-two modular coefficient in a Rankin tensor can be chosen to be $\operatorname{Ind}_K^\mathbb Q(\psi_E\chi)$. Tensoring with $g$ decomposes into the two physical summands with CM characters $\psi_E$ and $\psi_E\vartheta=\psi_B$. This identifies the off-diagonal finite character intrinsically; a Mordell-point evaluation of a rational function need not be a localization of a Beilinson–Flach class.

## 3. A single fixed nonzero value on the original Mordell group

Choose one of the original rational nontorsion points $P$ of $E$, and put $P_B=\iota(P)$. Define the rational function over $H$
$$
   R(Z)=\frac{F([\lambda]Z)}{F([\bar\lambda]Z)}.
$$
The supports of the two pullback divisors are disjoint. In $\lambda$- and $\bar\lambda$-primary additive orders the former consists of points of exact component orders $(16,8)$, the latter of $(8,16)$. Their multiplicities retain each original sign $b_{ij}$. Both CM maps are étale in characteristic zero. Hence $R$ is nonconstant.

Write $s$ for the nontrivial automorphism of $H/K$ and $c$ for complex conjugation. On these normalized functions $sF=F^{-1}$, $cF=F$. On $P_B$, $sP_B=-P_B$, $cP_B=P_B$. Since $F$ is even, each of $s,c$ inverts $R(nP_B)$, whereas $sc$ fixes it. In particular
$$
 R(nP_B)\in K'^\times,\quad N_{K'/\mathbb Q}R(nP_B)=1.
$$
Every nonzero multiple of $P_B$ avoids both torsion divisors. The finite group of roots of unity of $K'$ has finite preimage under $R$. Infinitely many distinct multiples are available. Thus there is a *single fixed* $n>0$ such that this algebraic number is not a root of unity. Remove its finite support and the finite support of $F([\lambda]nP_B)$ from the research primes. At every remaining prime in §2, $\operatorname{Fr}_p=sc$ on $H$, and
$$
 \operatorname{Fr}_p(F([\lambda]nP_B))=F([\bar\lambda]nP_B)^{-1},\qquad
 w_\pm(F([\lambda]nP_B))=\pm\tfrac12\log_p R(nP_B)\ne0.    \tag{4}
$$
A unit in a finite extension of $\mathbb Q_p$ whose logarithm vanishes is torsion; for this fixed algebraic number local torsion would give the very same root-of-unity equation globally. This requires neither a varying multiple nor a $p$-adic linear-independence conjecture.

The previous CM−7 note already proves, in the $B$ additive coordinate, $c_F=D^2\log F(O)=-2(8/\Omega)^2 L^{(2)}(1,\eta)\ne0$ with $\eta((a))=\vartheta(a)(a/|a|)^{-2}$. Thus
$$
 \log R(Z)=\tfrac12 c_F(\lambda^2-\bar\lambda^2)\,z_B^2+O(z_B^4)
          =\tfrac12 c_F\kappa\,z_B^2+O(z_B^4).
$$
For the short differentials $\iota^*\omega_B=\sqrt2\,\omega_E$, so the quadratic coefficient in $\pm\tfrac12\log R(\iota Z)$, on the rational $E$-disk, is $\pm c_F\kappa/2$. This disk statement is separate from the fixed global choice in (4).

## 4. The global principal-idele return

The additive character of the anticyclotomic $\mathbb Z_p$-extension of $K'$ may be normalized to $\log_p$ on units of one split place $v$ and $-\log_p\circ c$ on units at $\bar v$; this follows directly from the ray class sequence, since $K'$ has finite units and finite class group. Write $\ell_{\rm ac}$ for this character, with the same Artin convention at all places, and $\operatorname{Fr}_{\mathfrak l}$ for the image of a uniformizer. The product formula in global class field theory applied to the *same fixed number* $r=R(nP_B)$ gives
$$
 2\log_{p,v}r=-\sum_{\mathfrak l\nmid p}
           v_{\mathfrak l}(r)\ell_{\rm ac}(\operatorname{Fr}_{\mathfrak l}). \tag{5}
$$
Indeed $cr=r^{-1}$, and the character is unramified outside $p$. Thus the local value (4) is paid back by explicitly specified finite support when one applies the global character to its principal idele. Formula (5) preserves the places outside $p$ even if $r$ is a unit at all places above $p$. An interpretation as a localization of a different global Selmer class requires a further comparison, including those other local terms. Equations (1)–(5) do not establish finiteness of the usual $p$-primary Tate–Shafarevich group of $E$ for these primes.

Sources: the physical divisor and point normalizations are those of the earlier note *2026-11-29-cm7-real-characters-and-old-cohomology-line.md*, §§1–3. For the rank-zero twist see Coates–Li–Tian–Zhai, Theorem 1.2, https://arxiv.org/pdf/1312.3884 . For the local weight-one derivative see Darmon, Lauder and Rotger, *First order deformations of weight one newforms*, Lemma 2.2 and formulas (18), (24), (25), https://web.mat.upc.edu/victor.rotger/docs/DLR4.pdf . The regularity of the eigencurve there uses the Bellaïche–Dimitrov étaleness criterion. For the $\mathbb Z_p$-extension in (5), the two local $p$-adic unit groups give two lines after tensoring with $\mathbb Q_p$; complex conjugation interchanges them and negates the chosen anti-diagonal.


## Root source verification and boundary of this result

The preceding fixed-curve note is [the actual CM−7 characters and old cohomology line](../notes/2026-11-29-cm7-real-characters-and-old-cohomology-line.md). Its two-descent gives rank at least two without using numerical analytic data, and its complete finite Hecke-character sum proves \(c_F\ne0\). The present \(B=A^{(5)}\) is the rank-zero companion in this construction; it must not be confused with companions named \(B\) in older routes.

The root read Coates–Li–Tian–Zhai, Theorem 1.2, in the original paper: \(5\equiv1\bmod4\) and \(5\) is inert in \(\mathbf Q(\sqrt{-7})\), so \(R=5\) is an admissible single-prime input. It establishes the rank-zero and finite-\(\Sha\) assertion for this companion. The root also fetched the author's original Cremona data row \(1225\,b\,1\), but no floating point value or table-labelled analytic \(\Sha\) is an input to the proof.

The rational function in (4) is evaluated at an actual point of the original fixed rank-at-least-two curve after the displayed physical twist. Neither its local logarithm nor the nonzero quadratic germ can be substituted for the localization of an Euler-system class. Formula (5) is the exact additional return required by global class field theory for this evaluation.
