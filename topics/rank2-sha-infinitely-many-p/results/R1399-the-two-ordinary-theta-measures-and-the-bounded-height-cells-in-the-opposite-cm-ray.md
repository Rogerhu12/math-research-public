# R1399 — 原两条普通 theta 测度及对面 CM 射线的有界高度单元

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-two-ordinary-theta-measures-and-the-bounded-height-cells-in-the-opposite-cm-ray.md)。以下保留全部证明正文。

# The two ordinary theta measures and the bounded-height cells in the opposite CM ray

Let \(K=\mathbf Q(\sqrt{-3})\), \(E:y^2=x^3+1\), \(Q_0=(-1,0)\), and \(\omega=dx/(2y)\). The two actual finite Schwartz functions in [the unary theta construction](../notes/2026-12-08-two-fixed-unary-theta-sections-and-an-algebraic-recurrence-for-the-rational-square-root.md) give sections for \(C_1=D=E_{-648}\) and \(C_0=D_0=E_{81}\). Write them in its common analytic frame as
\[
       \Theta_i(z)=S(z)^d P_i(x(z+z_0),y(z+z_0)),\qquad
       S(z)=\frac{\sigma(z+z_0)}{\sigma(z_0)}
                \exp(-\bar z_0z/A),\quad S(0)=1,\quad d\ \mathrm{even}.
\]
Here \(z_0\) represents \(Q_0\), \(A=\operatorname{area}(\Lambda_E)/\pi_{\mathbf R}\), and \(u_{i,n}=\Theta_i^{(n)}(0)\). Increase one fixed number field \(F\supset K\) to contain the coefficients and the old data and, when discussing integral models at all primes, to give \(E\) everywhere good reduction. This last finite extension exists by potential good reduction and approximation at the finitely many bad places. A common fixed scalar may clear denominators in the \(P_i\). We use the sufficiently large good split primes of the [original split toric comparison](../notes/2026-12-08-the-entire-ordinary-katz-quotient-as-the-square-of-the-original-quaternionic-period.md), including \(p\equiv1\bmod24\). Take the embedding at which the ideal \(\mathfrak p=(\pi)\) is connected on \(E\); choose \(\pi\bar\pi=p\). In the statements about fields, adjoining a division group means adjoining the actual coordinates of all its geometric points.

We give a pair of bounded measures, show that their unit Mellin transforms recover the order of the physical toric period, and locate their **individual additive cells** in the opposite ray field, with an absolute height bound after one explicit normalization. All assertions use the same pair of finite vectors.

## The integral ordinary measures

