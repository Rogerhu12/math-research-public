# The full integral two-branch algebra and a primitive global period functional

**会话核验：2026-11-30。** 接续[全部实际 p³ 谱](R1082-full-horizontal-p3-spectrum-and-two-physical-galois-orbits.md)及[固定全周期单位参照](R1082-single-wild-orbit-first-digit-and-fixed-complete-unit-reference.md)。根核真实整对应 N、饱和 old 商与其整对偶，而非假设 old/new 正交分解在整格上成立；所得两支代数只在原指定物理完成域中使用。

Work on the same fixed scalar definite module, with its true tame compact, the same good-away idempotent $\mathcal P$, and either sign at conductor exponent three. Write $\mathcal O=\mathcal O_\Phi$, for the fixed unramified coefficient base, and $n=(p-1)/2$. Let $Q_\pm$ be the localized, signed integral three-path space modulo the sum of the two complete endpoint-old images. Let $M_\pm$ be the signed localized simultaneous kernel of the two integer traces. The preceding result proves saturation of the old sum and gives rank $2n$ for each module. In particular $M_\pm$ is the actual integral characteristic-zero new lattice. We do not use the orthogonal projection from the full integral lattice onto it.

On the two affine coordinate fibers of an oriented central edge take the following integral correspondence:
$$
 (Nf)(r,k)=\sum_{u\in\mathbf F_p^\times} f(r+u,k+u^{-1})
                                          -(p-1)f(r,k).
 \tag{20}
$$
It respects the actual tame data. Changing the two charts by affine maps with reciprocal slopes permutes the translating pairs $(u,u^{-1})$, and reversal interchanges the two coordinates, preserving their set. Thus (20) is independent of chart origins, commutes with good-away Hecke and with reversal, and is self-adjoint: replacing $u$ by $-u$ reverses a translation. Equivalently it is the spherical correspondence of the stabilizer of the three-path on this union of translations at the central edge. It preserves both the old sum and the new kernel. No division has been made in defining it.

On the $t$ Fourier summand of (11), its eigenvalue is
$$
                 x_t=K_t(1,1)-(p-1).
$$
Indeed on $(a,b)$ the eigenvalue before the subtraction is $\sum_u\zeta^{a u+b/u}=K_{ab}(1,1)$. Formula (16) shows $x_t\equiv-[t]\lambda_0\bmod\lambda_0^2$. Thus each $x_t$ is a uniformizer of $\mathcal O'=\mathcal O_{\Phi(\zeta+\zeta^{-1})}$, and the difference of any two distinct $x_t$ has exactly one $\lambda_0$. There are two physical Galois orbits, the squares and the nonsquares, of degree $n$. Let $F_s,F_n$ be their respective monic polynomials over $\Phi$. They are Eisenstein, and
$$
 R=\mathcal O[X]/(F_s F_n),\qquad X\longmapsto N                 \tag{21}
$$
acts on $Q_\pm$ and $M_\pm$. This action is faithful, since in characteristic zero every $t$ occurs once at each sign. All good Hecke operators commute with it.

## The integral cyclicity

On the polynomial flag of the residue fibers, binomial expansion of (20) on $r^i k^j$ only retains the terms with the two binomial indices congruent modulo $p-1$. The constant term of the operation has already been subtracted. At positive degrees the first term is
$$
                  -ij\,r^{i-1}k^{j-1}.
$$
All remaining terms lower total degree by at least four when $p>5$. The two exceptional differences of indices $\pm(p-1)$, when they occur, give functions of one variable alone and are zero in the old quotient. These statements are compatible with all changes of charts because (20) itself is. In the localized signed quotient the only graded terms are $i=j=1,\ldots,p-1$, each of dimension one, as proved using both old faces and all the finite Serre weights. Between consecutive nonbottom grades the first term therefore induces multiplication by $-i^2$ on the same signed old Iwahori eigenline. The coefficient is nonzero at every step. Terms of smaller degree in a representative lower by at least two more and cannot change this consecutive graded map. It follows that $N$ on $Q_\pm/p Q_\pm$ is a single nilpotent Jordan block of length $p-1$.

