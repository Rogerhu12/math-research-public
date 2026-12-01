# The full nonsplit quaternary neighbor operator at every Fourier index

**已证明。** 对 \(I=\mathbf Q(i),K=\mathbf Q(\sqrt{-7})\) 的固定四元格，若 \(q\nmid 2\cdot7\cdot137p\) 在二域恰一分裂，真自对偶 \(q\)-邻格全和满足下述逐系数公式。所有 \(q\mid n\) 指标、各给定的邻格 \(M_t\) 及原 \(2,137,p\) 标均可保留。原分裂环素方案在固定球特征线上得到一个单位；完整变化特征投影的导数仍须另付。

Let \(V=I\oplus K,\ Q=N_I+N_K\). Fix a totally positive Fourier index convention \(Q(x)=n\) on this positive definite rational space. Locally at the odd prime \(q\) let \(M_q\) be self-dual with nonsquare discriminant. This is the case when \(q\) splits in exactly one of \(I,K\): at \(q\) one norm plane is hyperbolic and the other is the norm of the unramified quadratic extension. We take the spherical test \(1_{M_q}\) at this one place. Keep arbitrary fixed marks away from \(q\), a fixed archimedean harmonic polynomial, and an actual global lattice in their genus. The resulting series at this marked vertex is written
\[
 F_M(z)=\sum_{n\ge0}a_n(M)z^n,\qquad
 a_n(M)=\sum_{\substack{x\in M\\ Q(x)=n}}\Phi(x).
\]
One can equivalently use an away-from-\(q\) Schwartz function in this formula and sum over the rational space with the specified local conditions. Assume that the other factors have actual scalar transport \(\Phi(qx)=s\Phi(x)\), with \(s\) invertible in the coefficient field. It suffices that this hold at the precision of an asserted congruence. If the marks are permuted rather than scaled, retain the simultaneous scalar-transport operator on their entire array throughout the count. For the theorem on the original Gaussian and quartic ideal weights below the scalar will be explicit; there is no summation over unmarked vertices in the assertion.

## Primitive transport and tangent lines

Let \(D\) range over the \(q^2+1\) isotropic projective lines in \(M_q/qM_q\). This count follows, for instance, by writing \(V(k)=k'\oplus k^2,\ Q(x,y_+,y_-)=Nx+y_+y_-\) for \(k=\mathbf F_q\), \(k'=\mathbf F_{q^2}\): the chart \(y_+=1\) gives \(q^2\) lines and \(y_+=0\) one. Choose a lift \(e_D\) of a generator of \(D\) with \(q^2\mid Q(e_D)\), possible by smoothness of the nonzero special quadric. Write \(B_Q\) for the polar form. The true neighbor lattice is
\[
 M(D)_q=\{v\in M_q:B_Q(v,e_D)=0\bmod q\}+A\,e_D/q,\qquad A=\mathbf Z_q .
\]
The away-from-\(q\) lattice and all its marks are unchanged. These are self-dual neighbors; changing the generator or admissible lift leaves the lattice unchanged. This follows from a local hyperbolic basis lifting \(D\), with the two hyperbolic directions scaled by reciprocal powers of \(q\). Write \(T_q^O F_M=\sum_D F_{M(D)}\), counting every edge with multiplicity even when two globally marked endpoints happen to agree.

A rational \(x\) of norm \(n\) integral in a neighbor but not in \(M_q\) has \(y=qx\in M_q\) primitive and \(q^2\mid Q(y)\). Conversely any such \(y\) determines a unique \(D=k\bar y\), and \(y/q\) lies in \(M(D)_q\): writing \(y=u e_D+qv\) with \(u\in A^\times\), the norm condition gives \(B_Q(e_D,v)=0\bmod q\). Consequently the **entire** nonintegral contribution to \([z^n]T_q^O F_M\) is
\[
 s^{-1}a_{q^2 n}(M)-a_n(M).
\]
Indeed \(a_{q^2 n}\) counts also the vectors divisible by \(q\), precisely the \(q\)-multiples of the original norm-\(n\) inputs after transporting all the other weights. This argument uses actual vectors; choosing one representative per global isometry class without the edge multiplicity changes the formula.

For \(x\in M_q\), membership in \(M(D)_q\) is equivalent to \(D\subset\bar x^\perp\). There are three possibilities:
* If \(Q(\bar x)\ne0\), the nonsingular ternary perpendicular has a conic with \(q+1\) rational projective points. One can see this by diagonalizing and finding an isotropic point by counting square classes in the finite field, then parametrizing its conic by the lines through that point.
* If \(\bar x\ne0\) is isotropic, the tangent section contains exactly its one line. A different line in the tangent plane would span a two-dimensional totally isotropic space with it, contradicting the nonsquare determinant in dimension four.
* If \(\bar x=0\), all \(q^2+1\) lines occur. On the norm-\(n\) shell the total weight of these vectors is \(s\,a_{n/q^2}(M)\), with the usual zero convention for nonintegral indices.

