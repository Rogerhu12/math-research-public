# Completing the two one-sided ray characters recovers the original Hecke form

Retain the characters, the two relations, the primitive vector $\Phi$ and $G_Q$ from [the fixed CM theta pair](R147-the-two-primitive-angle-relations-of-a-fixed-cm-theta-pair.md). Extend the trace on $L=\mathbf Q(\zeta_{17})$ by $\mathbf Q(i)[G_Q]$-linearity and put $\beta=\beta_{\rm Re}+i\beta_{\rm Im}$. With the R108 positive **function** Hecke convention let $f_\Pi=\sum_{n\ge1}a_nq^n$ be the normalized weight-two eigenform, so the outgoing unnormalized Brandt operators act on $\Phi$ by $a_\ell$ and $a_5=4i$. Its good-prime central character is $\chi_{137}$. Write
$$
 H'_Q=\sum_{x\in G_Q}\Phi(x)[x^2]\quad\in\mathbf Z[i][G_Q].
$$
The coordinatewise multiplicative evaluations of $H'_Q$ are the two actual $B_{j,Q}$, including the factor two in the unsquared R108 angle. Define $\mathcal P$ on Fourier series by retaining precisely $n\equiv1\bmod8$, $137\nmid n$. This is the fixed progression projection and the fixed $137$-depletion. Explicitly, $\mathcal P=(1-V_{137}U_{137})\,\frac14\sum_{\nu\bmod8}(\,\cdot\,\otimes\nu)$, where the four Dirichlet characters are extended by zero at even indices, including the principal character, and $[q^n]V_{137}g$ is $[q^{n/137}]g$ if $137\mid n$ and zero otherwise. The two factors commute since $137\equiv1\bmod8$. These are standard coefficient projections on a common raised level; no minimal level after applying $\mathcal P$ is needed.

For any two ideal characters $\alpha,\gamma$ set
$$
 K(\alpha,\gamma)=\gamma(2)\theta_{\alpha}^{\circ}(z)\theta_\gamma(4z)
                  +\alpha(2)\theta_{\alpha}(4z)\theta_\gamma^\circ(z).
\tag{1}
$$
Here the Euler deletions at $Q$ are part of the characters, without any primitive reassignment of omitted factors. At the same chosen residue place $\bar\pi$ put
$$
 F((A))=[A^2\bmod\bar\pi],\qquad S((A))=[\bar A^{-2}\bmod\bar\pi],
 \qquad\Psi((A))=[A/\bar A\bmod\bar\pi].
$$
Extend $F$ by zero if $\bar\pi\mid A$, $S$ by zero if $\pi\mid A$, and $\Psi$ by zero if either prime divides $A$. These are generator-independent characters on their ideal groups with values in the group elements of $\mathbf Z[G_Q]$. In particular, the constants in (1) include $F(2)=[4]$ or $S(2)=[1/4]$ whenever applicable; $\Psi(2)=1$. Set
$$
 \Omega_Q=K(\eta_1F,\eta_2S)+K(\eta_1S,\eta_2F)-K(\eta_1\Psi,\eta_2\Psi).
\tag{2}
$$
The first two products have level dividing $8768Q$, the last has level dividing $8768Q^2$, on specializing a character of $G_Q$. Their rational nebentypus at $Q$ is trivial. If a one-sided character becomes trivial, deleting its designated Euler factor at $Q$ produces the indicated oldform of level at most $8768Q$. For a doubly depleted trivial or imprimitive specialization the two omitted prime ideals are handled independently. This gives the same bounds for every specialization. Let $U_Q$ act by $[q^m]U_Qg=[q^{Qm}]g$.

