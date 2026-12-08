# R1358 — 高斯有限权原单位的三个整数普通范数项

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-three-integral-ordinary-norm-terms-in-the-gaussian-finite-weight-unit.md)。以下保留全部证明正文。

# The three integral ordinary norm terms in the Gaussian finite-weight unit

Let \(K=\mathbf Q(i)\), \(E:y^2=x^3-34^2x\), and take \(p\) sufficiently large and completely split in \(D=K((34/3)^{1/4})\). Write \(p=P\bar P\) and \(\pi=\psi_E(P)\), \(\bar\pi=\psi_E(\bar P)\), so that \(\pi\bar\pi=p\). We use the same external \(P\)-adic embedding of the Gaussian character as in the [finite-weight cup](../notes/2026-12-08-a-fixed-real-quadratic-brauer-target-for-the-two-gaussian-elliptic-unit-families.md), and the **physical** completion at \(\bar P\) to read its unramified coordinate. Write \(c=\bar\pi\bmod\pi=a_p(E)\bmod p\in\mathbf F_p^\times\), and \([c]\in\mathbf Z_p^\times\) for its Teichmüller lift. All valuations have \(v_p(p)=1\).

Here is a finite algebra of rank \(p-1\) over \(\mathbf Z_p\), with a specified generator \(X\), in which the entire three-digit test is a single coefficient. Construct \(X\) below and put \(M=p-1\). For the fixed tame conductor \(\mathfrak f\) of \(\psi_E\), fix a primitive point \(T\in E[\mathfrak f]\). For a unit \(b\bmod\mathfrak f\) let \(T_b=[b]T\) and define \(\epsilon(b)\in\mu_4\) by \(\psi_E((b))=\epsilon(b)b\) for \(b\) prime to \(\mathfrak f\). Only the value of \(\epsilon\) is extended by the external coefficient embedding. Enlarge the physical unramified base to contain the fixed tame points when computing individual terms. Let \(\theta_5\) be Kato's theta function for integer smoothing 5 and the given elliptic curve. Fix a strict integral coordinate \(Y\) on the connected formal group for which \([\bar\pi](../notes/Y)=\bar\pi Y+Y^p\), and write \(Q(Y)\) for the formal point. Write \(Z\) for the universal point of \(E[\pi]\setminus\{O\}\) in the physical étale algebra. For \(n\ge1\) define
\[
 C_n=[X^1]\sum_{b\in(\mathcal O_K/\mathfrak f)^\times}\epsilon(b)^{-1}
       [Y^n]\log\theta_5\big(T_b+Z+Q(Y)\big).                       \tag{1}
\]
For \(n>0\) the coefficient is purely algebraic: take \(1/n\) times the coefficient of \(Y^{n-1}\) in the logarithmic derivative. The notation \([X^1]\) uses the unique representative of degree \(<M\) modulo \(X^M-[c]\). In particular no arbitrary projection of the \(Y\)-coefficients is implicit.

There is an integral scalar \(L\in\mathbf Z_p\) with
\[
 (p-[c])L\equiv -\frac{p-1}{p}
   \sum_{k=1}^3(-\bar\pi)^k C_{k(p-1)}
     \pmod{p^3}.                                                       \tag{2}
\]
Its valuation is precisely the depth of the unramified local elliptic unit in the finite-weight cup. In particular a nonzero right-hand side modulo \(p^3\) implies that the whole usual \(\Sha(E/\mathbf Q)[p^\infty]\) is finite. This is a statement about the sum of all three terms at the given \(p\). No positive-density or infinitude assertion about that sum is proved here.

## The étale coordinate

Over the good elliptic model at \(\bar P\), \([\pi]\) is étale of degree \(p\), with cyclic geometric kernel. Choose a rational function \(f_\pi\) of divisor
\(\sum_{S\in E[\pi]}(S)-p(O)\). The divisor is principal because the sum of its points is zero; the rational divisor and the elliptic identity give the function over \(K\) up to a scalar. Put
\[
            g_\pi=\pi^{-1}\frac{df_\pi}{f_\pi\,\omega},
\]
where \(\omega\) is the Néron differential. This expression is unaffected by the choice of scalar. One may normalize \(f_\pi\) to have valuation zero at the generic point of the special fiber. Its horizontal zeros are simple away from \(O\) and its pole at \(O\) has order \(p-1\). They have distinct reductions after an unramified extension, since the kernel is étale. These facts give an integral reduction \(\bar g_\pi\), with exactly simple poles along this kernel. For the differential \(\bar g_\pi\omega\) the residues are all \(1/\pi\bmod\bar P\), since the residue at \(O\) before reduction was \((1-p)/\pi\).

