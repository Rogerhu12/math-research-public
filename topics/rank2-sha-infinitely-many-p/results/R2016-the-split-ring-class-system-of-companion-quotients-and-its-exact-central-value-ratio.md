# R2016 — The split ring class system of companion quotients and its exact central value ratio

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-split-ring-class-system-of-companion-quotients-and-its-exact-central-value-ratio.md)。以下保留全部证明正文。

# The split ring class system of companion quotients and its exact central value ratio

Use the notation of [R2012](../notes/2026-12-11-a-split-auxiliary-determinant-and-the-integral-quotient-in-one-free-companion-module.md). Thus
$$
 K=\mathbf Q(\sqrt{-3}),\qquad
 A:y^2=x^3+225,\qquad B:y^2=x^3+2025,\qquad C:y^2=x^3+25.
$$
Use the two marked systems with sources $C,A$ and common target $B$ in [R1996](../notes/2026-12-11-two-cubic-twists-alternate-on-the-self-cm-orbit-and-the-exact-parity-of-the-nontorsion-old-sums.md) and [R2011](../notes/2026-12-11-exchanging-the-cm-source-and-target-and-comparing-the-two-cyclic-point-indices.md). Keep their original fixed maps and paths, including the scalar $v^{-1}$ on the exchanged $B$ map. Let $p$ be any sufficiently large study prime.

Take any finite set $S$ of different rational primes $s$ of the split type in R2012. In particular $s$ splits in $K$, arithmetic Frobenius at a chosen $\mathfrak s\mid s$ fixes $A[p]$, and the cubic action $\delta_s$ on $t_1:C\to A$ is nontrivial. Let
$$
 n=\prod_{s\in S}s,\qquad m_s=p^{v_p(s-1)},\qquad
 L_S\subset H_{90n}
$$
be the maximal $p$-subextension over $K$, and $G_S=\operatorname{Gal}(L_S/K)=\prod_{s\in S}G_s$ with $|G_s|=m_s$. This product decomposition follows from the marked order sequence in R2012 using $p\nmid h_{90}$. Write $\mathcal R=\mathcal O_K\otimes\mathbf Z_p$. As there, keep the full old sum divided by six, and sum over the prime-to-$p$ part of each auxiliary group. Denote the two results in $B(L_S)\otimes\mathbf Q$ by $U_S$ for source $C$, and $U'_S$ for source $A$. They belong to the completed point group at $p$. The indexing at an empty set gives $U_\emptyset=0,\ U'_\emptyset=Q=(-9,36)$.

We prove
$$
 \begin{split}
 & B(L_S)\otimes\mathbf Z_p=\mathcal R[G_S]\,U'_S
       \quad\text{freely},\qquad \Sha(B/L_S)[p]=0,\\
 & U_S=\Theta_S U'_S,\qquad
                 \Theta_S\in K[G_S]\cap\mathcal R[G_S].
 \end{split}                                                     \tag{1}
$$
Choose compatible lines as letters are added. For $s\in S$ write $\rho_s$ for arithmetic Frobenius of $\mathfrak s$ on $L_{S-\{s\}}$. The projection omitting $G_s$ satisfies
$$
 \operatorname{pr}_{S-\{s\}}\Theta_S=
   \frac{a_s(C)-\delta_s\rho_s-\bar\delta_s\rho_s^{-1}}
        {a_s(A)-\bar\delta_s\rho_s-\delta_s\rho_s^{-1}}\,
                              \Theta_{S-\{s\}}.                  \tag{2}
$$
The denominator is a unit. In particular $\Theta_S$ modulo $p$ lies in the $|S|$-th power of the augmentation ideal.

For a complex character $\chi$ of $G_S$, write $\chi(\mathfrak l)=\chi(\mathrm{Fr}_{\mathfrak l})$ with arithmetic Frobenius at unramified ideals. Write $\psi_D$ for the CM character of $D=A,B,C$ in the same arithmetic convention, with the embedding of the CM coefficients used for the isomorphisms. Use the primitive Hecke $L$-functions over $K$. For every character nontrivial on **each** $G_s$ one has
$$
 \begin{gathered}
 L'(\bar\psi_B\chi,1)\ne0,\qquad L(\psi_C\chi,1)\ne0,\\
 \boxed{\displaystyle\quad
 |\Theta_S(\chi)|^2=D_0\,\frac{L(\psi_A\chi,1)}{L(\psi_C\chi,1)} .
 \quad}
 \end{gathered}                                                    \tag{3}
