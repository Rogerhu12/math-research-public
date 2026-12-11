# R2028 — One signed adelic coefficient without precision loss and the denominators of canonical ring class points

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-signed-adelic-coefficient-without-precision-loss-and-the-denominators-of-canonical-ring-class-points.md)。以下保留全部证明正文。

# One signed adelic coefficient without precision loss and the denominators of canonical ring class points

Let $A:y^2=x^3+225,\ B:y^2=x^3+2025,\ C:y^2=x^3+25,\ K=\mathbf Q(\lambda)$ with $\lambda=\sqrt{-3}$. Use the actual $C$-source construction of [R1996](../notes/2026-12-11-two-cubic-twists-alternate-on-the-self-cm-orbit-and-the-exact-parity-of-the-nontorsion-old-sums.md), the old paths and scalar $\xi$ in [R2002](../notes/2026-12-11-one-residual-scalar-for-the-complete-self-cm-derivatives-and-the-rank-one-companion.md), and the two split constructions [R2012](../notes/2026-12-11-a-split-auxiliary-determinant-and-the-integral-quotient-in-one-free-companion-module.md) and [R2017](../notes/2026-12-11-the-exact-usual-primary-in-the-first-split-coefficient-of-the-actual-companion-quotient.md). As in R2012 we include the factor $1/6$ in the old sums $W_{A,n},W_{B,n}$. Fix $P_1=(-6,3), P_2=(6,21)$ in the choice allowed by R2002, independent by [the curve certificate](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md), and $Q=(-9,36)$ the fixed rational point on $B$.

For each sufficiently large $p$ there is a single $c(p)\in\mathbf Z_p$, with the following signed formulas. Its reduction is $c_p$ of R2002. The notation at depth $h\ge1$ is $\mathsf Z_h=\mathbf Z/p^h,\ R_h=\mathcal O_K/p^h$. The primes $r$ are inert in $K$, those denoted by $s$ split. Both are prime to $90p$, and in the inert formulas we retain $r\equiv-1\bmod120$. Write $\sigma_t$ for the chosen full auxiliary generator at $t$. Use
$$
  D_t=\sum_{a=0}^{|\,\sigma_t\,|-1}a\sigma_t^a,\qquad
          \theta(p)=\xi c(p).
$$
All equalities of points modulo $p^h$ take place over the corresponding ring class field, with fixed denominators inverted.

* If $p^h\mid r+1$ then
$$
       D_r W_{A,r}=
       \theta(p)\bigl(L_{r,h}(P_1)P_2-L_{r,h}(P_2)P_1\bigr)
                                                  \pmod{p^h}.      \tag{1}
$$
Here $L_{r,h}$ is the row of R2002 with the full local pairing at depth $h$, defined below.
* If $\mathrm{Fr}_{\mathfrak s}|A[p^h]=1$ for a chosen $\mathfrak s\mid s$, so $p^h\mid s-1$, then
$$
       D_s W_{B,s}=6d_s\,\overline{\theta(p)}
                                      \Delta_{s,h}\,Q\pmod{p^h}.   \tag{2}
$$
The cubic factor is $d_s=(\bar\delta_s-\delta_s)/\lambda$, including zero when the character is trivial. The determinant is the singular-first pairing of the two finite $A$ values at depth $h$, as in R2012.
* If $c(p)\equiv0\bmod p^h$, then $D_s W_{B,s}=0\bmod p^h$ for **every** split $s$ with $p^h\mid s-1$, without any Frobenius condition on $A,B,C$.
* The coefficient satisfies the exact equality
$$
                    2v_p(c(p))=\log_p|\Sha(A/\mathbf Q)[p^\infty]|,
                                                                    \tag{3}
$$
with both sides infinite in case of an unbounded primary.

These statements give one element of $\prod_{p\notin S_0}\mathbf Z_p$ for a fixed finite exceptional set $S_0$. They do not identify this element with a rational scalar. We give a consequence for a fixed sequence of rationally divided points in Section 5.

## 1. Integral rows and realization at arbitrary auxiliary depth

Let $S_h=\operatorname{Sel}_{p^h}(A/\mathbf Q)$. As in R2002, restriction and the two idempotents for complex conjugation give
$$
 \operatorname{Sel}_{p^h}(A/K)=R_h\otimes_{\mathsf Z_h}S_h,\qquad
 \operatorname{Sel}_{p^h}(B/K)=R_h Q .
$$
Multiplication by $\lambda$ exchanges the two signs. The second equality uses rank one and finiteness of the usual primary for $B$, excluding the fixed primes of its order and the index of $Q$.