At a good ordinary place, choose an isomorphism \(P(T):\widehat{\mathbf G}_m\longrightarrow\widehat E\) over the completed maximal unramified extension, with \(P^*\omega=\Omega_*\,dT/(1+T)\), \(\Omega_*\) a unit. Integrate the formal identity in characteristic zero near \(T=0\). The two integral Amice series are
\[
 \mathcal F_{i,p}(T)=S(P(T))^dP_i(Q_0+P(T)),\qquad
 \int_{\mathbf Z_p}(1+T)^x\,d\mu_{i,p}(x)=\mathcal F_{i,p}(T).
                                                                    \tag{1}
\]
Here and below \(P_i(U)\) abbreviates the polynomial in the coordinates of the indicated point. To see the integrality, take the Mazur–Tate sigma function of \(E,\omega\) in the parameter \(-x/y\). The ordinary uniqueness theorem gives the unique odd integral normalized series and scalar \(c\) with \(-D^2\log\sigma_p=x+c\), \(D=d/\omega\). Equivariance of the equation and uniqueness under the order-three automorphism force \(c=0\): rescale the leading term back to one after applying that automorphism; it multiplies \(c\) by a nontrivial cube root. Thus in formal logarithm coordinates \(\sigma_p\) is the original Weierstrass sigma series (the normalization and oddness fix both integration constants). By the usual sigma addition identity, since \(Q_0\) is a half-period and \(S\) is even,
\[
                  S(z)^2=(x(z)-x(Q_0))\,\sigma(z)^2.
\]
This is an integral formal unit of constant term 1. Its unique square root with constant term 1 is integral, since \(p\ne2\). Translating \(P_i\) to \(Q_0\) is regular and integral at the identity away from fixed primes. These arguments also hold at every conjugate place with the same connected CM ideal. The construction uses [Mazur, Stein and Tate, Theorem 1.3](https://ems.press/content/book-chapter-files/27479) and the ordinary formal-group theta-measure method of [Rodriguez Villegas, §4.4](https://frvillegas.github.io/pdf/frv-cm-theta.pdf). The latter paper computes a different set of curves. Here the algebraic sections and old vectors are those above.

The moments of the full measures in (1) are \(\Omega_*^n u_{i,n}\). This follows by applying \(((1+T)d/dT)^n\) at zero. The denominator period is common at every degree. In particular \(\mu_{1,p}(\mathbf Z_p)=u_{1,0}=0\); the reference mass \(u_{0,0}\) is nonzero.

## Unit restriction and the original usual-primary test

Put \(N_0=12(p-1)\) and define
\[
        M_{i,p}(t)=\int_{\mathbf Z_p^\times}
                         \langle x\rangle^{N_0t}\,d\mu_{i,p}(x)
             \qquad (t\in\mathbf Z_p).
\]
The integral defines an analytic function near zero, for the usual ordinary multiplicative logarithm; the numerical factor \(N_0\) is a \(p\)-unit here. In the exact central normalization of [the ordinary Selmer estimate](../notes/2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md), there are constants \(a_i,b_i\ne0\) with \(a_i,b_i^{12}\) algebraic and
\[
                  H_{C_i}(n)=a_i b_i^n\,u_{i,n}^2,\qquad 12\mid n.
                                                                    \tag{2}
\]
Indeed the actual Yang norm formulas with both test vectors give \(L_K(\phi_{C_i}^{2n+1},n+1)\) equal to a fixed constant times \((4\pi_{\mathbf R})^n F_i^{(n)}(0)^2/n!\), where the two \(F_i\) become the displayed \(\Theta_i\) by one argument scale and one common scalar. The real-valued choice of the sections in that formula permits the ordinary square. The definition of \(H\) multiplies the primitive \(L\)-value by a fixed constant times \(n!\) and a fixed base to the power \(n\). This proves (2) with complex constants. At any two distinct positive multiples of 12 for which the value is nonzero the quotient in (2) proves \(b_i^{12}\) algebraic, then proves \(a_i\) algebraic. Such weights exist in both rows by the simultaneous auxiliary-prime central-value theorem; \(n=0\) also calibrates the reference. This does not require guessing a \(p\)-adic embedding of any complex period.

Use the integral Katz series \(A_{C_i,p}\) and its interpolation in (5) of the ordinary Selmer estimate, with the common CM anticyclotomic pro-\(p\) character \(u\) there. For \(C_0\) the identical construction uses the old conductor of \(E_{81}\). Its low \(L\)-value is nonzero, so \(H_{C_0}(0)\) is a fixed nonzero algebraic number and is a unit for sufficiently large \(p\). The two low Euler factors are units too: \(C_0\) has the rational 3-torsion point \((0,9)\), so \(a_p(C_0)\equiv1\bmod p\) would give \(\#C_0(\mathbf F_p)=p\) for large \(p\), contradicting that 3-torsion. Thus \(A_{C_0,p}(0)\) is a unit and so are its values at the entire \(p\)-adic disk through zero. At \(n=N_0 k>0\) the two ordinary Euler factors in each row are units. In fact they coincide between the two rows, since the difference is the quadratic character \(\chi_{-8}\circ N\), trivial at both places for these primes. The unramified local Gauss factors are one. By (2) all \(u_{0,N_0k}\) are units, away from fixed primes.

To pass to unit restriction take positive integral \(k_j\to t\) \(p\)-adically with \(k_j\to+\infty\) in \(\mathbf R\). On \(p\mathbf Z_p\) the powers \(x^{N_0 k_j}\) tend uniformly to zero. On \(\mathbf Z_p^\times\) they tend uniformly to \(\langle x\rangle^{N_0t}\). The full moments converge to \(M_{i,p}(t)\), and \(M_{0,p}(t)\) is a unit by the preceding valuation calculation. At the positive weights their ratio is \(u_{1,n}/u_{0,n}\). Combining the two Katz interpolations and (2) expresses the Katz ratio there as \(C_p D_p^{k_j}\) times the square of this full-moment ratio, with \(C_p,D_p\) units in \(\mathbf C_p\). Indeed all remaining factors in the quotient are the two fixed calibrators, the fixed old norms to the power \(n\), and the ordinary periods to the powers \(2n+1\); their exponents are affine functions of \(k_j\). To exhibit an actual analytic unit, also choose \(k_j\) divisible by the prime-to-\(p\) order of the residue of \(D_p\). This imposes no condition on its \(p\)-adic limit. Write \(\langle D_p\rangle=D_p/[\overline D_p]\). Continuity now gives
\[
 \frac{A_{D,p}(u^{12t}-1)}{A_{D_0,p}(u^{12t}-1)}
     =C_p\,\langle D_p\rangle^t
        \left(\frac{M_{1,p}(t)}{M_{0,p}(t)}\right)^2.             \tag{3}
\]
Only a neighborhood of zero is needed for analytic order. If preferred the equality of absolute values follows using arbitrary approximating sequences, without choosing the Teichmüller restriction. Interpolation and division here compare two equal-degree moments before any limit.

The original [exact toric square](../notes/2026-12-08-the-entire-ordinary-katz-quotient-as-the-square-of-the-original-quaternionic-period.md) uses another rank-zero denominator, \(R_0=E_{5625}\); both \(A_{R_0,p}\) and \(A_{D_0,p}\) are units at zero. Its weight parameter and \(u^{12t}-1\) have nonzero linear term. Hence \(\operatorname{ord}_0 M_{1,p}=\operatorname{ord}_0 R\) for the original toric period \(R\). In particular
\[
 M_{1,p}(0)=0,\qquad
 R'(0)\ne0\ \Longleftrightarrow\
        \int_{\mathbf Z_p^\times}\log_p\langle x\rangle
                                           \,d\mu_{1,p}(x)\ne0.    \tag{4}
\]
Either nonvanishing implies finiteness of the whole usual \(\Sha(D)[p^\infty]\). The rank-two lower bound on usual Selmer corank gives the vanishing of \(A_D(0)\) used here. Since the full mass is also zero, \(\mu_{1,p}(p\mathbf Z_p)=0\) exactly. Formula (3) has not replaced unit restriction by an assertion about all additive moments at the weight zero endpoint.

## The algebraic Fourier values and the opposite ray

Let \(k\ge1\), \(N=p^k\), choose a compatible primitive \(\zeta_N\), and write \(P_k=P(\zeta_N-1)\), a generator of \(E[\pi^k]\). For every \(P\in E[\pi^k]\), including \(O\), define the complex-algebraic element corresponding to the chosen \(p\)-adic value \(S(P)\) as follows. For any nonzero \(\gamma\in\mathcal O_K\) with \(\gamma\equiv1\bmod 2\mathcal O_K\), put
\[
                    r_\gamma(z)=S(\gamma z)/S(z)^{N_K\gamma}.
\]
This is an algebraic rational function over \(F\). Indeed the semicharacter of \(S\) depends only on the period modulo \(2\Lambda_E\) and has signs as values, while the exponential multipliers of the numerator and denominator agree by \(|\gamma|^2=N_K\gamma\). Thus the quotient is elliptic. Its divisor is \([\gamma]^*[Q_0]-(N_K\gamma)[Q_0]\), defined over \(F\), and its normalization \(r_\gamma(O)=1\) gives it over \(F\). The formal expansion used in (1) satisfies the same multiplication identities, by equality of their characteristic-zero Taylor series. At every connected \(P\) in question all of these evaluations are defined when \(\gamma\) is a unit at \(\mathfrak p\): no odd-primary point or its indicated images can equal \(Q_0\). The same applies to \(\gamma=N\).

Pick \(\gamma\equiv1\bmod 2\) with distinct nonzero residues at the two places over \(p\), and choose an odd integer \(a\equiv\gamma\bmod\pi^k\). Then \(a^2-N_K\gamma\) is prime to \(p\), and
\[
     S(P)^{N^2}=r_N(P)^{-1},\qquad
     S(P)^{a^2-N_K\gamma}=r_\gamma(P)/r_a(P).                     \tag{5}
\]
Here the second identity uses \([a]P=[\gamma]P\) on this *connected* group, whereas \(N_K\gamma\) includes both embeddings. The two exponents in (5) are coprime. Bézout gives the actual \(S(P)\) from the two rational evaluations, inside \(F(P)\), with no ambiguous radical. In particular the evaluation commutes with the full Galois group over \(F\); the integer \(a\) and the endomorphism \(\gamma\) work simultaneously for the whole connected group at this \(k\). Set
\[
 T_{i,j}=S([j]P_k)^dP_i(Q_0+[j]P_k),\qquad
 b_{i,k,c}=\mu_{i,p}(c+N\mathbf Z_p)
          =\frac{1}{N}\sum_{j\bmod N}\zeta_N^{-cj}T_{i,j}.        \tag{6}
\]
The last equality is finite additive Fourier inversion of (1). In particular \(\sum_{j\bmod p}T_{1,j}=0\), by the exact \(p\mathbf Z_p\) mass in (4).

For a global Galois element over \(F\), let \(a_{\mathfrak p},a_{\bar{\mathfrak p}}\) denote its actions on the two CM torsion factors modulo \(N\). Its action on \(\zeta_N\) is the product of these two scalars by the determinant identity. Since its action on \(T_{i,j}\) replaces \(j\) by \(a_{\mathfrak p}j\), reindexing (6) gives
\[
   b_{i,k,c}\in F(E[\bar\pi^k]),\qquad
   \sigma b_{i,k,c}=b_{i,k,a_{\bar{\mathfrak p}}c}.                \tag{7}
\]
This is the opposite division field for actual additive cells of both old vectors. It does not follow merely by interchanging connected and étale specializations of a \(p\)-adic function. Choosing a different common formal-group isomorphism reindexes the cells by a unit and multiplies the Mellin transform by a character; (3)–(4) use the same choice in the two rows.

Enlarge the fixed exceptional set of \(p\)'s so the image on \(E[\bar\pi^\infty]\) over \(F\) is all \(\mathbf Z_p^\times\), by the open adelic CM image (the associated fixed open subgroup contains a principal congruence subgroup). This holds in either orientation at every such split prime. Thus for \(p\nmid c\) the cells at a given level form one Galois orbit, with repetitions allowed. Compatibility of the measures gives an actual relative trace. In the normalization \(B_{i,k,c}=\bar\pi^k b_{i,k,c}\),
\[
   \operatorname{Tr}_{F(E[\bar\pi^{k+1}])/F(E[\bar\pi^k])}
                  B_{i,k+1,c}=\bar\pi B_{i,k,c}\qquad(p\nmid c).  \tag{8}
\]
The image of the relative group acts by all the \(p\) lifts of the label \(c\bmod p^k\); there is no extra factor from the chosen formal frame.

## A fixed denominator and height independent of both indices

There exist \(D_*\in\mathbf Z_{>0}\) and \(H_*<\infty\), independent of \(p,k\), such that
\[
         D_*B_{i,k,c}\ \hbox{is an algebraic integer},\qquad
         h(B_{i,k,c})\le H_*\quad(p\nmid c).                      \tag{9}
\]
We give both sides of the height calculation because controlling the values at the chosen \(p\)-adic place alone would not give (9).

First, each \(T_{i,j}\) has a fixed global denominator. For \(U=[j]P_k\ne O\), \(Q_0+U\) never reduces to \(O\) at any finite place of the everywhere-good fixed model. At residue characteristic 2 the nonidentity odd \(p\)-power component survives, at residue characteristic \(p\) the nonidentity 2-component survives, and at other primes both survive with coprime orders. Thus the affine functions \(P_i(Q_0+U)\) have bounded denominators, also at the finitely many places where the displayed Weierstrass frame needs a fixed change to a good integral frame. To control \(S(U)\), intersect the divisor of \(r_N\) with sections of the good model over the valuation ring (one may base change to a field of definition). For a section \(P\) write \(I(P,Q_0)\) for its intersection valuation with \(Q_0\), normalized with the valuation on the fixed base. In the special fiber the vertical correction is a multiple of the single good fiber. Evaluating at \(O\), using \(r_N(O)=1\), determines this correction as \((N^2-1)I(O,Q_0)\). Indeed the horizontal Cartier divisor is \([N]^*[Q_0]-N^2[Q_0]\); its intersection on a section is computed by substituting \([N]P\) before intersecting with \(Q_0\). Evaluation at \(U\) therefore gives
\[
 v(r_N(U))=I(O,Q_0)-N^2I(U,Q_0)+(N^2-1)I(O,Q_0)
          =N^2 I(O,Q_0).
\]
Here \(I(U,Q_0)=0\) by the same two-primary/odd-primary reduction. By (5) the valuation of \(S(U)\) is \(-I(O,Q_0)\), a fixed denominator at the places over 2 and zero elsewhere. At \(U=O\) the value in (6) is the fixed algebraic \(u_{i,0}\). This supplies a uniform common integer denominator \(D_*\) for all \(T_{i,j}\) at every finite place.

Consequently \(D_*N b_{i,k,c}\) is integral by (6). At every place over \(\mathfrak p\) the value \(b_{i,k,c}\) itself is integral: apply (1) in that embedding to the corresponding integral polynomials and connected torsion. The formal trivialization and compatible roots of unity can be chosen to send the generator at that place to the pair in (6), or else the resulting change relabels \(c\) by a unit. The analytic \(S(U)\) in this embedding is precisely the algebraic evaluation by (5), which proves the needed compatibility. Since \(\pi\) generates \(\mathfrak p\) and is a unit everywhere else, \(D_*\bar\pi^k b_{i,k,c}\) is integral everywhere.

It remains to bound the archimedean places. For any complex embedding and \(U\) below \(N\), take a complex logarithm \(z_U\) modulo \(\Lambda_E\). The transformation formula of \(S\) implies \(|S(Nz_U)|=\exp(N^2|z_U|^2/(2A))\), since \(Nz_U\) is a period. Taking absolute values in \(S(U)^{N^2}=1/r_N(U)\) gives
\[
        |\sigma(T_{i,j})|=
         |S(z_U)^dP_i^\sigma(Q_0+U)|
                \exp(-d|z_U|^2/(2A)),\qquad U=\sigma([j]P_k).
\]
Here \(r_N\) is rational over \(\mathbf Q\) as \(N\) is a rational odd integer, its divisor and normalization are rational, and \(Q_0\) is rational. The right side is the continuous norm of a fixed section on a compact complex torus, for one of finitely many conjugate polynomials. It is bounded by a common constant \(C\), including at \(O\). For every complex embedding Parseval applied to (6) thus gives
\[
       \sum_{c\bmod N}|\sigma(b_{i,k,c})|^2
            =\frac1N\sum_{j\bmod N}|\sigma(T_{i,j})|^2\le C^2 .
\]
Use (7) and the transitivity on unit labels. At each archimedean embedding of \(F\), the mean square over the conjugates of \(B_{i,k,c}\), for a unit label, is at most \(NC^2/\varphi(N)\), since \(|\sigma(\bar\pi)|^2=p\). Jensen's inequality applied to \(\log(1+|B|^2)\) bounds the archimedean part of the absolute logarithmic height. The common denominator bounds the remaining part. This proves (9).

Equations (4), (7)–(9) put the original logarithmic Mellin moment on a single Galois orbit of globally bounded-height normalized cells at every level. They still allow the logarithmic moment to vanish. Deciding its nonvanishing at infinitely many physical places, which would settle the usual-primary finiteness objective for \(D\), requires a further arithmetic constraint.