For geometric \(S\) in that kernel the translation difference
\(\bar g_\pi(V+S)-\bar g_\pi(V)\) has no poles: its only possible simple polar parts have just been matched via the invariant differential. Write its constant value as \(\lambda(S)\). This is an additive character of the order-\(p\) group with values in the additive group of the residue field, defined over \(\mathbf F_p\). It is **nonzero**. If it vanished, the function \(\bar g_\pi\) would descend by the étale quotient \([\pi]\); the descended function would have exactly one simple pole, at \(O\), impossible on an elliptic curve. Thus \(\lambda\) separates the \(p\) points. Arithmetical Frobenius acts on the étale kernel by \([\bar\pi]\), since this good reduction has CM Frobenius endomorphism \(\psi_E(\bar P)\). Consequently
\[
             \lambda(S)^p=c\lambda(S),\qquad
             \lambda([a]S)=(a\bmod p)\lambda(S).
\]
One can compute \(\lambda\) by evaluating the translation difference at any tame point away from the two pole divisors. No evaluation at the pole \(O\) is necessary.

Let \(A\) be the coordinate algebra of the nonzero étale kernel over \(\mathbf Z_p\). Finite étale algebras here are products of rings of integers of unramified extensions. Set \(X=[\lambda]\), the componentwise Teichmüller lift. Then
\[
 A=\mathbf Z_p[X]/(X^M-[c]),\quad
 [a]^*X=\omega(a)X,\quad \varphi X=[c]X ,
                                                                         \tag{3}
\]
where \(\omega(a)\) is the Teichmüller lift of \(a\bmod p\) and \(\varphi\) is arithmetic unramified Frobenius. The expressions follow first at the geometric finite-field points. Distinctness gives the residue algebra isomorphism, and lifting its finite étale algebra, or Nakayama's lemma, gives (3) integrally. These checks also work after scalar extension to the tame unramified coefficient ring, with \(\varphi\) acting on this ring as well.

For actual finite precision there is a direct construction. Lift \(\lambda\) to any integral unit \(r\) of the finite algebra; one may use the translation difference of \(g_\pi\) evaluated at a fixed admissible tame point. Then
\[
           X\equiv(\varphi^{\,1-h}r)^{p^{h-1}}\pmod {p^h}
                                                                         \tag{4}
\]
for every \(h\ge1\). Indeed powers \(p^{h-1}\) kill \(1+pA\) modulo \(p^h\) and undo the inverse Frobenius on the Teichmüller factor. Formula (4) does not require choosing an étale \(p\)-division generator in a larger field.

## Recovering the original ray idempotent

Put \(U_b(Z)=\theta_5(T_b+Z)\in A^\times\) after adjoining the fixed old points, and
\[
       W(Z)=\sum_b\epsilon(b)^{-1}\,\log U_b(Z)/p,\qquad L=[X^1]W.
                                                                         \tag{5}
\]
The points in this formula have order prime to 5 and avoid the divisors of \(\theta_5\) in every reduction in question. Their coordinates thus give units. The \(p\)-adic logarithm of a unit in a finite unramified ring belongs to \(pA\); use its branch zero on the roots of unity. At the physical prime, \(\varphi\) sends \(T_b\) to \(T_{\bar\pi b}\), while fixing the external coefficients. Moreover \(\epsilon(\bar\pi)=1\): the two evaluations of \(\psi_E((\bar\pi))\) are \(\bar\pi\) and \(\epsilon(\bar\pi)\bar\pi\). Thus the old weighted coefficients of \(W\) (and likewise (1)) are fixed by the physical coefficient Frobenius. This gives \(L\in\mathbf Z_p\) and
\([X^1]\varphi W=[c]L\). Keeping the two embeddings distinct is important, even though \(\epsilon(\bar\pi)\) is 1 in both.