If $p^h\mid r+1$, use the place with $\bar u\in\mathbf F_r,\ u=\sqrt[3]3$, and the same comparison maps as in (14) of R1996. On the two full torsion modules they are mutually inverse anti-isometries, denoted here by $J_{A\to B,r}$ and $J_{B\to A,r}$. They are Frobenius on the reduced curve followed by the stated isomorphism, with square Frobenius $[-r]=1\bmod p^h$. In each case the scalar ratio used for the isomorphism belongs to $\mathbf F_r$, so positive rational Frobenius lines correspond. At this place the $K$-local Galois representation is trivial. Write $a_{r,h}(z)$ for finite evaluation of $z\in S_h$ at arithmetic $r^2$-Frobenius, and $b_{r,h}$ for the analogous value of $Q$. Define
$$
      L_{r,h}(z)=
       \big\langle J_{A\to B,r} a_{r,h}(z),[\lambda]b_{r,h}\big\rangle_r
           \quad\text{in } \mathsf Z_h .                                  \tag{4}
$$
Use the Tate invariant in $p^{-h}\mathbf Z/\mathbf Z$ multiplied by $p^h$, with the singular coordinate first, given by an inertia lift of $\sigma_r$. On coordinates this is a unit times the Weil pairing, with the same scalar for both curves. Indeed it is the scalar cup product of a tame and an unramified character tensored with the Weil pairing of the coefficients. The two rational Frobenius eigensummands are free of rank one over $\mathsf Z_h$, with $\lambda$ exchanging them. The opposite eigensummands pair perfectly. Formula (4) extends $R_h$-linearly in the pairing convention (4) of R2002: for $v\in R_h$, pairing $J_{A\to B,r} a_{r,h}(z)$ with $v b_{r,h}$ gives $\operatorname{coeff}_\lambda(v L_{r,h}(z))$. This uses the antilinearity of the transport and the CM adjoint.

We claim that every functional on $S_h$ occurs as $L_{r,h}$ up to a unit of $\mathsf Z_h$, at infinitely many $r$ with $p^j\mid r+1$ for any prescribed $j\ge h$. The generator-dependent unit may also be absorbed by rescaling the row. Here are the details in the presence of finite summands.

Write $S_h$ as a sum of cyclic groups of orders $p^{h_i}$. With the coefficient **inclusion** of $A[p^{h_i}]$ into $A[p^h]$, each chosen cyclic generator is the inclusion of a primitive class $z_i\in S_{h_i}$. Indeed the groups are the indicated torsion subgroups of the discrete usual Selmer group, since there is no global $p$-torsion. The reductions of these $z_i$ to $A[p]$ are independent, being the bottom elements of the separate cyclic summands. Use the Galois extension
$$
       F=K(H_{90},A[p^j],B[p^j],\mu_{120p^j}).
$$
It is abelian over $K$ by CM. There is an element acting by scalar two on both residual elliptic modules. For example choose by the Chinese remainder theorem a principal ideal with generator one modulo the fixed CM conductors and two modulo $p$. Its CM actions have these residues. The central scalar argument therefore gives injective restriction of the two types of residual classes to $G_F$. The modules $A[p],B[p]$ are absolutely irreducible and distinct over $\mathbf Q$ by R1996, so the joint translation image of the $z_i$ and $Q$ on $G_F$ is the full
$$
                          \bigoplus_i A[p^{h_i}]\ \oplus B[p^h].
$$
Indeed it is full modulo $p$ by the independent-class argument, and then full by Nakayama.

Now prescribe complex conjugation on $F$. Varying a lift by $G_F$ varies the values of the rational classes on its square freely on the positive lines, by $1+\iota$ with $2$ invertible. Prescribe a primitive value of $Q$, and arbitrary values on the $z_i$ at their own depths. Chebotarev gives the indicated primes and places. The transports in (4) on these coordinates are obtained by reduction of the fixed CM isomorphism with $u$ fixed by the prescribed reflection, followed on the rational positive line by the identity. Hence the perfect pairing gives arbitrary values in the required subgroups $p^{h-h_i}\mathsf Z_h$, up to the common unit of the local generator. This proves the claim. The same proof detects a nonzero rational cohomology class outside the Selmer group at fresh primes away from its ramification, by taking its first nonzero residual antecedent through coefficient inclusions. In particular such a class on $B$ and a primitive rational class on $A$ may be detected simultaneously.

## 2. The alternating map has no finite summand