The whole modular identity, including every power of $Q$ in its Fourier index, is
$$
 \boxed{\ \mathcal P U_Q\operatorname{Tr}(\beta\Omega_Q)
       =H'_Q\,\mathcal P f_\Pi.\ }
\tag{3}
$$

**The two columns.** Let $h=A+Bj$ have odd norm $Qm\equiv1\bmod8$, and use its two columns $(A,-\bar B)^t,(B,\bar A)^t$ modulo $\bar\pi$. A column defines an off-axis line precisely when its two entries are both nonzero. On the first qualifying column the squared R108 angle is $-A^2/\bar B^2$, and on the second it is $-B^2/\bar A^2$. The sign disappears in $G_Q$. If both columns qualify they span the same line since $\det h=0\bmod Q$; their common label is $AB/\overline{AB}$. Thus the two single-sided assignments in (2) count the line once for each qualifying column, and the double-sided assignment subtracts it once when both qualify. A zero matrix and a rank-one matrix with axial image contribute nothing. The rule includes the case of a zero column and a nonaxial image.

This combined assignment is symmetric under $A\leftrightarrow B$, which interchanges the two column labels. The sum over the two dyadic placements in (1) has the same symmetry after the two old characters are interchanged. The factor $1/16$ from the two theta series and the half-symmetrization of (4) in the preceding paper therefore give
$$
 [q^{Qm}]\operatorname{Tr}(\beta\Omega_Q)
 =\frac1{32}\sum_{\substack{h\in\mathbf Z^4,\ Nh=Qm\\
        \operatorname{rank}(h\bmod Q)=1,\ \operatorname{im}(h\bmod Q)\ {\rm off\ axis}}}
       w(h)[x(\operatorname{im}h)^2].
\tag{4}
$$
Here $w(h)$ is the original complex signed table value after translation by $h^{-1}$, using $\bar h$ in the R108 first-column rule. At $137$ the factor $Qm$ between $\bar h$ and $h^{-1}$ exactly cancels the determinant factor in that rule. At $2$ its unit scale is in the original compact torus. The proof of the old formula uses only $Nh\equiv1\bmod8$ and $137\nmid Nh$, so it still applies. Both old-axis zeros persist.

**Hecke action and the incoming edge.** All Hurwitz right ideals of odd norm $M$ occur once up to the eight integral right units when enumerating integral quaternions of norm $M$. Indeed the algebra has class number one. The number of ideals is $\sigma_1(M)$ by the local sublattice count at all odd primes, and the four-square formula counts $8\sigma_1(M)$ integral generators. An integral odd-norm generator has exactly eight integral elements in its right Hurwitz unit orbit, since its product with a half-integral unit has all four coordinates half-integral. This proves the assertion for every odd $M$, including nonsquarefree indices. The right unit choices preserve the image line modulo $Q$.

Write $m=Q^{r-1}n$, $(n,2\cdot137Q)=1$. At primes dividing $n$, (4) counts every local sublattice of index $\ell^{v_\ell(n)}$, including central multiples. This is exactly the unnormalized $T_n$ of the eigenform on functions. At $Q$, a sublattice of determinant valuation $r$ has rank one modulo $Q$ precisely when its elementary divisor valuations are $(0,r)$. These are the endpoints of nonbacktracking paths of length $r$ from the spherical base vertex; their first edge is its image line. The two collections of local choices are independent by the adelic description of right ideals. The rational generator simultaneously removes all the chosen local ideals, and its action at the old places is precisely the weight in (4). Thus summing the $n$-places multiplies every first-edge sum by $a_n$. Eight choices of integral generator cancel eight of the denominator 32, leaving $1/4$ per physical line.

Fix an off-axis first edge $e$ and let $S_r(e)$ be the sum of $\Phi$ over the primitive length-$r$ paths starting with $e$, with the original positive determinant and central character. Then $S_1(e)=\Phi(e)$; the reference parent has $\Phi(1)=0$ by the actual zero state of R108. Summing all the next steps gives $S_2(e)=a_Q\Phi(e)$ because its one reversal has value $\chi_{137}(Q)\Phi(1)$. For $r\ge2$, reversing the last step multiplies the parent value by $\chi_{137}(Q)$ (the two-edge composition is the central scalar $Q$). Each length-$(r-1)$ path with first edge $e$ has $Q$ possible forward children. Therefore
$$
 S_{r+1}(e)=a_Q S_r(e)-Q\chi_{137}(Q)S_{r-1}(e),
 \qquad S_r(e)=a_{Q^{r-1}}\Phi(e).
\tag{5}
$$
The four lines of each $\mu_4$-orbit have the same original weight and give the same group label. Equations (4) and (5) give $a_m H'_Q$ at every index selected by $\mathcal P$, proving (3).

**The term at a zero column.** If $Q\nmid n$, the difference between (4) with $m=n$ and the doubly depleted coefficient alone is explicit. Let $\tau$ run through the two primary generators of norm $Q$, conjugate to one another. Then
$$
 E_{Q,n}=\frac1{32}\sum_{\tau}\ 
 \sum_{\substack{h_0=A_0+B_0j\in\mathbf Z^4,\ Nh_0=n\\
                  \operatorname{im}(h_0\tau\bmod Q)\ {\rm off\ axis}}}
           w(h_0\tau)[x(\operatorname{im}(h_0\tau))^2].
\tag{6}
$$
To see the multiplicity, a zero first (respectively second) column is exactly right divisibility by the norm-$Q$ generator whose first (respectively second) diagonal entry vanishes. The two cases are disjoint because $v_Q(Nh)=1$. Right division then produces integral Gaussian coefficients $A_0,B_0$. Each lift is counted with the same weight as in (4). For $n<Q$ and $A_0B_0\ne0$, the two possible angles before squaring are the reductions of $-i A_0/\bar B_0$ and $i B_0/\bar A_0$. Thus for fixed $n$ the boundary term uses a fixed finite list of Gaussian numbers and a finite old residue condition on the Gaussian Frobenius $\tau$. The weights remain those of $h_0\tau$ individually.

With $i_Q$ the smaller square root and with $[y]$ represented by the least positive element in its $\mu_4$-orbit, one has
$$
 E_{41,17}=-[2]+(-1+2i)[4]+[16].
$$
Even its augmentation is $-1+2i$. The horizontal-image trace of the spherical parent has no such conclusion for this right-kernel term. For $Q=89,n=33$ one has $a_{33}=a_3a_{11}=0$. Formula (4) vanishes there, but (6) has coefficient $-2+2i$ at $[1]$, so the doubly depleted coefficient is nonzero. [The certificate](../scripts/brandt137-completed-ray.mjs) builds all three terms from the Gaussian sums and independently compares them with the R108 signed ideals, the two actual zero-column lists and the normalized eigenvalues. Its checks include $Q=17$ to local depth three.

The original primary-Selmer bounds apply through $H'_Q$ to the left side of (3) after multiplicative angular evaluation, in the same coefficientwise additive sense as for the original moment. In particular if both original first moments vanish modulo an odd $m_0$ at this $Q$, the whole first-moment series in (3) vanishes modulo $m_0$. The separate three terms retain (6). Determining the scalar $c_p$ from this modular identity would require an independent evaluation of its completed projected period.


## Verification record

Root and global review read the entire argument and independently ran the exact native certificate (Git blob `44e7c9b92c2eb21ad51f638e71d914bc16c9c6c5`). All twelve full-bin comparisons, including the two boundary counterexamples and the local depth-three checks, passed. The normalization and path recursion are proved above independently of these examples. The fixed CM source and the positive function convention are those already registered in R108; this note gives no new nonvanishing of its completed period.
