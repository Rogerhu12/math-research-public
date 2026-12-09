# The whole weak test, its physical radial jumps and a local derivative dual

This note improves the interface of the [local Darboux compensation](2026-12-09-e68bc6c3-R633-local-compensation-for-the-actual-darboux-tests.md) with the **original** continuous P6 tests. It does not claim a numerical nonlinear ball. The new point is to use the distributional action of the entire test equation before taking absolute values. Its radial second derivative and every interior radial derivative jump then have the same angular projection identity. The remaining angular return depends on the known test and can be bounded without an unproved angular tail for the unknown height.

The separately measured [joint material state](2026-12-09-e68bc6c3-R633-the-state-of-the-original-meridian-in-two-material-tests.md), the original R628 strong domain, the true parameter and phase equations, and the other terms of the polarized Gauss remainder retain their own roles. None is removed by the identities below.

## 1. Fixed coefficients and original conforming tests

Work on a finite material interval \(I=(t_0,t_n)\) times the physical angular circle, with measure \(d\tau\,d\theta/(2\pi)\). Let
\[
 A=\begin{pmatrix}a&b\\b&c\end{pmatrix}
\]
be the actual fixed symmetric principal matrix, continuous across all material interfaces and in \(W^{1,\infty}\). On this patch assume \(0<a_-\le a\le a_+\) and \(|\det A|>0\). Where the native radial coefficient is negative, choose the opposite principal matrix and retain the sign \(\varepsilon\) in the physical source formula below. Its potential keeps its native sign. The true coefficients, not their potentially discontinuous cubic approximation, enter this assumption.

Let \(E_N\) be the retained physical angular space. It can contain both signs through \(N\), or the invariant cosine subspace when all relevant coefficients preserve parity. Denote the unweighted angular orthogonal projection by \(\Pi\) and \(Q=I-\Pi\). Each original test \(q\) takes values in \(E_N\), is continuous in \(\tau\), and is \(C^2\) on each open material element. Thus \(q_\theta\) has a common trace but \(q_\tau\) may jump. All actual modes are retained; for the original meridian \(N=354\).

Set \(L_A=\operatorname{div}(A\nabla)\), and write
\[
 R_A(q)=2bq_{\tau\theta}+cq_{\theta\theta}
       +(a_\tau+b_\theta)q_\tau+(b_\tau+c_\theta)q_\theta .
 \tag{1}
\]
For right-minus-left jumps, the entire distribution on the patch is
\[
 L_Aq
 =a q_{\tau\tau}+R_A(q)
       +\sum_{i=1}^{n-1}a(t_i,\theta)[q_\tau]_i\,\delta_{t_i}.
 \tag{2}
\]
Indeed \([q_\theta]_i=0\) and the actual \(A\) is continuous. Formula (2) is used against tests vanishing at both outer ends. It neither imposes \(q_\tau\) continuity nor removes any physical interface.

For each \(\tau\), put
\[
 T_\tau=\Pi a(\tau)|_{E_N},\qquad
 C_\tau=T_\tau^{-1}\Pi a(\tau).
 \tag{3}
\]
This is the orthogonal projection for the angular inner product with weight \(a\). In particular
\[
 \Pi\{a(\psi-C\psi)\}=0,\qquad
 C|_{E_N}=I .
 \tag{4}
\]
Both the multiplication by \(a\) and its inverse finite matrix are included. A truncated reciprocal of \(a\) is not the operator in (3).

## 2. Project the complete distribution, including every jump

For \(\psi\in H^1\) with zero outer traces,
\[
 \boxed{\;
 \langle L_Aq,\psi\rangle
  =\langle L_Aq,C\psi\rangle+
     \int_I\langle R_A(q),\psi-C\psi\rangle_\theta\,d\tau .
 \;}                                                        \tag{5}
\]
On each open element \(q_{\tau\tau}\in E_N\), so its first term in (2) pairs to zero with \(\psi-C\psi\). At each interface the **whole actual**
\([q_\tau]_i\) also belongs to \(E_N\); hence
\[
 \int a(t_i)[q_\tau]_i(\psi-C\psi)(t_i)\,{d\theta\over2\pi}=0 .
 \tag{6}
\]
This is the reason the interface part of the *return* vanishes. The interface contribution itself remains inside \(\langle L_Aq,C\psi\rangle\). Applying (5) to the open-element differential expression and simply dropping the delta terms would be incorrect.

