# Polynomial reparametrizations of the two actual weight quotients

R57 Supplement 317. Keep the good sufficiently large inert prime, embeddings, \(q=p^2,\ N=q-1\), full moduli \(f_d=8d\) and two packets **on each of the original curves** of R312–313. Write
\[
 R_d(x)=\mathcal S_d(x/N)/\mathcal S_d^\star(x/N)
 \qquad(d=137,219)
\]
in the restricted series ring. In particular the denominator here is the star on the same curve, not the original packet on another twist.

**Theorem.** Over \(\mathbf C_p(x)\) the functions
\[
             R_d(P(x))
\]
are algebraically independent, indexed by all distinct pairs \((d,P)\) where
\(P\in(\mathbf Q\cap\mathbf Z_p)[x]\) is nonconstant, its leading coefficient is positive in the real ordering, and \(P(0)\in\mathbf Z\). This includes all integral translates, mixed with arbitrary positive rational dilations integral at \(p\), and simultaneous substitutions of different degrees. In particular no nontrivial polynomial recurrence with rational-function coefficients in the index can hold for these two sequences of actual positive-weight values, even on an infinite subset of the positive integers (omitting poles).

Here and below the nonexistence assertion is for an equation involving distinct pairs after collecting identical inputs. The proof uses an exact comparison with complex values, not a passage from congruences of unbounded height to complex equalities.

## 1. An algebraic bridge

Use the standard Gaussian Hecke character \(\psi_1\) of R312. Off \(f_dp\) we have
\(\psi_d(\mathfrak a)=\chi_d(\mathrm N\mathfrak a)\psi_1(\mathfrak a)\), by quadratic twisting, with \(\chi_{137},\chi_{219}\) of fundamental discriminants \(137,876\). For \(j\ge2\) an integer, R313 gives the equality of algebraic numbers, read in the respective embeddings,
\[
 R_d(j)=
 \frac{L_{f_dp}(\bar\psi_d^{\,j+1}(\omega^j\circ\psi_d),j+1)}
      {L_{f_dp}(\bar\psi_1^{\,j+1}(\omega^j\circ\psi_1),j+1)}.        \tag{1}
\]
Indeed take the ratio in R313 (4). The common \(t_0^{-jp}\) cancels in the \(F_j\) sums. What remains is algebraic: all marks and division points are torsion, the first completed values there are algebraic by the torsion addition formula used in R309, and the further jets involve algebraic division functions. Equivalently one may take the ratio of the two \(\nu_j\) sums of meromorphic derivatives, in which the common frame also cancels. The absolutely convergent second expansion in R313 (3) gives (1), since the periods, factorials, finite scalars and \(\bar\varepsilon(p)=-1\) agree on the two sides. When \(N\mid j\) that expansion still uses precisely the classes prime to \(p\); the extra factor \((\pi^{j+1}-q)/(\pi^{j+1}-1)\) on the additive side and the \(e_j=q\) in (4) are common. The denominator in (1) is nonzero by absolute Euler convergence.

Write \(\alpha_{\mathfrak l}=\psi_1(\mathfrak l)\), a generator of the odd prime ideal \(\mathfrak l\), and \(z_{\mathfrak l}=\omega(\alpha_{\mathfrak l})/\alpha_{\mathfrak l}\) in the fixed complex realization. Put \(l=\mathrm N\mathfrak l\), so \(|z_{\mathfrak l}|=l^{-1/2}\). The quotient has local factor
\[
 \frac{1-\alpha_{\mathfrak l}^{-1} z_{\mathfrak l}^{\,j}}
      {1-\chi_d(l)\alpha_{\mathfrak l}^{-1} z_{\mathfrak l}^{\,j}} .     \tag{2}
\]
Indeed \(\bar\alpha/l=\alpha^{-1}\), and the twist enters to exponent \(2j+1\). A deleted prime always has factor one; no primes of the other curve are deleted by convention.

Suppose a finite family indexed by \(i\) satisfies a polynomial relation. Clear the denominators and form its distinct columns \(x^t\prod_i R_{d_i}(P_i(x))^{e_i}\). Choose a common positive denominator \(D\) of the coefficients and sample at \(x=DNm\), so
\[
 P_i(DNm)=c_i+N B_i(m),\qquad B_i(m)=\sum_{h=1}^H b_{ih}m^h\in\mathbf Z[m].
\]
All \(c_i\) are integral, each \(B_i\) has positive leading term and all sampled weights are at least two for \(m\) sufficiently large. The rows of sampled columns consist of algebraic numbers. Their rank over \(\overline{\mathbf Q}\) is the same as over \(\mathbf C_p\): it is detected by finite minors, even with infinitely many rows. Thus there is one nonzero polynomial
\[
                     F(m,Y_1,\ldots,Y_s)\in\overline{\mathbf Q}[m,Y_1,\ldots,Y_s]
\]
vanishing for all sufficiently large integral \(m\) upon complex substitution from (1). The change \(x=DNm\) preserves distinct monomials up to nonzero scalars. No homomorphism on arbitrary \(p\)-adic coefficients is used.

