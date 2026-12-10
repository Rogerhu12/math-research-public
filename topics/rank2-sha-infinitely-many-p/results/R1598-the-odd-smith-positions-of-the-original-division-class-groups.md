# R1598 — The whole usual Sha from the odd positions of bare class groups

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-complete-usual-sha-at-every-exponent-in-the-odd-smith-positions-of-the-bare-division-class-groups.md)。以下保留全部证明正文。

# The complete usual Sha at every exponent in the odd Smith positions of the bare division class groups

**Proved.** Let $E=E_{225}$, $K=\mathbf Q(\sqrt{-3})$, $p>37$, $\mathfrak p\mid p$, and $O$ the completed CM integers at $\mathfrak p$. Use exactly the [bare scalar division quotients](../notes/2026-12-10-the-scalar-quotient-of-the-bare-cm-division-class-groups-at-every-level-and-its-original-strict-division-field.md) for the original Tate character $\psi$:
$$
   L_b=K(E[\mathfrak p^b]),\quad G_b=\operatorname{Gal}(L_b/K),\qquad
   C_b=(O/p^b)\otimes_{\mathbf Z_p[G_b],\,\psi}
                         (\operatorname{Cl}(L_b)\otimes\mathbf Z_p).
$$
Write $c_{b,1}\ge c_{b,2}\ge\cdots\ge0$ for its elementary exponents over **$O$**, with zeros appended. Then $c_{b,1}=b$ and the **entire** usual $p^b$-torsion over $\mathbf Q$ is given, as an abstract group, by
$$
 \boxed{\quad
  \mathrm{Sha}(E/\mathbf Q)[p^b]\ \simeq\
       \bigoplus_{i\ge2}(\mathbf Z/p^{c_{b,2i-1}})^2 .
       \quad}                                                       \tag{1}
$$
In particular the exponent of this subgroup is exactly $p^{c_{b,3}}$. The increasing sequence $c_{b,3}$ is either $\min(b,c)$ for a fixed $c\ge0$ or identically $b$. The first case is finiteness of the whole usual primary group, and the second is infinitude. Thus at an individual prime **one strict inequality $c_{b,3}< b$ suffices**, at any depth.

There is no unknown local index or point saturation in (1). If it is the local image that is wanted, its $O$-length at level $b$ on the CM component over $K$ is the complementary sum
$$
   \operatorname{length}_O(\operatorname{im}\operatorname{loc}_{\mathfrak p})
        =\sum_{i\ge1}(c_{b,2i-1}-c_{b,2i}).                          \tag{2}
$$

## Proof

By (6) of the bare scalar calculation the strict finite group is the dual of $C_b$ over $O/p^b$ and has exactly these exponents. It is the kernel in the usual marked finite Selmer group over $K$ of localization in the single finite Kummer line at $\mathfrak p$. That line is $O/p^b$ by the absence of local torsion and the rank-one local lattice calculation there. In particular the quotient by the strict subgroup is cyclic over $O$.

The exponents of the larger group over $O$ are precisely those of $\operatorname{Sel}_{p^b}(E/\mathbf Q)$ over $\mathbf Z_p$. For split $p$ the two CM summands are exchanged by conjugation and projection of the invariants to one gives the isomorphism. For inert $p$ restriction identifies the rational group with the positive eigenspace, since the quadratic degree is a unit. The Kummer conditions descend by restriction and trace, including locally. Multiplication by $\delta=\sqrt{-3}$ exchanges the two eigenspaces invertibly, so the full group is scalar extension of the positive eigenspace via $O=\mathbf Z_p\oplus\delta\mathbf Z_p$. This keeps one copy of the elementary exponents, not two.

Write the rational finite Selmer exponents in decreasing order as $d_i$. They occur in equal consecutive pairs. Indeed the finite group is the subgroup killed by $p^b$ in the usual divisible-coefficient Selmer group, by global torsion vanishing. The latter splits abstractly as $(\mathbf Q_p/\mathbf Z_p)^2$ plus the usual primary Tate–Shafarevich group, since the Kummer subgroup is divisible and the rank is two. The divisible corank of the whole group is even by $p$-parity and the original positive root number ([Dokchitser–Dokchitser, 2010, Theorem 1.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf#page=2)). On the quotient by its divisible subgroup the Cassels–Tate pairing gives equal pairs of elementary divisors. Truncation at $b$ preserves these pairs, with $d_1=d_2=b$.

For a subgroup with cyclic quotient the exponents interlace:
$d_i\ge c_{b,i}\ge d_{i+1}$. Indeed after multiplying the two modules by any $p^j$ the quotient is still cyclic, so the generator counts differ by at most one. The count for the smaller module cannot be larger, by inclusion of $p$-torsion. These counts are exactly the numbers of exponents strictly greater than $j$. Applying this to odd $i$ gives $c_{b,2i-1}=d_{2i-1}=d_{2i}$. Remove the first two Kummer factors to obtain (1); subtraction of total lengths gives (2). The assertion for $c_{b,3}$ follows directly from the exponent of the truncation of a cofinitely generated primary group. This gives an exact test at each prime but does not supply the strict inequality at infinitely many primes.