There are two useful exact forms of the return:
\[
 \int R_A(q)(I-C)\psi
 =\int a\,Q(R_A(q)/a)(I-C)\psi
 =\int a\,(I-C)(R_A(q)/a)\,\psi .                            \tag{7}
\]
The first uses (4). The second uses self-adjointness of \(C\) in the \(a\)-weighted inner product. Weighted contraction also gives
\[
 \left|\int R_A(q)(I-C)\psi\right|
 \le a_+\|Q(R_A(q)/a)\|_2\|Q\psi\|_2 .                      \tag{8}
\]
No \(q_{\tau\tau}\) or \([q_\tau]\) appears in (7) or (8). They still contribute to the complete weak source in (5).

Keep the native physical sign explicitly:
\[
 {\cal B}_{\varepsilon,A}(q,v)
   =-\varepsilon\int A\nabla q\cdot\nabla v-\int Vqv
   =\langle\varepsilon L_Aq-Vq,v\rangle,\qquad
 \varepsilon\in\{-1,1\}.
\]
Define the **actual** scalar weak load
\(f_q={\cal B}_{\varepsilon,A}(q,\cdot)\). Then
\[
 \langle L_Aq,\psi\rangle
 =\varepsilon f_q(C\psi)+\varepsilon\int Vq\,C\psi+
       \int a(I-C)(R_A(q)/a)\,\psi .                        \tag{9}
\]
For the native entries \((D,S;S,G)\) the weak flux is
\((-Dq_\tau-Sq_\theta,-Sq_\tau-Gq_\theta)\) and the value term is
\(-Vq\). Taking \(A=(D,S;S,G)\) gives \(\varepsilon=1\); taking its
negative to make \(a>0\) gives \(\varepsilon=-1\), while \(V\) is
unchanged. In particular the potential term in (9) must retain this
sign in a signed calculation. A true operator load cannot be inferred
from a nominal Ritz residual.

On a compact patch the scalar test \(C\psi\) is zero at the two external material cuts. Consequently its physical polar and boundary actions vanish by support, and input parameter coordinates can be set to zero. This does not say that the full \(B^*q\) has zero parameter components or that the complete meridian has lost any of its physical rows.

## 3. Insert the actual local quadratic test

Use the notation of the previous compensation note:
\[
 g=\nabla h,\qquad p=Ag,\qquad e=\tfrac12 g^TAg,\qquad
 d={\chi j\over\det A},\qquad \psi=de .
\]
Here \(\chi\) is a smooth compact cutoff on the patch and \(j\) is the actual density factor in the Hessian-test term. The matrix \(A\) may stay frozen while \(j\) runs along the permitted scalar segment. Assume the resulting \(d\in W^{1,\infty}\), \(h\in W^{2,\infty}\), and the prescribed common first traces of \(h\). Then \(\psi\in H^1_0\) in the radial direction and is an admissible test in (5).

The first compensation identity for the open-element term
\(-\int\chi j\,\nabla h^T\operatorname{cof}(D^2q)\nabla h\)
has internal boundary
\(-d(p_\tau^2-ea)[q_\tau]\).
The original Darboux term supplies in addition
\(-\chi j\,h_\theta^2[q_\tau]\).
Their sum is exactly
\[
 -de\,a[q_\tau].
\]
Thus the entire combination of the second equation term and these edges is
\[
 -\int_{\mathrm{cells}}de\,L_Aq-\sum_i\int de\,a[q_\tau]_i
 =-\langle L_Aq,de\rangle .                               \tag{10}
\]
Equation (9) applies to this *combined* quantity. The first equation term
\(-\int d(p\cdot\nabla q)L_Ah\), the remaining coefficient terms in the
compensation identity, the cutoff transition, all other parts of the
polarized Gauss remainder and the outer boundaries outside this patch
must still be paid.

The first test \(d(p\cdot\nabla q)\) usually jumps with \(q_\tau\). Therefore
(10) does **not** make it a global \(H^1\) test. Its true volume source may
be paired in \(L^2\), or a complete broken-source calculation must retain
all applicable interfaces. A global \(H^{-1}\) bound alone is not a legal
replacement there.