## 2. Uniqueness with several growth rates

Expand (2) geometrically, with a separate formal monomial \(X_{\mathfrak l}^{B_i}\) in place of \(\alpha_{\mathfrak l}^{-N B_i(m)}\); the remaining coefficient inside each linear factor is \(\alpha_{\mathfrak l}^{-1}z_{\mathfrak l}^{c_i}\), with the indicated sign or twist. The superscript records an entire polynomial, and multiplication adds superscripts. Denote the formal product by \(\mathcal R_i\). We show that
\[
                         F(m,\mathcal R_1,\ldots,\mathcal R_s)=0          \tag{3}
\]
coefficient by coefficient. Negative coefficients in the lower powers of \(B_i\) make a justification of this step necessary.

An expanded term has frequency a tuple of fractional ideals
\(\mathfrak A=(\mathfrak A_H,\ldots,\mathfrak A_1)\), where
\[
             \mathfrak A_h=\prod_i\mathfrak a_i^{b_{ih}}
\]
and each integral \(\mathfrak a_i\) collects all ideal factors from copies of the \(i\)-th input. Define the real polynomial
\[
 T_{\mathfrak A}(m)=\sum_h m^h\log\mathrm N\mathfrak A_h
              =\sum_i B_i(m)\log n_i,\qquad n_i=\mathrm N\mathfrak a_i\ge1 .
\]
Order such polynomials lexicographically from the highest degree. This set is well ordered, and each polynomial comes from only finitely many terms: at the highest degree, an upper bound on the coefficient bounds the positive integers \(n_i\) for every input of that degree. After fixing those choices, the same argument at the next degree bounds the new integers there, continuing to degree one. Each norm admits only finitely many ideals and there are only finitely many factorizations into the prescribed number of copies. In particular the formal coefficients \(P_{\mathfrak A}(m)\) in (3) are well defined, of uniformly bounded degree.

Extend \(\alpha\) multiplicatively to fractional ideals away from \(2p\). On specialization we get
\[
 0=\sum_{\mathfrak A} P_{\mathfrak A}(m)
                   \prod_h\alpha_{\mathfrak A_h}^{-N m^h}.             \tag{4}
\]
With \(\|P\|\) the sum of absolute values of coefficients and \(m_0\) a large fixed positive integer, we have
\[
 \sum_{\mathfrak A}\|P_{\mathfrak A}\|
                        \exp(-N T_{\mathfrak A}(m_0)/2)<\infty .
\]
This follows by expanding each monomial of \(F\) separately with absolute values at \(m_0\); the local nonconstant majorants are \(O(l^{-3/2})\) by the chosen weights. It also justifies grouping at every larger \(m\).

If a coefficient survives, let \(T_*\) be the least surviving polynomial. Uniformly for \(T>T_*\) in this expansion, there are \(\delta>0\) and \(m_1\) depending only on the data such that
\[
                    T(m)-T(m_0)-T_*(m)\ge\delta m \quad(m\ge m_1).       \tag{5}
\]
To see this, partition by the highest degree \(h\) at which \(T\) differs from \(T_*\). There are finitely many choices of the \(n_i\) of degrees \(>h\) by the preceding argument. Fix one. For inputs of degree \(h\), let \(L=\sum_{\deg B_i=h}b_{ih}\log n_i\), and let \(L_*\) be the value required for equality in that coefficient after subtracting the fixed higher inputs. Then \(L>L_*\). The possible \(L\)'s are nonnegative and locally finite, so \(L-L_*\ge\eta(1+L)\) for some \(\eta>0\) whenever the group occurs. The lower-degree inputs contribute nonnegatively to \(T(m)-T(m_0)\) for large \(m\). The remaining expression on the left of (5) is
\((L-L_*)m^h+O((1+L)m^{h-1})\), since every degree-\(h\) leading coefficient is positive and \(h\ge1\). This proves (5) for the finitely many groups, also when a degree has no new inputs.