All the squarefree descents at depth $h$ with $p^h\mid r+1$ at each letter are defined with the same $D_r$. Indeed $(\sigma_r-1)D_r=(r+1)-N_r$ and the corresponding auxiliary norm is zero. The full old sum is invariant under the old torus, and there is no ring class $p$-torsion by R1996. Thus inflation–restriction and the Kummer map give unique descent. The finite conditions hold by the same unramified norm test at good places, including the study places, and the fixed local vanishing at bad places. The singular value at $r$ is minus $[(r+1)/p^h]$ times the reduced point before $D_r$. Indeed inertia fixes the reduction of a division point and one subtracts the division of the point difference in the ring class field. The identical factor $-[(r+1)/p^h]$ reads the unramified Kummer value of a lower point since square Frobenius is $[-r]$. The calculation with the two cubic isomorphisms in (13)–(14) of R1996 therefore gives the same finite–singular transports over $\mathsf Z_h$.

Let $\beta_{r,h}$ denote the descended class of $D_rW_{A,r}$. The initial $W_{B,1}$ is torsion by R2012 and is zero in the completion. Hence $\beta_{r,h}$ is in the usual group. Pair the class of $D_rD_tW_{B,rt}$ for two distinct inert letters against $vQ$ with $v=1,\lambda$. The transports and (4) give
$$
               L_{r,h}(\beta_{t,h})+L_{t,h}(\beta_{r,h})=0 .
$$
Also $\beta_{r,h}/\xi$ is rational: the old point identity (7) of R2002 is an identity before reduction, conjugation inverts the generator, and the resulting translation disappears on the invariant point quotient at this depth as well. Explicitly $\bar\xi=-m\xi$, with $\xi=1-\bar m$ if $m\ne1$, and $\xi=\lambda$ if $m=1$.

Consequently there is an $\mathsf Z_h$-linear map
$$
         B_h:S_h^\vee\longrightarrow S_h,\qquad
                  B_h(L_{r,h})=\beta_{r,h}/\xi ,
                     \qquad S_h^\vee=\operatorname{Hom}_{\mathsf Z_h}(S_h,\mathsf Z_h).
                                                                    \tag{5}
$$
For a relation among finitely many rows, test the same linear combination of the outputs against every fresh row. The displayed pairing identity gives zero, hence the output combination is zero by Section 1 and separation by the dual over $\mathsf Z_h$. Every row may be repeated at a different prime up to a unit. This proves the identity for all pairs of input functionals, so the resulting form is alternating.

For a letter available at depth $j\ge h$, the reduction $S_j\to S_h$ induced by multiplication by $p^{j-h}$ on torsion sends $\beta_{r,j}$ to $\beta_{r,h}$ because it is the same Kummer point. By Section 1 those deeper letters already span the input of (5). It follows that
$$
                \operatorname{im} B_h\subset
                    \bigcap_{j\ge h}\operatorname{im}(S_j\to S_h)
                         = S_{\rm div}[p^h],                       \tag{6}
$$
where $S_{\rm div}$ is the maximal divisible subgroup in the usual discrete Selmer group. The equality follows from the structure of a cofinitely generated group. Alternation now shows that $B_h$ kills every functional vanishing on $S_{\rm div}[p^h]$. Thus it factors through the dual of that subgroup, which is a free direct summand after a choice of decomposition. This assertion does not assume absence of finite Tate–Shafarevich classes.

The maps so obtained on the free parts are compatible. Under restriction of functionals from $S_j$ to $S_h$ via the coefficient inclusion, identify $p^{j-h}\mathsf Z_j$ with $\mathsf Z_h$ by division by $p^{j-h}$. With this convention $L_{r,j}$ restricts to $L_{r,h}$. This follows directly from $e_{p^j}(i x,y)=e_{p^h}(x,p^{j-h}y)$ for the inclusion $i$, together with compatibility of the local invariant. The output compatibility above and spanning by the rows prove compatibility on all inputs.

## 3. The divisible part and the determinant

If the usual Selmer corank is at least three then every $\beta_{r,h}$ is zero. We include the strict argument at full depth. Given two distinct inert letters $r,t$, choose a primitive rational vector $v\in S_{\rm div}[p^h]$ with both finite values zero. The two rows on the free subgroup each have one rational coordinate, so Smith form gives such a vector. Suppose the descended two-letter class on $B$ is nonzero. Its rational part or $\lambda$ times its anti-invariant part gives a nonzero rational class on $B$ by restriction and corestriction. Choose a fresh inert letter detecting this rational class and giving a primitive finite value of $v$, by Section 1. Detection of the rational projection implies detection of the original $B$ class since complex conjugation preserves that inert place of $K$. Here the first nonzero residual antecedent remains detected at depth $h$ because the coefficients at the new place are trivial and the evaluation is by coefficient inclusion.