$$
The positive real constant $D_0$ is fixed independently of all auxiliary choices and $p$. Its expression below implies that with the two $L$-values divided by the respective fixed CM periods, the new constant is a nonzero algebraic number. No choice of a square root in a product of character fields is required.

## 1. The common free module

The two isomorphisms into $B$ have Frobenius multipliers $\bar\delta_s,\delta_s$, respectively. Subtracting the two horizontal branches as in (4) of R2012, the norm forgetting $s$ acts on the lower points by the numerator and denominator operators of (2), respectively. Summing the prime-to-$p$ factors first is legitimate by commutativity. The transports become $\rho_s,\rho_s^{-1}$ on the lower field. The two operators have augmentations $a_s(C)+1$ and $a_s(A)+1$, respectively zero and three modulo $p$ by (7) of R2012. In a group algebra of a finite $p$-group the second operator is therefore a unit in each coefficient factor. The full norm of $U'_S$ to $K$ is $\prod_s(a_s(A)+1)Q$. That of $U_S$ is zero.

As in Section 5 of R2012 the invariants of $\operatorname{Sel}_p(B/L_S)$ under $G_S$ are exactly $(\mathcal R/p)Q$. Indeed the same unramified norm argument detects the local conditions away from the new split primes, with fixed local vanishing at the bad primes. The local $H^1$ over $K$ vanishes at both places of every new prime since neither eigenvalue on $B[p]$ is one. Ring class torsion of order $p$ is absent. The same argument applied to $C$ gives
$$
                        \operatorname{Sel}_p(C/L_S)=0 .          \tag{4}
$$
For $C$ the two eigenvalues at a new prime are the two nontrivial cube roots modulo $p$. Its base Selmer group over $K$ is zero by R2011, and a nonzero module in characteristic $p$ over a finite $p$-group has nonzero invariants.

For $B$ the dimension over $\mathbf F_p$ of the entire Selmer module is at most $2|G_S|$. Indeed its linear dual is generated by two elements by Nakayama applied to its coinvariants. Conversely the homomorphism from two copies of the regular module sending their respective generators to $U'_S,\sqrt{-3}\,U'_S$ modulo $p$ is injective. A nonzero kernel would have invariants, and the two norm vectors have independent images by the norm calculation. This proves the first line of (1) by Kummer, Nakayama and absence of $p$-torsion as in R2012. These same generators are a basis over $\mathbf Q$ on taking all translates, by equality of ranks and linear independence over $\mathbf Q_p$. Thus the unique quotient $\Theta_S$ belongs to both rings in (1). Applying the norm to this equality proves (2).

In characteristic $p$ put $T_s=\sigma_s-1$ for a generator $\sigma_s$. The ring is the polynomial ring in those variables modulo $T_s^{m_s}$. By induction using (2), every projection forgetting one variable is in augmentation degree at least $|S|$. The kernel of all such projections together is the ideal generated by $\prod_s T_s$, proving the asserted order. This allows nonzero coefficients with repeated variables at degree $|S|$.

## 2. Separation of the two CM eigenspaces

Fix the complex embedding on the coefficients. Let $\omega$ be the Galois character with values in $\mu_3$ giving the multiplier of $t_1:C\to A$, so $\psi_A=\omega\psi_C,\ \psi_B=\omega^2\psi_C$ on arithmetic Frobenius. For the original $B$ isomorphism the character is $w_C=\omega^2$, and for the exchanged one it is $w_A=\omega$.

Write $H=H_{90n}$ and let $Y_D(y_{D,n})$ be the actual marked source point on $D=C,A$ before twisting. Form the complex point vectors
$$
  V_D(\chi)=\sum_{g\in\operatorname{Gal}(H/K)}
                  w_D(g)\chi(g)^{-1}gY_D(y_{D,n}).
$$
Here the roots of unity in the sum are ordinary complex coefficients. Denote by $e,\bar e$ the two CM idempotents on point spaces tensored over $\mathbf Q$ with $\mathbf C$, where $e$ gives the chosen embedding. In the corresponding $B$ space put
$$
       U_S[\chi]=\sum_{a\in G_S}\chi(a)^{-1}a U_S