For explicit legal estimates write
\[
 D=\|d\|_\infty,\ D_\tau=\|\partial_\tau d\|_\infty,\quad
 M=\|A\|_{\mathrm{op},\infty},\
 M_\tau=\|\partial_\tau A\|_{\mathrm{op},\infty},\quad
 U=\|\nabla h\|_\infty,\ H_\tau=\|\partial_\tau\nabla h\|_\infty,\
 E=\|\nabla h\|_2 .
\]
Then
\[
 \|\psi\|_2\le\tfrac12DMUE,\qquad
 \|\partial_\tau\psi\|_2
 \le[\tfrac12D_\tau MU+DMH_\tau+\tfrac12DM_\tau U]E .          \tag{11}
\]
For \(\ell_\tau=\|\partial_\tau\log a\|_\infty\), differentiation of (3) in
the weighted norm gives
\[
 \|\partial_\tau C\psi\|_2
 \le\sqrt{a_+/a_-}\,
       \bigl(\|\partial_\tau\psi\|_2+
                    \ell_\tau\|Q\psi\|_2\bigr),\qquad
 \|C\psi\|_2\le\sqrt{a_+/a_-}\|\psi\|_2 .                   \tag{12}
\]
These estimates use only the fixed principal coefficients and the actual
permitted second jets of \(h\). They introduce no unknown third radial
derivative. The full \(H^1\) version follows by applying the same identity
to the angular derivative.

If the complete actual load in (9) has local derivative-dual bound
\[
 |f_q(v)|\le \epsilon_q\|\partial_\tau v\|_2,\qquad
 v\in H^1_0(I;E_N),
\]
then its contribution is bounded by \(\epsilon_q\) times (12). This is a
conditional use of a measured load, not an assertion of a numerical
\(\epsilon_q\) before that load has been calculated.

## 4. A return paid only from the known test and the height energy

Put \(r_q=R_A(q)/a\). The last expression in (7), with \(\psi=de\), yields
\[
 \left|\int a(I-C)r_q\,de\right|
 \le {1\over2}\|ad\|_\infty M\|(I-C)r_q\|_\infty
                                  \|\nabla h\|_2^2 .       \tag{13}
\]
It is valid for arbitrary allowed \(h\), without a separate small
\(Q(de)\) hypothesis. The coefficient may be retained cellwise and
combined with the original joint P6/zero-end state energy and the
ordinary \(H^1\) budget.

Since \((I-C)\Pi=0\), the finite angular evaluation inequality gives
\[
 \|(I-C)r_q\|_\infty
 \le\|Qr_q\|_\infty+
       \sqrt{2N+1}\sqrt{a_+/a_-}\,\|Qr_q\|_2 .              \tag{14}
\]
For the cosine-only space the same bound is valid with \(2N+1=709\),
because the normalized evaluation kernel is at most \(1+2N\).
The four actual multipliers in (1) divided by \(a\) are applied to the
full \(q_{\tau\theta},q_{\theta\theta},q_\tau,q_\theta\). Constant angular
multipliers have no return; variable coefficients require their genuine
Fourier tails or another rigorous angular bound. The actual high edge
of the test remains, even when it is large.

## 5. Exact derivative dual of an original radial load

The local measurement can preserve cancellation across the *whole*
patch, including every material interface. Let \(h_i=t_{i+1}-t_i\), and
use the original seven shapes on each element:
\[
 \phi_L=(1-x)/2,\quad \phi_R=(1+x)/2,\quad
 \phi_k=(P_k-P_{k-2})/(2k-1),\quad 2\le k\le6 .
\]
For each physical angular order \(j\), add the signed endpoint loads at
their shared actual node before any norm is taken. Denote the resulting
internal node loads by \(F_{\ell j}\), \(1\le\ell<n\), and the five bubble
loads in cell \(i\) by \(f_{ikj}\). The two patch endpoint loads do not act
on a test with zero outer traces.

For the continuous part define the same derivative projection
\(\Pi_6\) and \(Z=I-\Pi_6\) as in the joint-state note. Let \(z_{ij}\) be
the **weak-moment primitive** representing the local complementary load:
\[
 f_Z(v)=\sum_{i,j}\int_{t_i}^{t_{i+1}}z_{ij}(\tau)v'_{j}(\tau)d\tau,
 \qquad z_{ij}\perp P_5 .
\]
If the archive stores the Riesz derivative instead of the weak-moment
primitive, multiply by \(m_j\) in this definition. Here \(m_0=1\) and
\(m_j=1/2\) for nonzero real cosine or sine orders.

Set
\[
 A_{ij}=\sum_{\ell=i+1}^{n-1}F_{\ell j},\qquad
 \overline A_j={1\over |I|}\sum_i h_i A_{ij}.
\]
The exact squared norm of the *combined* reference load in the pure
radial-derivative dual is
\[
 \boxed{\quad
 \sum_j{1\over m_j}\left[
   \sum_i h_i(A_{ij}-\overline A_j)^2+
   \sum_{i,k=2}^6 {h_i(2k-1)\over4}f_{ikj}^2+
   \sum_i\int|z_{ij}|^2
 \right].\quad}                                           \tag{15}
\]
For an interval enclosure, take a rigorously enclosed value of this
quadratic expression and add only independently justified source errors.

