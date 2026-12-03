# R23 — The anticyclotomic axis, the first cyclotomic derivative and one strict-parameter coefficient for the actual mixed Tate pairing

**已证明的中间结论。** 原配对的法向系数已有精确公式；未证明这些指定系数在无穷研究素数上非零。

Keep $a=137,b=219$, $p\equiv3\bmod4$ sufficiently large, $q=p^2$, $k=\mathbf F_q$, and the two original twisted local classes $X_a,Y_b$ and their full two-variable Tate pairing $\mathcal P=[X_a,Y_b]$ in [R20](R20-joint-local-tate-pairing-of-the-two-original-robert-units.md). Use the same sign, $\Delta$ normalization, rational functions, $\kappa_p,K,B,w$ as in [R21](R21-one-residue-for-the-original-joint-local-tate-coefficients.md). Choose generators $\gamma_c,\gamma_-$ of $1+p\mathbf Z_p$ and of the norm-one principal units of $\mathcal O_\Phi$. These are complementary $\mathbf Z_p$-lines since $p$ is odd. Put $C=[\gamma_c]-1$, $Z=[\gamma_-]-1$. The anticyclotomic quotient kills $C$.

**The whole anticyclotomic restriction.** One has
$
                          \mathcal P(0,Z)=0.                                  \tag{1}