$$
and likewise for $U'_S$. Write $t_C,t_A$ for the unscaled isomorphisms from $C,A$ to $B$, respectively. Then
$$
              e U_S[\chi]=t_C eV_C(\chi),\qquad
         e U'_S[\chi]=v^{-1}t_A eV_A(\chi).                       \tag{5}
$$
Indeed each old and auxiliary term occurs with its actual transport. The product of the old finite torus with the auxiliary groups maps onto the ring class group with kernel of order six. The fixed division by six accounts for exactly these repetitions. Moving the isomorphism out of each $g$ term gives the CM endomorphism with multiplier $w_D(g)$, which on $e$ is that ordinary coefficient. There is no other averaging in (5).

We claim $\bar e V_D(\chi)=0$ for both sources. This component is obtained by the same calculation using the other cubic isomorphism, to $A$ from $C$, or to $C$ from $A$. Its Galois multiplier is $\bar w_D$, which acts on $\bar e$ by $w_D$. For the first case the old sum is identically zero on these lines by (9) and (10) of R1996. In fact the degree $n$ of the auxiliary isogeny multiplies the old pairing by $n\equiv1\bmod3$, since every prime here splits in $K$. The component argument of (9) uses this sign alone, and the commuting transported isogenies give (10) just as for inert lines. Thus the original $A$ projection vanishes before the auxiliary character is applied. In the second case the relevant trace is a point over $L_S$ on $C$ before applying the character, and (4) gives $C(L_S)\otimes\mathbf Q=0$. This proves the claim without requiring a component argument at the exchanged level.

Use the Hermitian norm from the Néron–Tate polarization. It is preserved by the isomorphisms and scaled by $|v|^{-2}$ under multiplication by $v^{-1}$. Since $U'_S$ freely generates over $K[G_S]$, each $e U'_S[\chi]$ is nonzero. From (1) and (5),
$$
          \|V_A(\chi)\|^2>0,\qquad
       |\Theta_S(\chi)|^2=|v|^2
                         \frac{\|V_C(\chi)\|^2}{\|V_A(\chi)\|^2}. \tag{6}
$$
This projection step is needed because the height formula a priori sees both CM components.

## 3. A split place of the support

