# R15：原二、三阶 Mellin 矩首位的固定标记算子公式

**已证明（中间结论）。** 2026-12-03。只证明原首位的精确公式；右侧在无穷多个研究素数上非零仍未证明。

Use [R13, the integral double-Frobenius identity](R13-integral-double-frobenius-operators-on-the-original-derivation.md) and [R14, the fixed marked functions](R14-fixed-characteristic-zero-functions-for-all-marked-cartier-polynomials.md). Thus $D,T=D^p/p,S=(T^p-D)/p,\ U_a=T^{p-1}D^{p-1-a}$ act on the original curve $E$; on $G=E^\natural$ write $V=\partial_u,\ \mathcal D=D-xV$, and take the *characteristic-zero* marked functions $F_a$ there. Write $a_p=\mathscr C(x\omega)/\omega\in\mathbf F_p^\times$. Choose any lift $\widetilde a_p\in\mathbf Z_p$. The invariant operator
$
                       \mathcal J=(\mathcal D^p-\widetilde a_p V)/p
$
is integral by the restricted-power calculation $\mathcal D^{[p]}=a_pV$ (R10). All its applications below are on integral germs and take place before reduction. $e_G$ is the group identity in the smooth origin fiber; in particular every $F_a$ is regular there. For large enough inert $p$,
$
      \frac{M_f''(0)}p
       \equiv-\frac1{2a_p^2}
          \left(\mathcal J^2\mathcal D^{p-1} F_2(e_G)\right)^p\bmod p .
                                                                          \tag{1}