By finite–singular transport the three-letter class on $A$ has nonzero singular value at the new place. The finite values of $v,[\lambda]v$ there span the full finite module. At least one such pairing is nonzero. All other terms vanish by strictness at $r,t$ and the ordinary conditions elsewhere, a contradiction to global reciprocity. Thus all two-letter classes vanish. A nonzero one-letter class would give a nonzero two-letter class at some fresh prime detecting it, proving the assertion.

If the corank equals two, the divisible group is precisely the divisible Mordell–Weil contribution. Its depth-$h$ part has basis $P_1,P_2$ outside the fixed index. By (5)–(6) and alternation, in this basis $B_h$ is specified by a single element of $\mathsf Z_h$ with the sign convention of (1). Compatibility gives a unique inverse limit $c(p)\in\mathbf Z_p$. For corank at least three put $c(p)=0$, also uniquely determined by (1) since the rows can be prescribed on the two point submodule. This proves (1), including the identification modulo $p$ with R2002. The descended Kummer equality indeed gives the point equality by restricting to the ring class field and using injectivity of the point Kummer map there.

## 4. The split row, including failure of the active condition

Take $s$ split with $p^h\mid s-1$. Throughout this section suppose either $\mathrm{Fr}_{\mathfrak s}|A[p^h]=1$ or $c(p)=0\bmod p^h$. There is no assumption about the $B$ eigenvalues at this prime. We show that the actual derivative
$$
                    D_s W_{B,s}\rightsquigarrow u_s Q
                                  \quad (u_s\in R_h)               \tag{7}
$$
descends into the usual group. Indeed $N_sW_{B,s}=0$ in the completion by the initial torsion and the split norm. At each place above $s$ the derivative has singular coordinate minus $[(s-1)/p^h]$ times the reduction of the point before the derivative. The latter reduces to a cubic multiple of the inverse Frobenius of the initial $B$ point by the étale-quotient calculation (5) of R2012 with the second isomorphism. Its contribution is zero, clearing fixed prime-to-$p$ torsion first. At other places the usual conditions hold as before. This proves (7) even if the local $H^1$ on $B$ is nonzero.

Take an additional inert $r$ and let $P=D_rW_{A,r}$. Write $\rho=\mathrm{Fr}_{\mathfrak s}$ on the lower ring class field and $\delta=\delta_s$. The norm on the mixed $A$ point with $D_r$ applied is
$$
                        (a_s(C)-\bar\delta\rho-\delta\rho^{-1})P .
$$
This is zero modulo $p^h$ in both cases. In the first case $P$ is invariant modulo $p^h$ and $a_s(C)=\bar\delta+\delta\bmod p^h$, by the CM Frobenius identity of R2012. In the second case $P=0\bmod p^h$ by (1). Thus $D_sD_rW_{A,rs}$ descends. The singular value at $r$ is $J_{B\to A,r}(u_s b_{r,h})$.

In the first case the calculation at a split place in Section 3 of R2012 is valid with $p^h$ throughout. Namely choose $H_{\rm div}$ with $p^h H_{\rm div}=P$ and $V_\pm$ in the lower field satisfying $p^h V_\pm=(\rho^{\pm1}-1)P$. Their reductions are $F_s^{\pm1}\bar H_{\rm div}-\bar H_{\rm div}\mp x$ with $x=\beta_{r,h}(\mathrm{Fr}_{\mathfrak s})$, since the Frobenius action on the torsion is trivial. The coefficient of $\bar H_{\rm div}$ cancels by
$$
                      a_s(C)-\bar\delta F_s-\delta s F_s^{-1}=0
$$
on the reduced point group. This gives singular value $(\bar\delta-\delta)x$, and the formula with the roots exchanged at the conjugate place. Pairing against $[v]P_i$ with $v=1,\lambda$ gives, exactly as in (12)–(13) of R2012, writing $L_i=L_{r,h}(P_i)$,
$$
   \operatorname{coeff}_\lambda(vu_s)L_i=
       (\bar\delta-\delta)(\bar v\theta(p)-v\overline{\theta(p)})
                                           \,\Delta_{s,h}L_i .
