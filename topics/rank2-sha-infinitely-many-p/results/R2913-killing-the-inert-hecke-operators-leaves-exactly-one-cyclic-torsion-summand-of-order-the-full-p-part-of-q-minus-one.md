# R2913 — Killing the inert Hecke operators leaves exactly one cyclic torsion summand of order the full p-part of q minus one

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-killing-the-inert-hecke-operators-leaves-exactly-one-cyclic-torsion-summand-of-order-the-full-p-part-of-q-minus-one.md)。以下保留全部证明正文。

# Killing the inert Hecke operators leaves exactly one cyclic torsion summand of order the full p-part of q minus one

Use $K=\mathbf Q(\sqrt{-3})$, $g=\theta(\Omega)$ and the scalar Artin prime $q$ of [the nonliftable class](../notes/2026-12-13-one-nonliftable-weight-one-class-at-first-power-level-gives-the-original-horizontal-derivative-with-exact-precision.md). The exact old level $M$ is a power of $3$, the character is $\chi_K$, and $\Omega(\mathfrak q)=1$. Let $p$ be sufficiently large of either type, $b=v_p(q-1)\ge1$, and $O$ a fixed unramified study ring containing the old character values. The space calculation below needs no point-count assumption.

On level $\Gamma_1(M)\cap\Gamma_0(q)$ use cuspidal Katz sections of weight one and fixed old character $\chi_K$ modulo $p^m$, for **arbitrary** $m\ge1$. Localize at the residual system of $g$ away from $3qp$ and impose just
$$
          U_3=0,\qquad U_q=1,\qquad T_r=0
       \quad\text{for all inert primes }r\nmid 3qp .                       \tag{1}
$$
Write $L_m$ for the resulting space of simultaneous kernels. There are no conditions on the lifts of the split-prime eigenvalues. Set $a=\min(b,m)$, take compatible logs at $q$ modulo $p^a$ and write $D_a$ for (1) of the linked note. Then
$$
                L_m=(O/p^m)\,g_0\ \oplus\
                           (O/p^a)\, p^{m-a}D_a,\qquad
                         g_0=g-V_qg.                                     \tag{2}
$$
The multiplication here means inclusion from lower precision. The away Hecke algebra on $L_m$ over $O/p^m$ is precisely
$$
              (O/p^m)[z]/(z^2,(q-1)z).                                   \tag{3}
$$
In particular after the old line is removed, the full inverse system on the dual side has one cyclic summand of exact order $p^b$. Both the defining conditions and the localized Hecke quotient can be used without choosing a logarithm at $q$.

## Trace identities including the two places of possible difficulty

Let $R$ be the image on $L_m$ of the algebra generated over $O/p^m$ by $T_r$ for $r\nmid3qp$. It is local and finite, and the reduction of the system is absolutely irreducible since the original Artin representation has dihedral group of order six and $p>3$. There is a continuous representation over $R$ with determinant $\chi_K$ and these traces, unramified outside $3q$. Its inertia traces at $q$ are two. We give the details since $q$ has scalar residual Frobenius and is not a distinct-root Taylor–Wiles prime.