$
If $M_f''(0)=0$, then also
$
      \frac{M_f'''(0)}{p^2}
       \equiv-\frac1{6a_p^3}
          \left(\mathcal J^3\mathcal D^{p-1} F_3(e_G)\right)^p\bmod p .
                                                                          \tag{2}
$
Here the $p$th power is on the reduced value, including the fixed coefficient field. The formulas are independent of the chosen $\widetilde a_p$. Neither asserts that its right side is nonzero.

## The primitive test kills the lower operator terms

Put $N=p^2-1$, $\eta=\Omega^N/p^p,\ C=N^{-1}\log_p\eta,\ I_s=\mu(1_{\mathcal O^\times}(C+\log\langle x\rangle)^s)$. Take $s=1,2,3,\ A\ge s,\ J=4(A+3)$, and omit primes up to $sJ+1$ as well as the fixed bad primes. Modify the integral test polynomial to
$
 P(Y)=(L_J(Y-1)/N)^s-(L_J(-1)/N)^s(1-Y)^J,\qquad
 L_J(X)=\sum_{k=1}^J(-1)^{k+1}X^k/k .
$
Its constant coefficient is zero, and it vanishes to exact order $s$ at $Y=1$. On each enlarged unit disk $v(x-a)\ge1/2$, $v(\eta x^N-1)\ge1/2$, so the extra subtracted term has Gauss valuation at least $J/2$. The level-one centered-moment bound in the double reciprocity calculation loses at most one on integration over the unit classes. The logarithm truncation has the same proved precision $A$. Thus
$
   I_s\equiv\sum_{j=1}^{sJ} b_j(1+p^{Nj-1})p^{-pj}D^{Nj}f(O)\pmod {p^A},
              \qquad b_j=[Y^j]P(Y).
$
This uses the exact complete-unit identity $\mu|_{p\mathcal O}=-p^{-1}[-p]_*\mu$ and $\eta^j=\Omega^{Nj}/p^{pj}$, so the Euler factor comes from the actual unit projection. By double-Frobenius (2), $p^{-pj}D^{Nj}$ costs at most one $p$ on integral germs; hence the extra Euler term has valuation at least $Nj-2\ge A$ for sufficiently large $p$. All $b_j$ are integral.

The coefficient of $p^{a-1}S^a U_af(O)$ after this substitution is
$
       \sum_{j\ge a+1}b_j\binom{j-1}{a}=[X^a]\frac{P(1+X)}{1+X}.
$
It vanishes *exactly* for $a<s$ and equals $N^{-s}$ for $a=s$. Terms $a>s$ have valuation at least $s$. We obtain
$
               N^s I_s/p^{s-1}\equiv(S^s U_s f)(O)\pmod p.               \tag{3}
$
Taking $A=s$ suffices. In particular no marked-function lifts to successively higher precision are needed in order to transfer this first digit.

## Transfer of the final operator

Let $\kappa:E_{\mathbf F_p}\longrightarrow G_{\mathbf F_p}$ be the group map $(FX,-g(X))$ of the fixed-function lemma. A distribution of finite order supported at the identity defines an invariant differential operator, and its pushforward by a group homomorphism acts on the target by applying the source operator to pullbacks of translates and evaluating at the source identity. This defines it also for $\kappa$, which is not a covering of $G$. Its multiplicative rule is the coproduct rule for invariant operators. Write $K=\kappa_*S$. On functions of fiber degree $<p$,
$
          \kappa_*D=-a_pV,\qquad \kappa_*T=-\mathcal D,\qquad
                                K=-\mathcal J+\beta_p V                   \tag{4}
$
for a scalar $\beta_p\in\mathbf F_p$. The first two identities follow from $Dg=a_p,\ Tg=-x^p$ and the fixed-function lemma on $\kappa^*$. The meromorphic identities there on all base coefficients and low powers of $u$ imply equality at the identity for every regular germ of this type by using the smooth fiber chart. Translation on $G$ preserves the bound on fiber degree, proving them on all target translates. In particular these operators preserve the fiber-degree filtration. The same preservation for $K$ follows directly by pulling back a translated polynomial in the target fiber coordinate: varying that coordinate only translates its polynomial argument.

Here are details of the last identity. Set $\Gamma(A,B)=((A+B)^p-A^p-B^p)/p$, an integral polynomial in commuting operators. In the integral product formula for $T$, $\Delta T=T_1+T_2+C_0,\ C_0=\Gamma(D_1,D_2)$, with subscripts for the tensor slots. Thus the reduced coproduct of $S$ minus its two primitive terms is the reduction of
$
   \Gamma(T_1,T_2)+\Gamma(T_1+T_2,C_0)+C_0^p/p .
$
The apparent denominator in the last term causes no extra contribution. Its multinomial terms involving at least two different $D_1^iD_2^{p-i}$ have coefficient divisible by $p$ before division, and total $D$-degree $p^2$, hence reduce to zero since $D^p=0$ in each slot. For the pure terms $D_1^{ip}D_2^{(p-i)p}/p$ use $D^p=pT$, leaving a factor $p^{p-1}$. In the second displayed term every monomial has a $C_0$, whose pushed-forward factors require at least $p$ total vertical differentiations, by $\kappa_*D=-a_pV$. Such terms vanish on any product of two functions whose fiber degrees sum to $<p$. All operators commute with each other and with vertical translations. Therefore on these products only $\Gamma(-\mathcal D_1,-\mathcal D_2)=-\Gamma(\mathcal D_1,\mathcal D_2)$ remains. On the other hand the reduced nonprimitive part of the product formula for $\mathcal J$ is $+\Gamma(\mathcal D_1,\mathcal D_2)$. Hence $K+\mathcal J$ obeys the ordinary Leibniz rule on products of total fiber degree $<p$. Locally use arbitrary regular base functions and the fiber coordinate as generators: its restriction is an ordinary derivation there, determined by its action on these generators; these local derivations glue and are invariant under translation. To spell out the order-one conclusion, apply the Leibniz rule first to arbitrary base functions to determine the base vector, then to $h u^j,\ 1\le j<p$, to determine the vertical vector. Translation invariance of this order-one vector follows by translating these same generators; the transition and translation laws in the fiber are affine.

Finally $\kappa\circ[i]=[-i]^\natural\circ\kappa$, since $g(iX)=ig(X)$. On $E$, $[i]_*$ has eigenvalue $i$ on $S$, from $q\equiv1\bmod4$. On $G$, $[-i]^\natural_*$ has eigenvalues $-i,i$ on $\mathcal D,V$; it has eigenvalue $i$ on $\mathcal J$ since $p\equiv3\bmod4$. The invariant derivation $K+\mathcal J$ can therefore have only a vertical component, proving (4). This argument does not identify the two higher-order operators on arbitrary powers $u^k,\ k\ge p$.

By fixed-function (4), evaluation at $O$ and Frobenius semilinearity now give
$
 (S^s U_s f)(O)=\frac{(-1)^{s+1}}{s!\,a_p^s}
       \big((-\mathcal J+\beta_pV)^s\mathcal D^{p-1}F_s(e_G)\big)^p
               \quad\text{in the residue field}.                         \tag{5}
$
The group law ensures $\kappa^*$ intertwines invariant operators with their pushforwards, and $\kappa(O)=e_G$. Preservation of fiber degree justifies iterating (4) here.

The vertical ambiguity disappears on the indicated actual jets. For $s=0$, $\mathcal D^{p-1} F_0(e_G)=-f(O)^p=0$. For $s=1$, the actual $I_1=0$ by the exact rank-two zeroth and first vanishings, and (3)–(5) imply $\mathcal J\mathcal D^{p-1}F_1(e_G)=0$ in the residue field, using $VF_1=F_0$. Now expand (5) by the binomial theorem, using $VF_a=a F_{a-1}$ and commutation of the invariant operators. For $s=2$ all terms with a vertical differentiation vanish by the cases just proved. If $M_f''(0)=0$, the $s=2$ evaluation likewise vanishes and all terms with a vertical differentiation vanish for $s=3$. Since $N^2 I_2=M_f''(0)$ and $N^3 I_3=M_f'''(0)$ in the latter case, (3)–(5) yield (1) and (2) with the indicated signs. Changing $\widetilde a_p$ just alters the same vertical ambiguity.

Equivalently, each displayed $\mathcal J^s\mathcal D^{p-1}$ evaluation before reduction can be computed as
$
 \frac1{p^s}\sum_{k=0}^s\binom sk (-\widetilde a_p)^{s-k}
           \frac{s!}{k!}\,
           \mathcal D^{(k+1)p-1} F_k(e_G).
$
The *combination* is integral. This involves only linear-weight derivatives of fixed marked functions; its quadratic predecessor for the original 137 branch, expressed through mixed Hecke values, already appears in R1082's three-mixed-Gaussian-critical-values result. A single nonzero complex summand, a nonzero $a_p$, or the mere existence of the fixed functions $F_k$ supplies no lower bound on the frequency with which the marked residue in (1) or (2) is nonzero. In particular these same formal identities apply to higher-rank twists.