Thus, for \(n>0\),
\[
 [z^n]T_q^O F_M=
 \begin{cases}
     s^{-1}a_{q^2 n}+q a_n,&q\nmid n,\\
     s^{-1}a_{q^2 n}+q^2s\,a_{n/q^2},&q\mid n .
 \end{cases}                                                      \tag{1}
\]
In particular for \(q\parallel n\) there is no final term. For \(n=0\) the original positive harmonic or Gaussian marking kills the constant vector; for the scalar constant coefficient with trivial marks the same count gives \((q^2+1)a_0\).

## Classical Hecke normalization

For a classical weight \(k_0\) theta series with the actual scalar marks at \(q\), let \(b_q=\chi(q)q^{k_0-1}\) be its classical good-Hecke determinant factor. In the present nonsquare-discriminant quaternary normalization \(b_q=-q s\). For instance, a degree \(d=k_0-2\) harmonic and an away mark of scalar \(\vartheta(q)\) give \(s=q^d\vartheta(q)\); the theta character at \(q\) is the discriminant character \(-1\) times this scalar tame character in the normalized convention. One can instead check \(b_q=-qs\) directly for each of the two original ideal weights as below. The good operator \(T_{q^2}=T_q^2-b_q\) has coefficients
\[
 [z^n]T_{q^2}F_M
 =a_{q^2 n}+\mathbf 1_{q\mid n}\,b_q a_n+b_q^2 a_{n/q^2}.
\]
Equation (1) therefore gives
\[
                   (T_q^O-q)F_M=s^{-1}T_{q^2}F_M.                 \tag{2}
\]
For a nonzero unmarked constant coefficient the index-zero Hecke convention gives \(1+b_q+b_q^2\); the constant-weight case \(s=1,b_q=-q\) agrees with the direct count after subtracting \(q a_0\). The original cuspidal uses require only positive indices.

In particular (2) holds on **each** of the marked self-dual neighbors \(M_t\) of the fixed lattice. The first step may have selected \(M_t\) with a residue-dependent Fourier weight. The second, full-neighbor step in (2) still retains the marks of that selected vertex, since it applies there with its spherical local lattice and the fixed transported data away from \(q\). An arbitrary scalar toric weight on the *second* neighbor is not represented by \(T_q^O\).

For the split ring-prime construction \(q\) is split in \(K\), inert in \(I\), \(q\equiv1\bmod p^a\), and \(\chi_{137}(q)=-1\). With \(u=q^{\kappa-1}\), the Gaussian primary ideal value of the rational scalar \(q\) is \(-q\); its odd \(\kappa-1\) power gives \(s=-u\). The \(K\)-ring class character on a rational ideal is 1. In the product of the two theta nebentypes the Gaussian weight-\(\kappa\) form has trivial nebentype and the \(K\) form has \(\chi_K(q)=+1\). Thus \(k_0=\kappa+1\) and \(b_q=q^\kappa=-qs\) in the physical expansion. In the opposite, inert ring-prime construction \(q\) splits in \(I\) and is inert in \(K\), so \(s=q^{\kappa-1}\), \(b_q=-q^\kappa\), and the same formula applies to a full unweighted outer step. Both verifications use scalar multiplication in the actual Gaussian ideal convention, and not a choice of orientation at an individual neighbor.

For example, the split regular two-ray calculation has a scalar array of the form
\[
  -\frac{u^2}{8}\sum_{t\in k'^\times}d(Nt)\,
          \big((T_q^O-q)F_{M_t}\big)_n .
\]
Equation (2) places its entire outer factor on the usual \(T_{q^2}\) at the good prime of these spherical marked series; their inner sum remains intact. On the **fixed upper spherical** characteristic-zero form \(H_\kappa=\theta_K(\nu\Lambda)\) this acts by
\(s^{-1}(a_q(H_\kappa)^2-b_q)\). Its residue on the weight branch through the distinguished weight-one form is a unit: the two residual values of \(\nu\) at the split primes are opposite since \(\nu^2=\chi_{137}\circ N_K\), and \(b_q\equiv1\bmod p\) on the specified ray. The good-Hecke adjoint may be used in the Petersson pairing with its usual nebentype factor, which is trivial at this split \(q\). This scalar calculation applies after projection on that fixed unramified line. In a varying level-\(q\) family, the \(U_q\) operator, any nonzero old constant term and the first variation of its projection must still be handled by the genuine two-ray comparison; (2) alone does not identify those projections.

Sources for the harmonic theta and normalization conventions include [Walling, *The Eichler Commutation Relation for theta series with spherical harmonics*](https://doi.org/10.4064/aa-63-3-233-254). The primitive and imprimitive counts above directly give the required normalization at this vertex.