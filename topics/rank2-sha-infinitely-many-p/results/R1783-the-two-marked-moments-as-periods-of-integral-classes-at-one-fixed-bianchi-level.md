# R1783 — The two marked moments as periods of integral classes at one fixed Bianchi level

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-two-marked-moments-as-periods-of-integral-classes-at-one-fixed-bianchi-level.md)。以下保留全部证明正文。

# The two marked moments as periods of integral classes at one fixed Bianchi level

Keep the cyclic group $G=(\mathcal O_K/\lambda)^\times/\mu_6$, $m=(q-1)/6$, the original $C=225$ and references $R=5625,16,400$ of [the tame Fourier reconstruction](../notes/2026-12-10-the-tame-fourier-reconstruction-and-the-fixed-index-columns-of-the-one-sided-integral-orbit.md). There is a fixed finitely generated abelian group
$$
           M=H_1(\Gamma(f),\mathbf Z),\qquad
           \Gamma(f)=\ker\big(\mathrm{SL}_2(\mathcal O_K)\to
                                     \mathrm{SL}_2(\mathcal O_K/f)\big),
                  \qquad f=90.
$$
One can put each of the quadratic and cubic logarithm weights into an actual integral class $B_i(q)\in M$. On each of finitely many old ray classes a fixed linear form on $M$ reads the quadratic moment of the integral orbit at *every* admissible study prime, to its full precision $p^j\parallel m$. It also reads the cubic moment at that precision when the quadratic has vanished. In particular the two weights do not require two different period forms. The construction below gives the entire physical rows before taking these residues, by a continued fraction with a fixed finite set of torsion labels.

## The exact translated Dedekind sum

Use the common period lattice $L=\Omega_C\mathcal O_K$, and write $E_1(z)$ for the completed Kronecker zeta on $\mathbf C/L$. This agrees with the analytic continuation of $\sum_{w\in L}'(w+z)^{-1}|w+z|^{-s}$ at $s=0$. The rational functions of the tame reconstruction have exact presentations
$$
      F_{R,\lambda}(P)=\sum_{T\in E_C[f]\setminus0} r_T E_1(P+T),
         \qquad F_{C,\lambda}(P)=\sum_{S\in E_C[f]\setminus0} t_S E_1(P+S),
                \qquad \sum_T r_T=\sum_S t_S=0.                     \tag{1}
$$
All coefficients vary in a fixed finite list as $\lambda$ varies in its old residue classes. To see the absence of an additive constant, keep the original old sum $\sum_b\bar\epsilon_R(b)E_{1,R}(A_b+Z)$ before applying the chord addition formula. The discarded $E_{1,R}(Z)$ has coefficient zero. Change to the common lattice by the marked isomorphism of period lattices, using $E_{1,\alpha L}(\alpha z)=\alpha^{-1}E_{1,L}(z)$, where the isomorphism scalar $\alpha$ is fixed algebraic. Then distribute each term $E_1(kP+A)$ as $k^{-1}\sum_{[k]T=A}E_1(P+T)$, with $k=v f/f_R$, $v\in\mu_6$. The preimages are nonzero old torsion because $A$ is a primitive old mark, and are killed by $f$. For each $v$ the total coefficient is proportional to $\sum_b\bar\epsilon_R(b)=0$. This proves (1), with the factor $1/(6f_R)$ from the original definition included in $r_T$. The same argument applies to $C$.

Let $a$ be any integral representative of a physical class $h\in G$ and take $b,d\in\mathcal O_K$ with $ad-b\lambda=1$. Put $A_h=\left(\begin{smallmatrix}a&b\\\lambda&d\end{smallmatrix}\right)$. Write $\Phi(A)(u,v)$ for Sczech's cocycle on the period lattice $L$, in the convention of [Sczech, *Dedekind sums and power residue symbols*, §4, Theorem 9](https://www.numdam.org/article/CM_1986__59_1_89_0.pdf). Then the exact characteristic-zero correlation is
$$
          6c_R J_R(h)=-\sum_{T,S}r_Tt_S
                             \Phi(A_h)(\lambda T,S-aT).               \tag{2}
$$
Indeed $6c_R J_R(h)=\lambda^{-1}\sum_{P\in E_C[\lambda]}
 F_{R,\lambda}(P)F_{C,\lambda}([a]P)$. Here $P=0$ contributes zero and all six choices within each orbit agree. In Sczech's formula for a matrix with nonzero lower-left entry $\lambda$, take $u=\lambda T$ and $v=S-aT$. Then $u^*=au+\lambda v=\lambda S$. In the product in his last sum the two arguments at $w\in L/\lambda L$ are precisely $w/\lambda+T$ and $aw/\lambda+S$. Neither $u$ nor $u^*$ is zero in $\mathbf C/L$, since $\lambda$ is prime to $f$. Thus the two terms containing $E_0$ vanish ($E_0$ is zero off the lattice). The remaining two boundary terms depend only on $u$ and on $u^*$, respectively, up to scalar matrix factors. Summing over the other mark kills each by (1). The minus sign in (2) is the sign of the product term in the definition of $\Phi$. This identifies the full old weighted sum, including its translations, with the indicated cocycle evaluation.

## Fixed-level period and integral classes

For every $h$ make the two additional choices $a\equiv d\equiv0\bmod f$. These are possible independently by lifting a chosen representative modulo $\lambda$ and its inverse modulo $\lambda$ using CRT. The determinant condition determines $b$. Consequently all the matrices at this $\lambda$ have the same reduction
$$
                  A_h\equiv \begin{pmatrix}0&-\lambda^{-1}\\
                                            \lambda&0\end{pmatrix}
                                    \pmod f .