$
In [the published paper of Burungale–Kobayashi–Ota](https://doi.org/10.1017/S147474802300021X), the actual localization of the elliptic-unit system belongs to its root-number signed line by §3.3.1, (3.14). For each of the two present original curves the sign is $+$, and the units with their complete conductor and smoothing identify up to a unit on this branch as in [#17 R16](../../Astra-ShaPair-4ec5e805-20261203/results/R16-central-cauchy-slopes-and-the-original-usual-selmer-group.md) and R20. By BKO Theorem 3.16(a), or (2.8) and Lemma 2.2(2), the resulting $X_d$ specialize to $H_f^1$ at all finite anticyclotomic characters of the opposite parity. This applies to the *other* coefficient choice $Y_b$ too, for the following reason. Before twisting, the integer Kummer unit is $u_{b,n}\otimes 1\in U_n\otimes_{\mathbf Z_p}\mathcal O$. Applying the identity on $U_n$ and the nontrivial coefficient automorphism of $\mathcal O/\mathbf Z_p$ takes its $\psi^{-1}$ twist to its $\bar\psi^{-1}$ twist, including the change between the two tame idempotents. This map fixes the group elements of $\Gamma$. At a finite character $\chi$, the coefficient automorphism can be extended to fix the values of $\chi$, because they are $p$-power roots of unity and the cyclotomic extension of $\mathbf Q_p$ is totally ramified. It is a $\mathbf Q_p$-linear isomorphism of the underlying representations and preserves the Bloch–Kato finite subspaces by functoriality. Thus $Y_b$ has this same opposite-parity finite specialization property. The pair of inputs at $\chi$ and $\chi^{-1}$ are Tate duals and the characters have the same parity. The local Tate pairing of the two finite parts vanishes. Formula (2.11) of BKO has the same group-ring involution as R20; inverting the test character makes no difference to this argument. Infinitely many such characters imply (1) by Weierstrass preparation in $\mathcal O[[Z]]$. BKO Lemma 3.15 also gives the orthogonality of the two like-signed lines after (3.15).

**Exact first normal derivative.** There are local free bases in which the coefficients on the anticyclotomic axis of $X_a$ and $Y_b$ are $(A_a,0)$ and $(A_b,0)$, respectively, where these $A$ are the genuine Rubin elements on the two coefficient branches, up to units. Here is a compatible choice on the full two-variable ring. Use the local free rank-two modules of the original comparison, on the two Tate-dual branches. Their pairing matrix is invertible: its augmentation modulo the maximal ideal is the perfect finite local Tate matrix, since both residual local invariants and dual invariants vanish and the local free two-column model specializes to $H^1$. On the axis the signed lines are free direct summands by BKO Theorem 2.1 (the proved Rubin local-unit decomposition); their cross-orthogonality follows as in (1), testing any two generators at all opposite-parity characters. Choose a basis $v_+,v_-$ on the first module whose restriction starts with a positive-line generator and whose second vector spans the negative line on the axis. Lift it to the full ring. Take the exact pairing-dual basis with order exchanged on the second module, denoted $w_+,w_-$, so that the matrix is $\bigl(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\bigr)$. On the axis $w_+$ generates the positive line of the second module by the orthogonality just proved and perfectness. At the origin $v_-(0)$ spans the finite line by BKO Lemma 3.15 and its proof; the same holds for the annihilator of $v_-(0)$ on the dual side, namely $w_-(0)$. Thus $v_+(0)$ and $w_+(0)$ are transverse to the respective finite lines.

Let $B_a(Z),B_b(Z)$ be the restrictions to $C=0$ of the second coordinates of $X_a,Y_b$ divided by $C$. Write $\iota_-$ for $1+Z\mapsto(1+Z)^{-1}$. The actual derivative is
$
       Q(Z):=\left.\frac{\mathcal P(C,Z)}{C}\right|_{C=0}
             =B_a(Z)A_b^{\iota_-}(Z)-A_a(Z)B_b^{\iota_-}(Z).                 \tag{2}
$
Indeed $\iota(C)/C=-1/(1+C)$ on the full ring, giving the minus sign. The entire right hand side is independent of the auxiliary basis choices that express it. In particular it involves complementary derivatives of the actual classes, in addition to their known original signed coordinates. For $s_d$ the usual Selmer corank, R20 gives $\operatorname{ord}_Z B_d\ge s_d-2$, and $\operatorname{ord}_Z A_d\ge s_d$: the entire degree-$s_d-1$ vector at the origin is in the finite line, whereas $v_+(0), w_+(0)$ are transverse to it. These bounds allow either coordinate to vanish identically. If both usual primary groups are infinite then $Q(Z)\in Z^6\mathcal O[[Z]]$. Showing that an actual coefficient of $Q$ through degree five is nonzero is sufficient.

**The polar kernel has a single term.** In the strict parameter at the origin one has
$
 B(Y(w))=-\kappa_p w^{-(p+1)}+\text{a regular series}.
$
Indeed $(1-Y(z)/Y(w))/(1-z/w)=(Y(w)-Y(z))(w/Y(w))/(w-z)$ is a regular two-variable unit, equal to one for $z=0$. In characteristic zero the $z^{p+1}$ coefficient of its logarithm has no negative $w$ powers. The full $B$ is integral by R21; comparison of its Laurent principal part therefore survives reduction. Set $L=(p+1)q^2$. At each $\delta$, R21's trace term after the residue theorem, with its minus sign included, is exactly
$
  \operatorname{Tr}_{k/\mathbf F_p}
       \left(\kappa_p [w^{L-1}]\,K(w)\,\frac{A_{I,\delta}\eta_b}{dw}\right).
                                                                            \tag{3}
$
Equivalently this extracts only $[w^p]$ in the fourth absolute Cartier transform of $K A_{I,\delta}\eta_b$, multiplied inside the trace by $\kappa_p$. Here $K$ and the pulled-back forms are regular at $O$, and $q^2=p^4$ is the identity power on $k$. Here the strict parameter is normalized to have tangent $-x/y$, so its invariant differential has constant coefficient one. In characteristic $p$ it is $dw$: differentiating the logarithm equation for $[-p]w=-pw+w^q$ gives $\ell'(w)=(1-pw^{q-1})\ell'([-p]w)$, so $\overline{\ell'}(w)=\overline{\ell'}(w^q)$ and its constant term is one.

**The actual normal moments.** Put $c_0=\overline{(\gamma_c-1)/p}\in\mathbf F_p^\times$ and $a_0=\overline{(\gamma_--1)/p}\in k^\times$ with $a_0^p=-a_0$. For $r=0,\ldots,5$ put
$
 P_r(x,x^p)=\frac{x+x^p}{2c_0}
             \binom{(x-x^p)/(2a_0)}{r}=\sum_{u,v}e_{uv}x^{u+pv}.
$
Its values on $k$ lie in $\mathbf F_p$, and $u+v\le r+1\le6$. The two factors are exactly the coefficient weights $\binom{j_c}{1}\binom{j_-}r$ for the image $1+p[x]\bmod p^2$, where $[x]$ is the Teichmüller lift (with $[0]=0$). In particular these are genuinely the first normal derivatives, as opposed to the zero moments tangent to (1).

Let $\overline F$ be the strict formal addition law and $f_b=d\log R_b/\omega$. Define the Hasse coefficients $H_{m,\delta}(w)=[z^m] f_b(\delta\,\overline F(w,z))$, using the strict-parameter series of $f_b$. For $m=j(q-1)-u-pv$, form
$
 T_{r,\delta}(w)=
 -\delta\sum_{u,v}e_{uv}\sum_{j=1}^{p+1}(-1)^m w^{qm}H_{m,\delta}(w).
$
All these $m$ are positive for the large primes considered. Then the actual coefficient on the axis is
$
 \boxed{\quad
 [Z^r]Q(Z)\bmod p
 =|\Delta|^{-2}\sum_{\delta\in k^\times}\delta^{-p}
       \operatorname{Tr}_{k/\mathbf F_p}
       \left(\kappa_p [w^{L-1}]K(w)T_{r,\delta}(w)\right).
 \quad}                                                                       \tag{4}
$
For the proof one may choose the CRT endomorphism representative at each $\delta,x$ as close to $\delta(1+p[x])$ as desired. In R21 it suffices that these agree mod $p^2$ as action on $P_2$. For the residue comparison with a new choice differing by $p^2$, the finite Hilbert formula still holds; the proof removing $S_a$ can be retained by first keeping multiplicatively coherent representatives from R21 and then comparing at $S_a$. More explicitly, start with multiplicatively coherent choices $\alpha_\delta\alpha_c^{j_c}\alpha_-^{j_-}$ congruent to their respective local arguments mod $p^3$. Replace each by a CRT lift of $\delta(1+p[x])\bmod p^3$, still congruent to one mod the fixed marking orders. At each point of $S_a$ the old and new endomorphism differ by an element of $p^2\mathcal O$, so the difference between the two pullbacks of a regular differential is $O(t^{q^2-1})dt$. This already exceeds the pole bound $Cq$ of R21, independently of the finite-difference argument. Thus no discarded marked residue is restored. With these choices the single germ at $O$ agrees to the precision needed with the local formal action of $\delta(1+p[x])$, since height two makes the discrepancy $O(w^{q^3})$ and $q^3-1>L$. Its action on $w$ is exactly $\delta\,\overline F(w,-xw^q)$ in characteristic $p$. Its differential multiplier is $\delta$. Summing over $x$ with the displayed $\mathbf F_p$-valued weight now gives $T_{r,\delta}$ through degree $L-1$: the finite field sum of $x^{m+u+pv}$ is $-1$ for a positive multiple of $q-1$, and zero otherwise, including exponent zero. The restriction $qm\le L-1$ gives $j\le p+1$ since $u+pv\le6p$ and $p\ge11$. This proves (4). The coefficients $e_{uv}$ are inside the absolute trace, whereas the $\delta^{-p}$ multipliers stay outside.

For computation the first two invariant operators on the fixed Frobenius correction are particularly simple. With $D=\omega^{-1}d$, $T=D^p/p$ as in [R13](R13-integral-double-frobenius-operators-on-the-original-derivation.md), one has on the special fiber
$
             DK=-f_a^q,\qquad TK=-D^{p-1}f_a=f_a^p .
$
Use the characteristic-zero lift $\log(R_a\circ[-p]/R_a^q)/p$ in the $p$-adic completion at the generic point, which is congruent to R21's integral $K$. The chain rule multiplies its order-$p$ derivative on the first term by $(-p)^p$; after dividing by $p^2$ it is zero mod $p$. The second term gives $-D^{p-1}f_a$. This equals $f_a^p$ because $d\log R_a$ is fixed by Cartier and $\omega=dw$ in the strict coordinate, with $(p-1)!\equiv-1$. Integrality of $T$ in R13 permits the congruent lift. In particular $T^jK=(-1)^{j-1}(D^{j-1}f_a)^p$ for $1\le j\le p$, by R13's $T(h^p)=-(Dh)^p$.

No nonzero coefficient of the required degrees for infinitely many primes is asserted here.