Here use Yuan–Zhang–Zhang, *The Gross–Zagier formula on Shimura curves* (2013), Theorem 1.2, in the conventions of [W. Zhang, *The Birch–Swinnerton-Dyer conjecture and Heegner points* (2013), §§3.4–3.8, Theorem 3.2 and (3.8)](https://math.mit.edu/~wz2113/math/online/CDM2013%20final.pdf). Use the same fixed maps, dual polarizations and finite torus embeddings as in R1996 and R2011. We compute the normalized local integral divided by the vector pairing, with split units of mass one. Any common change of Haar convention cancels in (6).

At a prime $s$ of the support of $\chi$, the character on the split torus is ramified on its unit group and trivial on the first principal units. The new line moves the spherical vertex one step off the apartment. For the spherical matrix coefficient at distance $k$ write $\phi_k$, with $\phi_0=1$. Put $a=a_s(D)$. The adjacency recurrence gives
$$
                  \phi_1=\frac{a}{s+1},\qquad
                  \phi_2=\frac{a^2-s-1}{s(s+1)}.
$$
On a torus valuation shell $j\ne0$ the distance between the moved vertex and its translate is $|j|+2$ independently of units. Its integral is zero by the nontrivial character on units. These shell integrals are absolutely summable by the spherical recurrence and $|a|\le2\sqrt s$. In the unit shell the vertex is fixed by the fraction $1/(s-1)$ of units with ratio one modulo $s$. The remaining vertices have distance two. Thus the raw integral equals
$$
                \frac{1-\phi_2}{s-1}
                    =\frac{(s+1)^2-a^2}{s(s^2-1)} .
$$
The primitive twisted local $L$-factor is one, since both split characters ramify. The remaining normalization (3.7) is
$$
       \frac{L_s(1,\eta_K)L_s(1,\pi_D,\operatorname{Ad})}{\zeta_s(2)}
       =\frac{1+s^{-1}}{1-s^{-1}}\,
                              \frac{s^2}{(s+1)^2-a^2}.
$$
Indeed the two nontrivial adjoint Satake parameters sum to $a^2/s-2$ and have product one. The normalized integral therefore equals
$$
                                  \frac{s}{(s-1)^2}                \tag{7}
$$
for both sources. This is an exact cancellation before the period comparison, even when $(s+1)^2-a^2$ is divisible by the study prime.

## 4. The quotient of the primitive values

At $2,3,5$ the old toric characters remain unchanged. An extra unramified anticyclotomic character of odd order is trivial on the whole torus there, since two and five are inert and the square of a ramified uniformizer at three may be taken rational. The old integrals for the specified maps and paths are nonzero by the local character projections in Sections 1–3 of R1996 and Section 2 of R2011. At other places away from $S$ the normalized unramified local factors are one, and the infinite normalizations are common. The Hodge-class normalization of the test agrees in the rational point space with the cusp normalization, as in R2011. The probabilities in the period formula divide both $V_D(\chi)$ by the same $[H:K]$, by the marked stabilizers.

For precision about the twists, the Galois weight in $V_D(\chi)$ is $w_D\chi^{-1}$. Geometric reciprocity in the cited formula turns this into $w_D^{-1}\chi$ on ideals with our arithmetic notation. The two factors of the base-change $L$-function, at the classical weight-two argument, are consequently
$$
 \begin{array}{c|cc}
   D &\text{first character}&\text{second character}\\ \hline
   C&\psi_A\chi &\bar\psi_B\chi\\
   A&\psi_C\chi &\bar\psi_B\chi .
 \end{array}
$$
This follows by multiplying $\psi_D,\bar\psi_D$ by the same $w_D^{-1}\chi$.

Each new split twist preserves the central sign of each individual Hecke $L$-function. To see this, in the unitary normalization the two local characters at the split places are inverse, also after twisting. With the same rational additive character their epsilon factors multiply to the character at $-1$, which is one both before and after the twist. This is the local functional equation applied twice, equivalently the Gauss sum of a character times the Gauss sum of its inverse. At old places the extra character is trivial as above. The untwisted signs for $A,C,B$ are $+,+,-$, respectively. Thus the two derivatives of the Rankin products are the indicated first central values multiplied by the common $L'(\bar\psi_B\chi,1)$. The positivity of the second norm in the denominator of (6) forces both $L(\psi_C\chi,1)$ and $L'(\bar\psi_B\chi,1)$ to be nonzero.

Explicitly let $b_D$ be the global pairing of the fixed map with its polarized dual in the cited theorem multiplied by the product at $2,3,5$ of the normalized local integrals divided by the corresponding vector pairings. Use the indicated weights for the two sources. Then in the same normalization
$$
       D_0=|v|^2\,\frac{b_C}{b_A}\,
                     \frac{L(1,\pi_A,\operatorname{Ad})}
                          {L(1,\pi_C,\operatorname{Ad})}.
$$
Common archimedean factors cancel. Equations (6), (7) and the height formula give (3), even when the numerator value is zero. The $b_D$ are positive and algebraic. The global pairing is the fixed degree divided by the volume in Remark 18 of the cited survey. The local terms are nonzero norms of compact torus projections up to positive algebraic normalizing factors. They are finite sums on the fixed algebraic newvector representations, as also in (3.6)–(3.7) there.

Finally the adjoint values are the common quadratic $L(1,\eta_K)$ times the CM values $L(\psi_D^2,2)$ in the arithmetic normalization. This follows by decomposing the adjoint of the two-dimensional induction into the quadratic character and the induction of $\psi_D/\bar\psi_D$, where $\psi_D\bar\psi_D=\mathbf N$. The latter critical values are nonzero algebraic multiples of the corresponding periods squared by the CM critical value formula used in [R1944, Section 1](../notes/2026-12-11-one-rational-three-torsion-reference-and-the-exact-usual-ideal-at-both-types-of-study-prime.md), see [Bannai–Kobayashi, *Algebraic theta functions and the p-adic interpolation of Eisenstein–Kronecker numbers* (2010), Corollary 2.11](https://arxiv.org/pdf/math/0610163) for algebraicity. Nonvanishing is the usual nonvanishing at one for the nontrivial unitary Hecke character. The period ratios are algebraic since the curves are isomorphic over $\overline{\mathbf Q}$ with fixed algebraic differentials. This proves the assertion about the fixed constant.

Formula (3) is for full support. For characters missing a letter one must first apply (2), retaining its two horizontal terms. Nothing here forces a first augmentation coefficient of $\Theta_S$ to survive modulo $p$.