Use the higher-weight doubling in [Calegari–Geraghty, proof of Theorem 3.11, pp. 23–24](https://arxiv.org/pdf/1207.4224). Only its good-$p$ construction is used. Take weight $k$ sufficiently high with $k-1$ a multiple of $(p-1)p^{m-1}$ and a power of a lifted Hasse invariant of weight $k-1$ with expansion $1$ modulo $p^m$. The two copies of $L_m$ with expansions $f(Q)$ and $f(Q^p)$ embed jointly into the higher cusp space. Indeed the second copy is obtained from the first by the difference of the lifted weight-one $T_p$ and the higher-weight $T_p$ on the lift, divided by $\chi_K(p)$. The conditions defining $L_m$ are stable under the weight-one $T_p$. Injectivity on the $p$-socle follows because a weight-one form supported on multiples of $p$ lies in the kernel of Katz's theta operator and hence is zero. On these two copies all away operators act diagonally by the same operator, while the higher $T_p$, denoted $U$, acts by
$$
                        \begin{pmatrix}T_p&1\\-\chi_K(p)&0\end{pmatrix}.
$$
In particular the two copies lie in the ordinary part. These steps take place at the exact tame level: use good-reduction base change in sufficiently high weight (by Serre duality) and the old character projector, of order prime to $p$ after fixed exclusions. No averaging over the order-$q-1$ diamond group is involved.

In characteristic zero take the ordinary cuspidal systems in this high weight and fixed character. Their Galois traces on every Galois element lie in the completed integral away Hecke algebra by Chebotarev and continuity, since they do on good Frobenii. Here the integral algebra is its actual image in the product over eigenpackets, also acting on the integral cusp lattice. Restricting to the doubled subspace therefore gives a pseudorepresentation with values in $R$ (the same action on both copies), with determinant $\chi_K$ modulo $p^m$. Absolute residual irreducibility gives the representation, by the usual Nyssen–Rouquier theorem. The construction is unramified away from $3qp$. At $q$ the higher characteristic-zero representations are unramified or unramified twists of special representations by conductor exponent at most one and unramified central character. Thus all inertia traces there are two before passing to $R$.

For clarity the ordinary trace argument at $p$ is as follows. Use arithmetic Frobenius $\phi$ at $p$ with cyclotomic character one, and $\tau$ in inertia. For each higher ordinary eigenpacket the unramified quotient has Frobenius equal to its unit root $\alpha$ and the line has Frobenius $\chi_K(p)/\alpha$. Hence for every global element $h$,
$$
 \operatorname{tr}\big(\rho(h)\rho(\phi)(\rho(\tau)-1)\big)
      =(\chi_K(p)/\alpha)
                   \operatorname{tr}\big(\rho(h)(\rho(\tau)-1)\big).
$$
This uses the ordinary local representation in the same higher-weight argument as above. The tuple of unit roots belongs to the ordinary algebra with $U$ adjoined, by the simple unit-root lifting of $Z^2-UZ+\chi_K(p)p^{k-1}=0$, and equals $U$ modulo $p^m$. The identity descends to the doubled space. The left side and the trace on the right act by identical diagonal blocks. The multiplier $\chi_K(p)U^{-1}$ has a unit off-diagonal entry. Comparing that entry forces the right-hand trace to vanish for every $h$. Residual absolute irreducibility implies the group images span the full matrix algebra over $R$ by reduction and Nakayama, so the trace pairing gives $\rho(\tau)=1$. This argument covers scalar Frobenius at $p$ as well.

## From zero inert traces to a single infinitesimal character

By density, every element outside $G_K$ has trace zero. Choose $h_0\in G_K$ of nontrivial residual cubic value. Diagonalize its image over $R$, with distinct residual diagonal entries. For every element outside $G_K$ both its trace and the trace after multiplication by $h_0$ vanish. Its matrix is therefore antidiagonal. Products give diagonal matrices on $G_K$. The first character there has the form $\Omega\lambda$ after choosing the ordering, with $\lambda$ valued in $1+\mathfrak m_R$. The other is its inverse by the determinant and its conjugate by the antidiagonal action. In particular $\lambda$ is anticyclotomic.

The character $\lambda$ has $p$-power order, is unramified at $p$, and is unramified at the old prime above $3$ because its unit group has no such quotient. At $q$ it is at worst tame. By class number one and the split ray sequence it factors through the $p$-part of the ratio of the two residue coordinates at $q$. This cyclic quotient of order $p^b$ is generated by inertia on one side. Write $1+x$ for the value of $\lambda$ on a generator there. The inertia trace at $q$ gives
$$
                 (1+x)+(1+x)^{-1}=2,\quad x^2=0,\quad p^b x=0 .
$$
All away traces consequently belong to the $O/p^m$-span of $1,x$.

For the reverse bound, $g_0$ and the indicated included $D_a$ belong to $L_m$ by the direct Fourier formula and the Hecke action of the nonliftable class. The old $U_3$ is zero since the old conductor of $\Omega$ is divisible by the unique prime over $3$. For a split prime with unit change in that Hecke formula, $T_r-a_r(g)$ takes the included $D_a$ to a unit times $p^{m-a}g_0$ and kills $g_0$. Hence the scalar and nilpotent parts attain their full lengths, proving (3).

Finally $L_m$ embeds in $\operatorname{Hom}_{O/p^m}(R,O/p^m)$ by $f\mapsto (T\mapsto a_1(Tf))$. Indeed this recovers all coefficients prime to $3qp$ by Hecke recursion. The two $U$ relations recover all coefficients away from $p$. The remaining kernel is zero by the same Katz theta argument on the socle. The dual has length $m+a$ and the two displayed forms already span a submodule of that length, detected at indices $1,r$. This proves (2). Choosing the logs by reduction makes the torsion generator at depths $m\ge b$ the inclusion of the very same $D_b$. No extension to a higher order is possible under (1).

On the regular conductors of the linked note the old horizontal CM functional kills $g_0$, and its value on the remaining summand at $m=b$ has the exact original first-coefficient valuation. Thus the size of the summand itself is completely determined, while the image of the specified functional on it remains the issue for infinitude.