Multiply (4) by \(\exp(N T_*(m)/2)\) and divide by \(m^a\) for \(a\) the greatest degree of a surviving coefficient on that shell. By (5) and absolute summability the other shells contribute \(O((1+m)^C e^{-N\delta m/2})\) for a fixed \(C\). Hence a finite sum of phases
\[
 \sum_{T_{\mathfrak A}=T_*} [m^a]P_{\mathfrak A}\,
        \prod_h \left(\frac{|\alpha_{\mathfrak A_h}|}
                           {\alpha_{\mathfrak A_h}}\right)^{N m^h}
                 \longrightarrow 0.                                    \tag{6}
\]
For two different tuples on this shell, the highest place at which they differ gives a quotient of generators of equal modulus which is not a root of unity: the only roots of unity in \(\mathbf Q(i)\) are units, and the ideals differ. This remains a non-root of unity after taking the \(N\)-th power. The quotient phase therefore has Cesàro mean zero. For completeness, for a linear phase this is the geometric sum. For degree \(h>1\), every fixed nonzero shift correlation is a phase of degree \(h-1\) with leading multiplier a nonzero power of the original one. Average \(J\) consecutive shifts of the sequence before taking the Cesàro mean; for fixed \(J\) this changes the mean by \(o(1)\). Cauchy–Schwarz bounds its squared limiting upper modulus by \(1/J\) since the off-diagonal correlations vanish by induction. Let \(J\) grow. Multiplying (6) by any one inverse phase and averaging now kills every other phase. All top coefficients vanish, a contradiction. This proves (3).

## 3. Independent prime columns

Keep only finitely many prime ideals and take \(X_{\mathfrak l}^{B_i}\mapsto X_{\mathfrak l}^{a_i}\) there, with \(a_i=B_i(t)\) for a single large positive integer \(t\). Choose \(t\) so that the \(a_i\) are positive and different whenever the \(B_i\) are different. At all other primes delete nonconstant terms. This is legitimate in (3): at any prime a nonempty sum of \(B_i\)'s has positive leading coefficient, so a discarded prime cannot cancel out of the frequency, and after substitution any fixed monomial has only finitely many preimages among retained terms. We obtain an identity in ordinary formal power series in independent variables, with polynomial coefficients in \(m\).

For the block of curve \(d\) use split rational primes with \(\chi_d(l)=-1\) and the other character \(+1\). Both patterns occur infinitely often: take \(l\equiv1\bmod12\), prescribe the two quadratic residue signs at \(137,73\) independently by CRT and apply Dirichlet's theorem, omitting the finite exceptional set. Choose one Gaussian prime above each. Its column is constant on the other curve in the sense that its Euler factor there equals one.

Group rows by \((d,a_i)\). Within one such group the constants \(c_i\) are distinct. Choose as many fresh columns as rows so that \((z_{\mathfrak l}^{c_i})\) in the group is invertible. Indeed the available \(z_{\mathfrak l}\)'s have infinitely many distinct moduli. A nonzero Laurent polynomial with these distinct exponents cannot vanish on all of them, so the evaluation vectors span. No assertion on an arbitrary generalized Vandermonde is needed.

The square logarithmic Jacobian has zero cross-curve entries and on a matching prime column the entry
\[
 \frac{1}{\mathcal R_i}\frac{\partial\mathcal R_i}{\partial X_{\mathfrak l}}
   =\frac{-2a_i\alpha_{\mathfrak l}^{-1}z_{\mathfrak l}^{c_i}
                         X_{\mathfrak l}^{a_i-1}}
          {1-\alpha_{\mathfrak l}^{-2}z_{\mathfrak l}^{2c_i}
                         X_{\mathfrak l}^{2a_i}} .
\]
Consider total degree \(\sum_i(a_i-1)\) in its determinant and the monomial assigning exponent \(a-1\) to each column selected for \((d,a)\). Only permutations preserving the groups contribute: at this degree every row uses its lowest term. The coefficient is the product up to sign of the invertible determinants above and nonzero row and column scalars. Therefore the ordinary Jacobian is nonzero too. Over \(\mathbf C(m)\) a relation of least total degree in the inputs would, by differentiation and inversion in the fraction field, give relations for all its partial derivatives, impossible in characteristic zero. This contradicts (3) and proves the theorem.

Finally a nonzero restricted series has only finitely many zeros on the closed unit disc (Strassmann's theorem). Thus the graph of every finite such family on **any infinite subset** of \(\mathbf Z_p\) is Zariski dense over \(\mathbf C_p\), including its independent index coordinate. This proves the asserted recurrence exclusion. Dividing the individual functions by nonzero rational functions does not affect algebraic independence. In particular the conclusion holds for the removable quotients \(R_d(P(x))/P(x)^2\). It does not exclude all these functions having extra zeros at the prescribed centers. R312–313 require control of the second or third coefficient there for infinitely many different study primes to use that sufficient test for whole usual primary finiteness. Neither that assertion nor cofinite vanishing follows here.