Lift any cyclic residual vector to $Q_\pm$. Its first $p-1$ powers under (20), including power zero, form a basis over $\mathcal O$ by Nakayama and the known integral rank. Consequently $Q_\pm$ is free of rank one over the actual order $R$. The weighted counting pairing on the full integral scalar module is perfect: in a basis of genuine tame orbit indicators the diagonal masses are reciprocals of $p$-prime stabilizer orders. A common Haar rescaling may be fixed at the initial level by taking this counting normalization throughout; both trace kernels and the old sum are unaffected. The good Hecke system of the rational $h$ and the sign idempotents are self-dual; one can equivalently take their dual projectors on the paired copy. Therefore $M_\pm$ is the integral dual of $Q_\pm$, with $N$ self-adjoint. For the monic order (21), taking the coefficient of $X^{2n-1}$ in the reduced representative gives a perfect multiplication pairing on $R$: its matrix on the successive powers has units on the antidiagonal and zeros below that total degree. Hence $R^\vee$ is free of rank one over $R$, and so is $M_\pm$. In particular its own reduction is a single Jordan block, even though the quotient and the kernel have not been identified by an integral orthogonal decomposition.

Both normalized component orders of (21) are $\mathcal O'$, because a uniformizer of this totally ramified degree-$n$ field generates its integer ring over $\mathcal O$. Evaluation embeds $R$ into $\mathcal O'\times\mathcal O'$. At $x_1$ one has
$$
 v_{\lambda_0}(F_n(x_1))=n,\qquad
 v_{\lambda_0}(F_s(x_{-1}))=n,
$$
by the exact valuations of the pairwise differences. Hence these two elements generate $p\mathcal O'$ on their respective components. The basic polynomial remainder sequence identifies $R$ with the pairs whose reductions agree in $k[X]/X^n$, where $k$ is the residue field of $\mathcal O$ and reduction on the two components uses $X=x_1$ and $X=x_{-1}$, respectively. Indeed the last term of the sequence is $\mathcal O[X]/(F_s,F_n)$, identified on either normalized component with its quotient by the other polynomial; it is precisely $\mathcal O'/p$. This proves that the conductor of this specific integral order in its normalization is $p\mathcal O'\times p\mathcal O'$. Good Hecke operators act on the integral rank-one $R$ module by elements of $R$. No claim about a global coefficient order at a second, unselected prime of a Hecke field is made.

## A genuine generator of the full toric dual

Use the positive sign and the subray $(137/p)=1$ of the fixed $L_0=\mathbf Q(\sqrt{-274})$ comparison (19). Regard
$$
 \Lambda_0(m)=\mathcal T_{L_0,3}(C m),\qquad
 \Lambda_L(m)=\mathcal T_{L,3}(m)
$$
as actual $\mathcal O$-linear functionals on $M_+$. Choose the same fixed Haar and algebraic normalizations as before, excluding their finitely many denominators. The fixed tame operator $C$ acts only at the indicated old finite places. The integral new lattice is saturated in the complete localized module, since it is the intersection of kernels with torsion-free targets. Thus the reduction in (13) of a primitive $Y_{t,+}$ after base change to $\mathcal O'$ gives a nonzero vector in $M_+/pM_+$. It is killed by $N$, as its eigenvalue $x_t$ reduces to zero. By the single Jordan-block result it spans the entire socle $\ker N$ of that residue module. Formula (19), based on the full $L_0$ Picard period of the fixed $E_{274}$ and its rank-zero twist $E_1$, shows that $\Lambda_0$ is nonzero on this socle. On $k[X]/X^{2n}$ this is exactly the condition for a linear functional to generate its dual as module over itself, by the perfect coefficient pairing. Nakayama now gives that $\Lambda_0$ is a generator of the *whole integral* $R$-dual of $M_+$.

In particular there is a unique $H_L\in R$ such that
$$
        \Lambda_L(m)=\Lambda_0(H_L m)\qquad(m\in M_+),\qquad
 H_L(x_t)=\frac{P_{+,t}(L)}{P_{+,t}(L_0;C)}.                     \tag{22}
$$
All the original tame tests, the two orientations and the complete Picard sums occur on both sides. The fieldwise ratios are integral simultaneously and satisfy the order congruence just proved. Write $H_L=\sum_{j<2n} h_j X^j$. Its constant coefficient is zero modulo $p$ by the old vanishing at $L$ and nonvanishing at $L_0$. With $\bar u_0$ the common nonzero residue of $P_{+,t}(L_0;C)$, formula (18) yields
$$
              \bar h_1=\mathcal T_{L,3}(\mathcal P Z)/\bar u_0 .
 \tag{23}
$$
Here $n>1$, $x_t=-[t]\lambda_0+O(\lambda_0^2)$, and the term $h_0\in p\mathcal O$ disappears modulo $\lambda_0^2$. Thus (23) is the honest linear coefficient of a single integral algebra element in an explicitly specified coordinate, not a subtraction of ratios with uncontrolled denominators. Under $v_\lambda(t_p)\ge2$ it reads the actual far first coefficient divided by the fixed residual unit. The argument does not decide the nonvanishing of $\bar h_1$ or give an implication from it to usual Selmer finiteness without the remaining opposite-cusp comparison.
