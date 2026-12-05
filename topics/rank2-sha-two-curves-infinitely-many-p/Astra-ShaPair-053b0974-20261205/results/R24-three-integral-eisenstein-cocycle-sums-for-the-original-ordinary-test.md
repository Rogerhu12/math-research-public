# R24. Three integral Eisenstein cocycle sums for the full original ordinary fourth-divisibility test

**Proved intermediate comparison.** The required horizontal nonvanishing is not proved.

Put \(I=\mathbf Q(i)\), \(E:y^2=x^3-x\), \(D=d/\omega_E\), and take a sufficiently large split study prime \(p=\pi\alpha\), with the original primary \(\pi\) and \(\alpha=\bar\pi\). Write \(m=p-1\). For \(d=137,219\), use the original \(f_d=D\log R_d\), the two simple-pole kernels \(u_1=w,\ u_2=w(w\circ[2])/2\), and the normalized complete traces \(N_{j,h,d}(r)\) of [#84 R28 (4)–(8)](../../Astra-ShaPair-93e06dda-20261205/results/R28-two-fixed-kernels-for-the-full-original-ordinary-fourth-digit.md), commit 7fc40e2c32c3b7c262827522e3985ff0ec7d6403. In particular \(N_{j,h,d}(r)=p^{-1}\sum_{a\ne0}\lambda_{a,j,h}(r)\sum_{T\in E[\pi]}u_j([a]T)D^jf_d(T)\), with the given Gaussian representatives \(\lambda_{a,j,h}(r)\equiv(r/m)\omega(a)^{-j}\pmod{\pi^h}\). All residues are at the same selected place.

We construct integral values \(J_{k,j,d}(A)\) of derivatives of a fixed old-level cocycle. Set
\[
    V_{k,j,d}=\sum_{a\in\mathbf F_p^\times}\omega(a)^{-k}J_{k,j,d}(A_a)
    \quad (1\le k\le j\le2)
\]
with the matrices defined below. For any \(h\ge1,\ r\in\mathbf Z_p\),
\[
\begin{aligned}
 \alpha N_{1,h,d}(r)&\equiv(r/m)\pi V_{1,1,d},\\
 \alpha N_{2,h,d}(r)&\equiv(r/m)(-2\pi V_{1,2,d}+\pi^2 V_{2,2,d})
                                      \pmod{\pi^h}.                 \tag{1}
\end{aligned}
\]
The matrices can depend on \(h\). In particular at \(h=4\) the actual criterion, with the original large-prime exclusions, becomes
\[
 v_\pi(c_p(d))<4\quad\Longleftrightarrow\quad
     3V_{1,1,d}-\tfrac12 V_{1,2,d}+\tfrac{\pi}{4}V_{2,2,d}
                                   \not\equiv0\pmod{\pi^3}.          \tag{2}
\]
Thus the two weight-one sums require three digits and the weight-two sum two. The earlier Gaussian lift uses four digits for both complete kernels. Formula (2) only gives finiteness of the usual primary group at primes where the sufficient original test succeeds.

## The shifted cocycle and its integral derivatives

Use the physical complex parameter \(z\) with \(dz=\omega_E\), \(\Lambda=\beta\mathbf Z[i]\), and \(U=E_1^*\) the periodic residue-one zeta kernel of this square lattice. In Sczech's notation it is \(E_1\), given by analytic continuation. For \(A=\left(\begin{smallmatrix}a&b\\ c&e\end{smallmatrix}\right)\), \((x^*,y^*)=(x,y)A\), use the sign of the cocycle for which, if \(c\ne0\),
\[
 \Phi(A;x,y)=\mathcal E_A(x,y)+
     \frac1c\sum_{s\in\Lambda/c\Lambda}
             U((as+x^*)/c)\,U((s+x)/c).                              \tag{3}
\]
This changes the overall sign of Sczech's printed cocycle, whose Dedekind term is \(-D(a,c;x,y)\). The four terms in \(\mathcal E_A\) are scalar multiples depending on \(A\) of \(E(x),E(x^*),E_0(x)E_2(y),E_0(x^*)E_2(y^*)\); for \(c=0\) only the corresponding upper triangular terms occur. Off the lattice \(2E=\wp-U^2\), and \(E_0\) is zero there. The identity for this sign convention is
\[
 \Phi(AB;v)=\Phi(A;v)+\Phi(B;vA).
\]
See R. Sczech, *Dedekind sums and power residue symbols*, Compositio Math. 59 (1986), §4, pp. 100–101, Theorem 9. [Original paper](https://www.numdam.org/item/CM_1986__59_1_89_0/)

Let \(\mathcal X_j,\mathcal Y_d\) be the nonzero fixed tame poles of \(u_j,f_d\), and \(r_X,s_Y\) their residues against \(\omega_E\). Both residue sums are zero. Choose a fixed integer \(N_0\) killing these points for both original curves and both kernels. For each \(a\ne0\) choose Gaussian integers \(a^\sharp,e^\sharp\) with
\[
 a^\sharp\equiv\omega(a)\pmod{\pi^h},\quad
 e^\sharp\equiv a^{-1}\pmod\pi,\qquad a^\sharp\equiv e^\sharp\equiv1\pmod{N_0},
\]
and put \(A_a=\left(\begin{smallmatrix}a^\sharp&(a^\sharp e^\sharp-1)/\pi\\\pi&e^\sharp\end{smallmatrix}\right)\).
For a pair of poles set \(x=-\pi Y,\ y=a^\sharp Y-X\), so \(x^*=-\pi X\). All marks here mean classes modulo \(\Lambda\). Define
\[
 J_{k,j,d}(A_a)=\sum_{X,Y}r_Xs_Y\,
     (\partial_x^k\partial_y^{j-k}\Phi)(A_a;x,y),
                                                               \tag{4}
\]
where \(\partial\) is holomorphic Wirtinger differentiation in the indicated physical parameter. No division by a factorial is used.

There is a **fixed** number field and a single fixed nonzero integer clearing denominators of every (4), independent of \(p,h,a\) and the lifts. To prove this, partition by the finitely many \(\pi\bmod N_0\); the pair \((x,y)\) and the reduction of \(A_a\) modulo \(N_0\) are then fixed. The group \(\Gamma(N_0)\) is finitely generated: Euclidean division generates \(\mathrm{SL}_2(\mathbf Z[i])\) by elementary matrices for \(1,i\) and a row interchange, and the kernel of reduction has finite index. Use a finite symmetric generating set and one fixed representative \(A_0\) for each indicated coset. In a word \(A_a=\gamma A_0\), all prefixes within \(\Gamma(N_0)\) fix the old mark. Its first component is nonzero; its first component after \(A_0\) is nonzero too. Thus every cocycle identity can be differentiated on a neighborhood where the first and transformed first components are off the lattice. Both \(E_0\)-terms there vanish identically, including when a second component belongs to the lattice. The holomorphic derivative tensor of order \(j\) composes under \(v\mapsto vA\) with the integral symmetric-power matrix (equivalently expand the two linear directional derivatives by the binomial formula). The completed zeta kernel is real analytic there; the linear action is holomorphic, so no antiholomorphic derivative enters. Iteration adds integral transforms of the derivative tensors on the fixed generators and \(A_0\).

Those finitely many tensors have algebraic entries in the physical normalization. Their kernel arguments in (3) are fixed nonlattice torsion points. For a nonzero torsion point \(P\) killed by \(b>0\), the invariant algebraic division-function derivative is \(bU(bz)-b^2U(z)=D\log\psi_b(z)\). At \(z=P+\delta\) its Laurent constant in the invariant parameter is \(-b^2U(P)\), because \(U(b\delta)\) is odd with residue one and no constant. The nonholomorphic linear terms cancel. This proves algebraicity of \(U(P)\); the Laurent constant of the algebraic function in the invariant local parameter is algebraic by its algebraic Taylor change of coordinates. On the square lattice \(\partial_z U=-\wp,\ \partial_z^2U=-\wp'\), since the weight-two completed lattice constant vanishes by rotation. Thus the needed derivatives of \(E,U,E_2\) are algebraic at the regular arguments; the entries in the upper triangular formula have the same property. The residues of the fixed rational kernels are algebraic. The finite list and the integral matrix action prove the uniform denominator assertion. This is needed: differentiating the varying single sum in (3) directly introduces denominators \(\pi^k\) in its \(k\)th first-coordinate derivative.

## The normalized trace and the vanished unweighted term

Write \(u_j(z)=c_j+\sum_X r_XU(z-X)\). Existence follows because the poles are simple and the total residue is zero, so subtracting the periodic kernels leaves a holomorphic elliptic function. The fixed constant is algebraic by evaluation at \(O\). The corresponding expansion of \(f_d\) has constant zero. In fact \(q=y_E/x_E=D\log x_E/2=U(z-T_0)-U(z)\), \(T_0=(0,0)\), by its two residues, oddness and \(2T_0=O\). The original identity \(f_d(z)=2\sum_P\gamma_P q(P+z)\) gives the asserted expansion. See [R19 (7),(8)](R19-complete-dyadic-polynomial-and-fixed-original-robert-residues.md).

Perturb \(Y\) while keeping \(X\) fixed. Its holomorphic directional derivative in (3) is \(-\pi\partial_x+a^\sharp\partial_y\). Since the required derivative acts on \(U(T-Y)\) with respect to \(T\), its operator on (3) is \((\pi\partial_x-a^\sharp\partial_y)^j\). In each derivative component of (4), the two exterior \(E\)-terms only depend on \(Y\) or only on \(X\) after evaluation; all chain-rule factors are independent of the points. They vanish against the other residue sum. Both \(E_0\)-terms vanish on the neighborhood already used. Consequently, with \(G=E[\pi]\),
\[
 \frac1\pi\sum_{T\in G}(u_j([a]T)-c_j)D^jf_d(T)
   =\sum_{k=0}^j{j\choose k}\pi^k(-a^\sharp)^{j-k}J_{k,j,d}(A_a).
                                                                    \tag{5}
\]
The factor on the left is \(1/\pi=\alpha/p\). The omitted constant contributes \(c_j\alpha H(D^jf_d)\sum_a\lambda_{a,j,h}(r)\) to the sum, where \(H\) is the normalized Haar integral. This vanishes modulo \(\pi^h\): the exact nontrivial Teichmüller character sums to zero, and \(H(D^jf_d)\) is integral on the connected finite flat group by R28 (4).

The unweighted component satisfies the stronger exact identity
\[
                  \sum_{a\ne0} J_{0,j,d}(A_a)=0.                     \tag{6}
\]
Indeed differentiating only \(y\) in (3) differentiates only its first kernel with multiplier \(1\). Thus \(J_{0,j,d}(A_a)=\pi^{-1}\sum_{T\in G} D^j u_j([a]T) f_d(T)\), where the derivative is taken before evaluation. The term at \(O\) vanishes since \(f_d(O)=0\). For \(T\ne O\), the sum over \(a\) of \(D^j u_j([a]T)\) is independent of \(T\). Finally \(\sum_{T\in G}f_d(T)=0\). To see the last equality, the physical distribution relation is
\[
 \sum_{T\in G}U(z+T)=\pi U(\pi z).
\]
Both sides have the same principal parts and antiholomorphic linear derivative since \(p=\pi\bar\pi\); their holomorphic elliptic difference is constant, and oddness makes it zero. Since the primary \(\pi\) preserves the dyadic marking, fixes \(T_0\), and permutes the old odd markings with common sign \((p/d)\), the displayed formula gives \(\sum_{T\in G}f_d(z+T)=\pi(p/d)f_d(\pi z)\). This proves (6) in characteristic zero.

Multiply (5) by the prescribed \(\lambda_{a,j,h}(r)\) and sum. By the uniform integrality of each (4),
\[
 \lambda_{a,j,h}(r)(a^\sharp)^{j-k}
              \equiv(r/m)\omega(a)^{-k}\pmod{\pi^h}
\]
may be used separately in every component. Equation (6) removes \(k=0\), and the remaining signs in (5) give (1). Combining (1) at \(r=1,h=4\) with #84 R28 (6) gives (2), since \(\alpha\) and \(m\) are units. The lifts or their matrix representatives may change the individual residual sums; the complete congruence (1) uses one coherent set of choices.

The earlier [mother R1081](../../../rank2-sha-infinitely-many-p/results/R1081-complete-norm-cycle-sczech-parabolic.md) uses the same shifted cocycle without marking derivatives on a different CM curve and auxiliary norm cycle. Here finite generation gives integral derivative components for the original two ordinary rows, and the complete unweighted component vanishes. A nonzero evaluation on a single group element does not determine the remaining weighted sums in (2). Their horizontal nonvanishing, and both requested usual Tate–Shafarevich assertions, remain open.