For any geometric primitive \(S\in E[\pi]\) and any \(H(X)\in A\), the coefficient of \(X\) gives the actual finite ramified character:
\[
   \frac1M\sum_{a\in\mathbf F_p^\times}\omega(a)^{-1}H([a]S)
             = X(S)[X^1]H .                                           \tag{6}
\]
This follows by character orthogonality for all powers \(0,\ldots,M-1\) and (3). The right-hand factor \(X(S)\) is a unit. Since \(K\) has class number one, the primitive ray for \(\mathfrak fP\) is \(((\mathcal O_K/\mathfrak f)^\times\times\mathbf F_p^\times)/\mu_4\), where the factors are identified by the Chinese remainder theorem. The character \((b,a)\mapsto\epsilon(b)\omega(a)\) descends through the diagonal because \(\epsilon(v)=v^{-1}\) for a Gaussian unit \(v\). Acting on a primitive point \(T+S\), the two factors give \(T_b+[a]S\); an extra common Gaussian unit from using the CM curve instead of the canonical ray pair changes the point by a Gaussian unit, under which \(\theta_5\) is invariant by its isomorphism functoriality. Consequently the finite projection on the smoothed Kato unit is (6) applied to the raw old sum (5), divided by \(\#(\mathcal O_K/\mathfrak f)^\times\). The diagonal multiplicity is already included in that formula. Replacing \(T+S\) by another ray generator multiplies by a character unit. If the reciprocal convention for Kato's unit \(\theta_5^{-1}\) is used, all logarithms acquire the common sign. The formerly omitted Euler factor for lowering the \(\bar P\) conductor is a unit, by \(c\ne1\) for all sufficiently large \(p\); likewise the fixed imprimitive factors, the rational norm of the old group and the factor from primitive normalization at 5 are units on this character by the finite-weight comparison. Thus \(v_p L\) gives its exact integral local depth in all these normalizations.

## CM norm and the three terms

Work over a fixed unramified field containing the old points and the integral étale algebra. Galois acts on the étale \(p\)-kernel and the tame points by the actual CM Frobenius \([\bar\pi]\), not just by its effect modulo \(p\). For the latter points this follows from the good-reduction identification of prime-to-\(p\) torsion, and for the former from the identification of the étale kernel with its special fiber. The model and \(\theta_5\) descend to \(\mathbf Q_p\). Kato's integral theta norm for a prime-to-5 isogeny therefore gives
\[
 \varphi U_b(Z)=\theta_5([\bar\pi](../notes/T_b+Z))
        =\prod_{Q\in E[\bar\pi]}\theta_5(T_b+Z+Q).                    \tag{7}
\]
The isogeny has degree \(p\); the norm keeps every connected \(Q\). For this canonical normalization there is no scalar depending on \(Z,T_b\), or \(p\). A common root of unity would in any case disappear after taking the specified logarithm.

For a completely algebraic implementation at any precision, put
\(H_b=(U_b^p/\varphi U_b-1)/p\), which is integral since \(\varphi\) lifts residue Frobenius. Then
\[
 (p-\varphi)\frac{\log U_b}{p}
       =\frac{\log(1+pH_b)}{p},\qquad
 (p-\varphi)^{-1}\equiv-\sum_{i=1}^h p^{i-1}\varphi^{-i}
       \pmod {p^h}.
                                                                         \tag{8}
\]
For \(h=3,\ p\ge7\), the right logarithm of (8) is
\(H_b-pH_b^2/2+p^2H_b^3/3\bmod p^3\). Equations (3)–(8) already calculate the full original three-digit precision without discrete logarithms, analytic continuation from another weight, or passing to the splitting field of the full étale kernel.

For the shorter differential expression (2), take a strict integral Lubin–Tate coordinate \(Y\) for the uniformizer \(\bar\pi\). It exists by the strict isomorphism between Lubin–Tate groups for the same uniformizer: in an integral Néron parameter of \(E\), \([\bar\pi]\) has linear coefficient \(\bar\pi\) and reduces to ordinary Frobenius \(t\mapsto t^p\). The nonzero parameters of \(E[\bar\pi]\) in coordinate \(Y\) are precisely the \(M\) roots of \(Y^M=-\bar\pi\), so their \(n\)-th power sum is \(M(-\bar\pi)^k\) for \(n=kM\), and zero otherwise. The logarithmic derivative of the unit \(\theta_5(T_b+Z+Q(Y))\) has integral series; hence the valuation of its \(n\)-th logarithm coefficient is at least \(-v_p(n)\). These series converge on the indicated torsion points, with logarithms of the constant term taken in the unramified ring. Substituting the full norm (7), taking the logarithm, and summing with the old weights gives the convergent identity
\[
             (p-[c])L
           =-\frac{M}{p}\sum_{k\ge1}(-\bar\pi)^k C_{kM}.               \tag{9}
\]
Here \(k-1-v_p(k)\) is a lower bound on the valuation of term \(k\). For \(p\ge7\) and \(k\ge4\) it is at least 3. This proves (2), including its \(p^2 C_{3M}\) contribution. More generally (9) carries any fixed precision \(h\) after retaining the indices \(k\) with \(k-1-v_p(k)<h\). Thus the moving source has been reduced to one specified coefficient in the degree-\(p-1\) étale algebra of the fixed Gaussian curve, and to three connected derivatives of orders \(M,2M,3M\) for the current test. A bound on the valuation of their combination for infinitely many \(p\) remains open.


## The integral invariant derivative form of all three terms

Let \(D_\omega f=df/\omega\) and let
\(g=\sum_b\epsilon(b)^{-1}D_\omega\log\theta_5(T_b+Z)\), regarded first as a rational function of a variable point and only then restricted to \(E[\pi]\setminus O\). Put \(w=\bar\pi,\ \alpha=\pi\) in the physical ring, so \(p=\alpha w\). The logarithm \(\ell(Y)\) of the connected group with tangent 1 has only degrees \(1\bmod M\): the \(M\) Teichmüller units act on the chosen standard Lubin–Tate coordinate by scalar multiplication. Comparing degrees \(p,2p-1\) in \(\ell(wY+Y^p)=w\ell(Y)\) gives
\[
  \ell(Y)=Y+aY^p+bY^{2p-1}+\cdots,\qquad
  a=(w-w^p)^{-1},\quad b=pw^{p-1}a/(w-w^{2p-1}).
\]
In particular \(wa\equiv1\bmod p^{p-1}\) and \(v_p(b)=p-2\).
Let \(A_m=[X^1]D_\omega^{mM-1}g/(mM)!\) for \(m=1,2,3\).
The exact changes of variables in the three coefficients are
\[
 C_M=A_1,\quad C_{2M}=A_2+MaA_1,\quad
 C_{3M}=A_3+2MaA_2+\big(Mb+\tbinom M2a^2\big)A_1.
\]
Indeed the formal group exponential expansion is the Taylor expansion in \(\ell(Y)\). The \(X\)-coefficient is a linear operation on evaluation of the indicated functions; the derivation itself acts on the variable elliptic point, before evaluation. One has \(v_p(A_m)\ge-(m-1)\). After substituting into (2) one may use the displayed precision for \(wa,b\), since the coefficients of \(A_m\) have valuation at least \(m-1\). With
\[
 P(T)=\binom{M-1}{2}+(2M-1)\frac{wM!}{(2M)!}T
                       +\frac{w^2M!}{(3M)!}T^2,
\]
this yields
\[
  (p-[c])L\equiv\frac{Mw}{pM!}\,[X^1]D_\omega^{M-1}P(D_\omega^M)g
     \pmod {p^3}.                                                      \tag{10}
\]
Each coefficient of \(P\) is integral. More precisely
\((mM)!/p^{m-1}\equiv-1\bmod p\) for \(1\le m\le3\): split the factorial into complete nonzero residue blocks and the final remainder, and multiply the \(m-1\) multiples of \(p\) after dividing by \(p\). Thus \(P(\alpha)\equiv1,\ P'(\alpha)\equiv-\alpha^{-1}\), and \(P_2=[T^2]P\equiv\alpha^{-2}\bmod p\).

The invariant derivation satisfies \(D_\omega^p=\alpha D_\omega\) on the special fiber. Its \(p\)-th restricted power is again invariant, and its scalar is read at the identity from \(\ell'(Y)=1+paY^{p-1}+\cdots\): \(D_\omega=(\ell'(Y))^{-1}d/dY\), giving \(-pa(p-1)!\equiv\alpha\). Therefore \(J=(D_\omega^p-\alpha D_\omega)/p\) preserves integral rational functions on each smooth affine open where they and their derivatives are defined. It need not satisfy the ordinary Leibniz rule. Since \(\alpha\) is constant it commutes with \(D_\omega\). The bracket in (10) is exactly
\[
 [X^1]\Big(P(\alpha)D_\omega^{p-2}g+
      pP'(\alpha)J D_\omega^{p-3}g+
      p^2P_2 J^2D_\omega^{p-4}g\Big).                                \tag{11}
\]
All three operators in parentheses preserve integrality here. In particular ordinary restricted powers give the first digit, but leave two genuine divided corrections in the endpoint at precision \(p^3\).

## A global Artin–Schreier equation for the étale coordinate

There is also a rational base function \(h\) on the special fiber with
\[
      \bar g_\pi(V)^p-c\,\bar g_\pi(V)=h([\pi]V),\qquad
      h=(c/\bar\alpha)D_\omega^{p-2}x.                               \tag{12}
\]
Here \(\bar\alpha\) means reduction of the physical unit \(\alpha=\pi\); it equals \(c\) in the chosen copy of \(\mathbf F_p\). The left side is invariant under the entire kernel by the translation law already proved. Its descended function has a single pole of order at most \(p\) at \(O\). In characteristic zero
\(D_\omega g_\pi=-\pi x\circ[\pi]+\bar\pi x\). For example, \(g_\pi=\zeta(\pi z)-\bar\pi\zeta(z)\) in the complex Gaussian uniformization with \(\omega=dz\). This is elliptic since the quasimodular correction of weight two on the square lattice vanishes and its quasi-periods are conjugate-linear. Its polar parts are precisely those of \(\pi^{-1}D_\omega\log f_\pi\) and the difference is odd and constant, hence zero. Equivalently, differentiating polar parts and using the \(\mu_4\)-type excludes a constant. Reducing gives \(dh=cx\omega\). To verify the proposed primitive, \(D_\omega^{p-1}x-\bar\alpha x\) has derivative zero. The top potential order-\((p+1)\) polar part vanishes: in a Néron parameter \(x=t^{-2}+\cdots\) and its leading differentiated coefficient contains \(p!\). One may take \(t=-x/y\) for which \(i^*t=i t\); order \(p\) is also excluded by the weight of the function, of type 2 modulo 4 (for \(p\equiv1\bmod4\)). The polar divisor now has order \(<p\), so this \(p\)-th power is constant, and weight 2 makes the constant zero. Thus the proposed \(h\) has the right differential and order at most \(p\); the difference is a \(p\)-th power with root having at most one simple pole, hence constant. Both functions are odd, fixing that constant. In particular for every fixed tame point \(V\ne O\), write \(a_V=E_1^*(V)\). The full fixed-mark value is
\[
                           h(V)=\bar a_V^{\,p}-c\bar a_V.
\]
It follows by taking a tame preimage under \([\pi]\) in (12), using the exact \(g_\pi(V)=a_{[\pi]V}-\bar\pi a_V\) and integrality at the fixed tame marks. The latter follows also by dividing the prime-to-\(p\) multiplication formula for the completed zeta function, or the standard algebraic torsion coordinates on the universal vector extension. This evaluation alone does not calculate the weighted trace (11).

To obtain the trace weight without a large Teichmüller exponent, any unit \(r\) lifting \(\lambda\) as in (4) satisfies \(r^M/[c]\in1+pA\) and
\[
 X^{-1}=r^{-1}(r^M/[c])^{1/M}.
\]
Modulo \(p^3\) this uses just \(1+\frac{1}{M}d+\binom{1/M}{2}d^2\) with \(d=r^M/[c]-1\). Consequently \([X^1]Z=M^{-1}\operatorname{Tr}_{A/\mathbf Z_p}(X^{-1}Z)\) can use this integral representative at full required precision. Equation (12) supplies its reduction and its exact fixed-mark base values; the numerator of (11) retains the complete moving étale trace.

The norm in (7) is the prime-to-smoothing isogeny distribution in K. Kato, *\(p\)-adic Hodge theory and values of zeta functions of modular forms*, §1.3(4); §§15.4–15.5 supply the CM ray units and their normalization. [Published text](https://www.numdam.org/item/AST_2004__295__117_0/). The reduced-theta distribution and its \(p\)-adic logarithmic version can also be compared with Bannai–Furusho–Kobayashi, Proposition 5.4 and Corollary 5.5. [Author text](https://www.math.nagoya-u.ac.jp/~furusho/paper/BFK.pdf).