$$
The two split singular coordinates are compared by minus conjugation because the auxiliary generator inverts, and the finite coordinates by conjugation. The two transports at $r$ are inverse anti-isometries with the same scalar cup unit. Choose the inert row so $L_1$ is a unit by Section 1. The two displayed scalar equations give (2).

In the second case choose $H_{\rm div}$ in the lower field itself with $p^h H_{\rm div}=P$, using (1). No invertibility of $F_s-1$ or divisibility of $a_s(C)-\bar\delta-\delta$ is needed. The reduction of the negative division of the inertia difference now gives
$$
   -(s-1)\delta F_s^{-1}\bar H_{\rm div}+
                 (a_s(C)-\bar\delta F_s-\delta F_s^{-1})\bar H_{\rm div}=0 .
$$
This is the same Frobenius identity, and also holds at the conjugate place. Global reciprocity against the same $[v]P_1$ at a unit row forces $u_s=0$. Thus the inactive-prime assertion holds at the stated depth.

To prove (3), choose at each depth $h$ an active split $s$ with $\delta_s\ne1$ and $\Delta_{s,1}\ne0$, as provided by R2017. Its determinant $\Delta_{s,h}$ is a unit by compatibility of the pairing and of the Kummer values. For the first coefficient $a_{s,h}$ of the actual quotient, the norm calculation in R2012 gives
$$
                     u_s=-(a_s(A)+1)a_{s,h}\quad\bmod p^h .
$$
Indeed on the full cyclic $p$-group of order $m=p^{v_p(s-1)}$ the first derivative times $\sigma-1$ is $m-N$ with $N$ the group norm. Modulo $p^h$ the higher powers of $\sigma-1$ in the quotient therefore disappear, and $N U'_s=(a_s(A)+1)Q$. The factor $a_s(A)+1$ is three modulo $p^h$, so
$$
                    a_{s,h}=-2d_s\bar\xi\,c(p)\,\Delta_{s,h}.
$$
Equation (2) of R2017 applied at arbitrarily large $h$ gives (3).

## 5. A sequence of actual points independent of the study prime

Fix the auxiliary generators and initial lines once at all rational auxiliaries, independently of the study prime. Let $t$ range over the inert $r\equiv-1\bmod120$ and all split $s$, excluding $2,3,5$. Write $W_t=W_{A,r}$ or $W_{B,s}$ respectively and $D(t)=A$ or $B$. Put
$$
           V_t=\frac{D_t W_t}{|\,\sigma_t\,|}
                \quad\text{in } D(t)(H_{90t})\otimes\mathbf Q .
$$
The fixed torsion statement in R2012 and the zero inert norm give $N_t W_t=0$ in the rational space. Consequently
$$
             (\sigma_t-1)V_t=W_t,\qquad N_t V_t=0 .
$$
These two conditions specify the point uniquely in the rational space. Let $b(t)$ be its positive denominator in the torsion-free quotient of the actual Mordell–Weil group, the least integer clearing its lattice coordinates. This denominator is independent of the choice of a generator. At each $p$ the least exponent needed to make $p^a V_t$ integral is the least exponent for $p^a W_t$ to be in the image of $\sigma_t-1$ on the norm-zero lattice, by uniqueness. A different generator gives the same image. A change of starting line acts by an Artin translation and preserves the lattice and the norm.

Outside a fixed finite set $S_0$, the prime supports have the exact equalities
$$
 \begin{split}
 \bigcup_{r}\{p\notin S_0:p\mid b(r)\}
      &=\{p\notin S_0:c(p)\ne0\}\\
      &=\bigcup_{s}\{p\notin S_0:p\mid b(s)\}.
 \end{split}
$$
Indeed for $p\nmid |\,\sigma_t\,|$ integrality is automatic, and for the full exponent $p^h\parallel |\,\sigma_t\,|$ equations (1) and (7) and the inactive-prime assertion give integrality whenever $c(p)=0$. For $c(p)\ne0$ take arbitrarily large $h>v_p(c(p))$. Use an inert unit row on $P_1$, or an active split letter with unit determinant and nontrivial cubic action. Equations (1) and (2) show that the point derivative has truncated divisibility exactly $v_p(c(p))$ at that depth. The rational point submodules remain primitive upon restriction by absence of ring class $p$-torsion and the Kummer restriction isomorphism onto cohomology invariants. Hence the denominator valuation is at least $h-v_p(c(p))$ and is unbounded in each family.

This gives a fixed sequence of norm-zero solutions of point difference equations. The remaining step in this approach is to prove that their denominators involve infinitely many distinct primes.