To prove (15), write \(v_\ell=\sum_{i<\ell}\int_{t_i}^{t_{i+1}}v'\).
The nodal functional becomes the integral against the piecewise constant
\(A_{ij}\). Its pairing is unchanged when any common constant is
subtracted, because \(v(t_0)=v(t_n)=0\); the minimizing constant is
\(\overline A_j\). For a bubble coefficient \(c_k\),
\[
 c_k={2k-1\over2}\int_{t_i}^{t_{i+1}}v'P_{k-1}.
\]
Thus its derivative representative is
\((2k-1)f_{ikj}P_{k-1}/2\). The constant part, the five Legendre orders
\(1,\ldots,5\), and the complementary \(P_5^\perp\) part are orthogonal.
The physical derivative norm is
\(\sum_jm_j\int|v'_j|^2\), giving exactly (15). Conversely any such
mean-zero derivative has an endpoint-zero primitive, so this is the
full dual norm, not merely an upper bound on a few polynomial tests.

This construction retains the entire physical patch and all 355
angular orders. It requires no new meridian solve and does not replace
the true source by a field-height measurement. It can be used on the
two nine-element windows or on another explicitly selected compact
patch.

## 6. Passing from the reference load to the true one

The signed cubic bank may have its own coefficient discontinuities.
Its load must be evaluated as its **global weak form** on the patch.
The seven shape loads and the complementary primitive then already
contain its complete distributional action. True-minus-bank
coefficient differences are added at the form level:
\[
 ({\cal B}_{\varepsilon,A}-{\cal B}_{\varepsilon,b})(q,v)
   =-\varepsilon\int (A-A_b)\nabla q\cdot\nabla v
         -\int(V-V_b)qv .                                  \tag{16}
\]
There are no additional artificial interface terms in (16).
This does not assert that \(A_b\) is continuous or that its strong
elementwise operator equals the true one.

For an angularly retained test on a patch of length \(L\), the inequalities
\[
 \|v\|_2\le {L\over\pi}\|v_\tau\|_2,\qquad
 \|v_\theta\|_2\le {3NL\over\pi}\|v_\tau\|_2
\]
give a valid conversion of the three independently measured slot
errors to the derivative dual. A better common-slot or signed
calculation may replace this conservative conversion. The original
material masses and true widths remain in every measurement.

The actual fixed potential in (9), raw-to-type transfer, angular return,
other physical source terms, cutoff derivatives, and the first equation
term of the local compensation still need their own prices. If the
cutoff does not vanish before an outer boundary, its actual boundary
term must be restored. The local lemma does not suppress a polar map,
gauge, compact-control or phase contribution outside its stated support.

## 7. Scope and validation

Equations (5), (7), (10), (13) and (15) are exact identities or inequalities
on the stated spaces. Their internal signs use right-minus-left radial
jumps. The radial test norm is the derivative norm with the original
angular masses. They were derived independently in the root and
full-matching work and checked against the original seven-shape
normalization and the complete weak Darboux formula.

The actual local weak loads, fixed-coefficient Fourier returns and
uniform nonlinear quantities remain numerical tasks. In particular
this note does not turn the original single R628 response into a
uniform strong Gauss ball, and it does not supply the remaining full
61970-dimensional matching inverse or the exact fixed-metric family.


## 8. A uniform angular error without an unknown Fourier spectrum

The preceding return can also be certified from uniform coefficient errors.
Here use the actual threefold angle \(X=3\theta\). Changing variables does
not change the normalized angular \(L^\infty\) operator norms. For the
full projection onto orders \(-354,\ldots,354\), and also for its even
restriction used by the original cosine tests,
\[
 \|\Pi_{354}\|_{\infty\to\infty}<4.86,\qquad
 \|Q_{354}\|_{\infty\to\infty}<5.86.                         \tag{17}
\]
These bounds hold on the entire angular function space. In particular
they do not require a Wiener norm or a Fourier series for a genuine
coefficient discrepancy known only in \(L^\infty\).

Here is an elementary strict verification. The Dirichlet kernel norm is
\[
 {\cal L}_{354}={1\over\pi}\int_0^\pi
 {|\sin(354.5x)|\over\sin(x/2)}\,dx .
\]
On \(0<x\le\pi/2\), use
\(\sin(x/2)\ge\sqrt2\,x/\pi\), put \(u=354.5x\), and split at
integer multiples of \(\pi\). The first lobe has
\(\int_0^\pi\sin u/u\,du\le\pi/2+2/\pi\): bound its first
half by one and its second half by \(2\sin u/\pi\).
For the lobe starting at \(k\pi\), its integral is at most \(2/(k\pi)\).
Including the entire last partial lobe only increases this upper bound,
and its index is 177. On \(\pi/2\le x\le\pi\) use
\(1/\sin(x/2)\le\sqrt2\). Consequently
\[
 {\cal L}_{354}\le {\,\pi/2+2/\pi\,\over\sqrt2}
       +{\sqrt2\over\pi}\sum_{k=1}^{177}{1\over k}
       +{1\over\sqrt2}<4.86 .
\]
For a fully rational last comparison, the harmonic sum is below
\(5757/1000\), as follows directly by adding its 177 positive rational
summands. Use \(3.14159<\pi<3.14160\) and
\(1.414213<\sqrt2<1.414214\); replacing every displayed factor by
its upper rational endpoint gives a number below \(4.859554\).
The even projection is the composition with
\(f(X)\mapsto(f(X)+f(-X))/2\), a contraction, so the same bound holds.
If the ambient angle contains other residue classes, averaging its three
rotates is another contraction. The second bound in (17) follows by
the triangle inequality.

There is a useful bound for the actual weighted projection which avoids
the factor \(\sqrt{709}\) in (14) on a patch with small angular variation.
Choose an arbitrary positive scalar \(a_0(\tau)\) and suppose, throughout
the whole patch and all angles,
\[
 a=a_0(1+e),\qquad \|e\|_\infty\le\delta,\qquad 4.86\delta<1 .
\]
The finite matrix in (3) is
\(T=a_0(I+\Pi M_e)|_{E_{354}}\), where \(M_e\) denotes
multiplication. On \(E_{354}\) with the supremum norm,
\(\|\Pi M_e\|\le4.86\delta\). Its Neumann series therefore gives
\[
 C_a r=\Pi r+
     (I+\Pi M_e)^{-1}\Pi(eQr),\qquad
 \boxed{\quad
 \|(I-C_a)r\|_\infty
       \le {\|Qr\|_\infty\over1-4.86\delta}.
 \quad}                                                    \tag{18}
\]
Every operation here is on the complete original finite angular space;
the off-space input \(Qr\) is not truncated. For true angular
bounds \(a_-(\tau)\le a\le a_+(\tau)\), one may choose
\(a_0=(a_-+a_+)/2\) and
\(\delta=\sup_\tau(a_+-a_-)/(a_++a_-)\).
The displayed small-variation condition must actually be verified.
When it fails, (18) supplies no estimate; (14) remains available.

In particular let \(r_q=R_A(q)/a\) as in (13), and let a known angular
trial \(r_b\) satisfy \(\|r_q-r_b\|_\infty\le\epsilon_r\), with every
true coefficient and division error included. Then (17)--(18) give
\[
 \|(I-C_a)r_q\|_\infty
 \le {\,\|Q r_b\|_\infty+5.86\epsilon_r\,\over1-4.86\delta}.
                                                               \tag{19}
\]
Thus an unknown coefficient error is transferred by its verified
uniform size, without differentiating that error or assuming an
unverified spectral tail. The genuine \(\operatorname{div}A\) in
\(R_A(q)\) must still be obtained from actual derivative bounds or
from the flat Codazzi formula and its actual typed correction.
A uniform cubic-bank error by itself gives no derivative estimate.

For a more general weighted coefficient there is also a direct residual
certificate. Choose any \(u\in E_{354}\), and put
\(s=\Pi\{a(r_q-u)\}\), with normalized angular \(L^2\). Since
\(T\ge a_-I\),
\[
 \|(I-C_a)r_q\|_\infty
 \le \|r_q-u\|_\infty+{\sqrt{709}\over a_-}\|s\|_2 .          \tag{20}
\]
Indeed \(C_a r_q-u=T^{-1}s\); apply the exact finite evaluation
bound to this difference. The trial need not be the exact weighted
projection, and no positivity of \(\det A\) is used. Bounds (19) and
(20) can be priced on each original material element while retaining
all known angular orders \(257,\ldots,354\) and all true coefficient
errors. Substitution in (13) still uses the actual full height energy,
all cutoff terms, the independent first equation term, and the physical
source and potential in (9).

This addition was derived after the successful original eighteen-cell
adjoint measurement (run 48379272680). It does not use that measurement
to assert the small-variation condition or a uniform nonlinear closure.
The exact integer check of the harmonic inequality and all rational
endpoints above can be reproduced without numerical integration.