$$
Fix once for each occurring residue $l=\lambda\bmod f$ a lift $W_l$ of this matrix in $\mathrm{SL}_2(\mathcal O_K)$; for instance use any one of the just-constructed matrices for a prime in that residue. Then $\gamma_h=A_hW_l^{-1}\in\Gamma(f)$, and $(\lambda T,S-aT)=(lT,S)$ at the fixed level. Sczech's cocycle satisfies
$\Phi(AB)(u,v)=\Phi(A)(u,v)+\Phi(B)((u,v)A)$.
Every $\gamma\in\Gamma(f)$ fixes both torsion coordinates. Define
$$
      L_{R,l}([\gamma])=-\frac1{6c_R}\sum_{T,S}r_Tt_S
                                               \Phi(\gamma)(lT,S).
$$
This is a homomorphism $M\to\overline{\mathbf Q}$, with values in a fixed number field by the CM algebraicity statement immediately following Sczech's Theorem 9. Equation (2) becomes
$$
                J_R(h)=L_{R,l}([\gamma_h])+b_{R,l}                  \tag{3}
$$
where $b_{R,l}$ uses $W_l$ in the same finite sum. Both the fixed term and the homomorphism depend on $l,R$, and do not vary with $q$ within the old residue class. If an auxiliary lift changes, the period in (3) remains exactly unchanged. A change of the representative for $h$ in its $\mu_6$-orbit also preserves that value. The integral classes need not be independent of these choices.

For completeness $\mathrm{SL}_2(\mathcal O_K)$ is generated by the Weyl inversion, unit diagonals and the two upper translations by $1,\omega$. This follows by Euclidean row reduction in the Eisenstein integers. The fixed-index subgroup $\Gamma(f)$ is finitely generated by Schreier rewriting, so $M$ is finitely generated. Only finitely many period forms and constant terms occur. After multiplying by a single nonzero rational integer they all take algebraic integral values in one fixed number field. Thus the forms can be reduced at every sufficiently large study prime. One may apply the normalized field trace to $K$ to all periods and constants in (3), since every actual left side is in $K$. This gives $K$-valued forms on the whole of $M$ and costs only another fixed denominator.

Choose a generator $\sigma$ for $G$ and construct one such $\gamma_h$ for every physical class. The two classes are
$$
              B_i(q)=\sum_{\ell=0}^{m-1}\binom{\ell}{i}
                                      [\gamma_{\sigma^\ell}]\in M,
                                   \qquad i=2,3.
$$
In characteristic zero the corresponding moment of $J_R$ is
$L_{R,l}(B_i(q))+\binom m{i+1}b_{R,l}$. For $p>i+1$ with $p^j\mid m$ the fixed term vanishes modulo $p^j$, outside the fixed denominators. All three references use exactly the same classes. In the notation $H(y)=D_0\sum_R s_R y^{-b_R}J_R(y^2)$ of the reconstruction, choose the scalars $s_R$ once for each old class. Define $L_l=D_0\sum_R s_R L_{R,l}$. Then
$$
 \begin{split}
      [Z^2]H(1+Z)&\equiv4L_l(B_2(q))\pmod{p^j},\\
      [Z^3]H(1+Z)&\equiv8L_l(B_3(q))\pmod{p^j}
                  \quad\text{if }[Z^2]H(1+Z)\equiv0\pmod{p^j}.       \tag{4}
 \end{split}
$$
The degrees zero and one vanish to this precision for the original $d_C$ and hence for each $J_R$. If the quadratic of $H$ vanishes, the original quadratic also vanishes: the multiplier has unit augmentation on the $p$-quotient and squaring the coordinate has unit linear coefficient $2$. Therefore the quadratic of *each* $J_R$ then vanishes. Substituting $y=1+Z$ now gives the factors $4,8$ without contributions from the translates or from lower terms. The group orders cause no extra ambiguity because the binomial coefficients of positive degrees through three in $(1+Z)^{p^j}-1$ are all divisible by $p^j$ for $p>3$. The constant-term calculation for $i=3$ uses $p>4$. The unit and coordinate comparisons to the original marked ideal are unchanged.

## Size of the fixed alphabet

Each physical column in (3) admits an exact finite calculation using a number of Euclidean divisions $O_f(\log(2q))$. Choose $a,d$ by CRT in a bounded fundamental cell for the ideal $(f\lambda)$, so both have size $O_f(\sqrt q)$. Apply nearest-quotient Euclidean reduction to $(a,\lambda)$: a nonzero norm of a remainder is at most one third the preceding divisor norm, by the covering radius of the Eisenstein lattice. Only logarithmically many quotient digits occur. The resulting word for $A_h$ can include a final translation fixing its first column. Each digit $z=n_1+n_2\omega$ can be processed with a bounded number of signed integer coefficients, even when its absolute value is large. In fact factor $U_z$ into its fixed residue modulo $f$ and powers of the two commuting translations $U_f,U_{f\omega}$, which act trivially on all the torsion labels. The cocycle rule then gives their contributions linearly in the two exponents. Weyl and unit factors, and the finitely many residue translations, permute the same fixed $E_C[f]^2$. This gives an exact integer-linear expression in a fixed finite list of period values for each column. It gives control of the two original moments by fixed-level homology. Showing that the evaluations in (4) escape the indicated divisibilities for infinitely many study primes is still necessary.
