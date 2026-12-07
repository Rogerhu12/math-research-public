# Prescribing a nonzero part of the quadratic Mazur–Tate coefficient at every tame depth

Date: 2026-12-07 (Asia/Taipei).

Fix \(E:y^2=x^3+5x^2-12x\), its conductor \(N\), and Ota's plus modular symbol \(m(r)=[r]^+_E\) for the minimal Néron periods. The preceding note proves that \(E\) is non-CM, that its rational rank is exactly two, and that all sufficiently large primes meet Ota's hypotheses at \(p\). In particular its rational point of order two and the Hasse bound give \(p\nmid\#E(\mathbf F_p)\) at all sufficiently large \(p\). The numbers \(m(r)\) have a fixed common denominator by the relative homology description. All primes dividing that denominator are omitted below.

For arbitrarily large fixed cutoffs \(a\), there is a fixed \(c\in\mathbf Q^\times\) such that for every sufficiently large prime \(p\) and every \(j\ge1\), a positive-density set of auxiliary primes \(q>2a+1\) has the following properties. One has \(v_p(q-1)=j\) and \(E(\mathbf F_q)[p]=0\). A generator of \(\mathbf F_q^\times\) can be chosen so that the contribution from \(1\le n\le a\) to the **original** quadratic Mazur–Tate coefficient modulo \(p^j\) is \(c\), and the contribution from \(q-a\le n<q\) is also \(c\). The threshold for \(p\) can depend on the chosen cutoff. The density assertion is for fixed \(a,p,j\). The same \(c\) works along the unbounded sequence of cutoffs in the proof.

[The curve, periods and local hypotheses](2026-12-07-a-rank-two-non-cm-curve-and-one-tame-quadratic-coefficient.md)

## The whole-primary criterion at level \(p^j\)

Let \(q\nmid pN\) be prime with \(p^j\mid q-1\) and \(E(\mathbf F_q)[p]\) zero or cyclic of order \(p\). Write \(k_n=\operatorname{ind}_g(n)\bmod p^j\) for \(1\le n<q\), using a chosen primitive root \(g\bmod q\). Then set
\[
 B_{E,p^j}(q)=\sum_{n=1}^{q-1}m(n/q){k_n\choose2}\quad\text{in }\mathbf Z/p^j .
 \tag{1}
\]
Since \(p\) is odd, the binomial polynomial is well-defined on \(\mathbf Z/p^j\). For every sufficiently large \(p\),
\[
 B_{E,p^j}(q)\ne0\ \Longrightarrow\
       \#\Sha(E/\mathbf Q)[p^\infty]<\infty .                         \tag{2}
\]
Indeed write \(r_p\) for the corank of the usual \(p^\infty\)-Selmer group. Ota's Theorem 5.17 gives \(\theta_q\in I^{\min(r_p,p)}\), with \(I\) the augmentation ideal over \(\mathbf Z_p\). Project to the cyclic quotient \(C_{p^j}\) with \(\delta_g\mapsto 1+U\). Since \(\delta_{-1}\) maps to the identity, the minus symbols cancel in the full sum. Modulo \(U^3\), the image has coefficients \(\sum_n m(n/q)\), \(\sum_n m(n/q)k_n\), and (1). More precisely,
\[
 \mathbf Z_p[C_{p^j}]/(U^3)
   =\mathbf Z_p\oplus(\mathbf Z/p^j)U\oplus(\mathbf Z/p^j)U^2 .
\]
The relation modulo \(U^3\) is \(p^j U+\binom{p^j}{2}U^2=0\), and its product with \(U\) gives \(p^jU^2=0\). Since \(p^j\mid\binom{p^j}{2}\), these are exactly the asserted two relations. The Mordell–Weil rank gives \(r_p\ge2\), so the constant and linear terms vanish. Changing the exponent generator by \(k\mapsto u k\), with \(u\) a unit modulo \(p^j\), multiplies the quadratic term by \(u^2\) because the linear term is zero. Nonzero (1) excludes \(r_p\ge3\), hence \(r_p=2\). The usual Kummer exact sequence and finite generation of the dual Selmer group give (2). At \(j>1\), nonzero in (1) allows positive \(p\)-adic valuation less than \(j\).

[Ota, *Kato's Euler system and the Mazur–Tate refined conjecture of BSD type*, Amer. J. Math. **140** (2018), §2 and Theorem 5.17](https://doi.org/10.1353/ajm.2018.0012) · [Author's text](https://arxiv.org/pdf/1509.00682)

## Simultaneously specifying finitely many discrete logarithms

Fix distinct rational primes \(s_1,\ldots,s_t\), a positive integer \(M\), and a unit \(d\bmod M\). For every sufficiently large \(p\), every \(j\ge1\), and any \(L_i\in\mathbf Z/p^j\), there is a positive-density set of primes \(q\) such that
\[
 \begin{gathered}
 q\equiv d\bmod M,\qquad v_p(q-1)=j,\qquad E(\mathbf F_q)[p]=0,\\
 \operatorname{ind}_{g}(s_i)\equiv L_i\bmod p^j\quad(1\le i\le t)
 \end{gathered}                                                     \tag{3}
\]
for a single primitive root \(g\) at each \(q\). We can require \(q\) to avoid any fixed finite set.

To prove this, put \(n_0=p^j\) and \(F=\mathbf Q(\mu_{n_0})\). Exclude primes \(p\le5\), those dividing \(M\varphi(M)\prod s_i\), and the finite exceptional primes of Serre's open image theorem. The extension
\[
 H=F(s_1^{1/n_0},\ldots,s_t^{1/n_0})
\]
has group \((\mathbf Z/n_0)^t\) over \(F\). Indeed, valuation at a prime above \(s_i\) shows independence of the \(s_i\) modulo \(F^{\times n_0}\), since \(s_i\ne p\) is unramified in \(F\). Fix a primitive \(\zeta\in\mu_{n_0}\) to identify the Kummer coordinates. Inertia at \(s_i\) supplies its entire \(i\)-th cyclic factor: the radical of \(s_i\) is totally ramified there, whereas adjoining the other radicals of units, whose polynomials have unit discriminant there, is unramified. Thus inertia away from \(p\) generates the group of \(H/F\). The extension \(F(\mu_{p^{j+1}})/F\) is cyclic of order \(p\) and unramified outside \(p\), hence disjoint from \(H/F\). These two extensions have \(p\)-power degree, while \(F(\mu_M)/F\) has degree prime to \(p\); all three can be prescribed independently. Also \(F\cap\mathbf Q(\mu_M)=\mathbf Q\).

Finally \(\operatorname{Gal}(F(E[p])/F)=\mathrm{SL}_2(\mathbf F_p)\). Indeed \(\mathbf Q(E[p])\cap F=\mathbf Q(\mu_p)\): every abelian quotient of the full group \(\mathrm{GL}_2(\mathbf F_p)\) factors through determinant because \(\mathrm{SL}_2(\mathbf F_p)\) is perfect, and the determinant field is \(\mathbf Q(\mu_p)\). The other three extensions have abelian compositum over \(F\), so perfectness gives disjointness from \(F(E[p])\) over \(F\). In this last factor choose \(\operatorname{diag}(2,2^{-1})\), having no fixed vector. In the cyclotomic layers choose \(1+p^j\bmod p^{j+1}\) and \(d\bmod M\). In \(H/F\) send \(s_i^{1/n_0}\) to \(\zeta^{L_i}s_i^{1/n_0}\). These prescriptions define an element of the Galois group of the entire compositum over \(\mathbf Q\) that is trivial on \(F\). Chebotarev supplies a positive-density set of rational primes with this conjugacy class. Above each such \(q\) choose a prime with the specified Frobenius representative. The chosen embedding of \(F\) gives a primitive \(\bar\zeta\in\mathbf F_q^\times\), and the Frobenius action gives \(s_i^{(q-1)/n_0}=\bar\zeta^{L_i}\) in \(\mathbf F_q^\times\). Choose a generator \(g\) such that \(g^{(q-1)/n_0}=\bar\zeta\). This is possible since \((\mathbf Z/(q-1))^\times\to(\mathbf Z/n_0)^\times\) is surjective. These facts prove (3).

## Exact modular symbols on the ends of the sum

Write \(M_f(x,y)\) for the plus integral on the path from cusp \(x\) to cusp \(y\), using the same orientation and normalization so \(m(r)=M_f(\infty,r)\). It is additive in paths and invariant under \(\Gamma_0(N)\). For every fixed positive integer \(a\), if \(q'\equiv q\bmod aN\), then
\[
                              m(a/q')=m(a/q).                        \tag{4}
\]
Indeed \(\gamma=\bigl(\begin{smallmatrix}1&0\\(q'-q)/a&1\end{smallmatrix}\bigr)\in\Gamma_0(N)\) fixes 0 and carries \(a/q\) to \(a/q'\). Its period \(M_f(\infty,\gamma\infty)\) is zero, by inserting the fixed cusp \(0\) and using invariance.

The real period homomorphism on closed paths is nonzero, since the real component of a nonzero holomorphic differential is a nonzero harmonic one-form on the compact modular curve. Some \(\gamma_0\in\Gamma_0(N)\) therefore has nonzero plus period. Here \(m(0)=L(E,1)/\Omega^+=0\) since \(E(\mathbf Q)\) has positive rank and analytic rank zero implies rank zero by the modular rank-zero theorem. Consequently \(m(\gamma_0 0)=M_f(\infty,\gamma_0\infty)\ne0\). Write \(\gamma_0 0=b/d_0\) in lowest terms with \(d_0>0\); determinant one and \(\gamma_0\in\Gamma_0(N)\) give \((d_0,Nb)=1\). Denote this nonzero rational value by \(c\). By Dirichlet's theorem take arbitrarily large primes \(a\equiv b\bmod d_0\) avoiding \(Nd_0\). Translation by integers preserves the symbol, so \(m(a/d_0)=c\).

For each such fixed cutoff \(a\) apply (3) with \(M=aN\), \(d=d_0\), and the primes \(s_i\le a\). Prescribe exponent zero for each \(s_i<a\) and exponent two for \(s_i=a\). Now \(k_h=0\bmod p^j\) for every \(1\le h<a\) by factorization, and \(k_a=2\bmod p^j\). Formula (4) gives \(m(a/q)=c\) for these very same \(q\). Thus the first \(a\) summands of (1) total \(c\). Also \(m((q-h)/q)=m(h/q)\) by periodicity and evenness of the plus part, and \(k_{q-h}=k_h\) since \(p\) is odd. With \(q>2a+1\) the two ranges are disjoint. After excluding the fixed primes dividing the numerator or denominator of \(2c\), their combined contribution is the unit \(2c\bmod p^j\).

For these same primes the full coefficient is
\[
       B_{E,p^j}(q)=2c+\sum_{a<h<q-a} m(h/q){k_h\choose2}\pmod {p^j}.
\]
The argument gives no value for this middle sum. Excluding the residue \(-2c\) for infinitely many distinct \(p\) would suffice by (2). Equation (3) permits ever larger \(j\) at each \(p\) without a size bound on \(q\). Baker–Harman's large-prime-factor family in the preceding note instead gives \(p>q^{0.677}\) and \(j=1\). No intersection of these two prime families is used or asserted.

## Varying the complete end contribution through every residue

The two end intervals together can realize every element of \(\mathbf Z/p^j\), keeping the cutoff, the fixed congruence conditions on \(q\), and the Frobenius conjugacy class on \(E[p]\) fixed. The auxiliary prime \(q\) varies with the chosen residue. In particular, this result does not compare the middle sums at two such primes.

Keep \(b,d_0,c\) from the proof of (4). Choose any sufficiently large integer \(A\); the prime number theorem in the fixed progression \(b\bmod d_0\) gives three distinct primes \(s_1,s_2,s_3\in(A/2,A]\) in that progression, avoiding \(Nd_0\). Apply (3) with fixed \(M=Ns_1s_2s_3,\ d=d_0\), and all primes at most \(A\) as the log inputs. Take \(q>2A+1\). Formula (4) and translation give \(m(s_i/q)=m(s_i/d_0)=c\) for each \(i\). Prescribe \(k(s_i)=z_i\in\mathbf Z/p^j\) and \(k(\ell)=0\) at all other primes \(\ell\le A\). Because no \(s_i\) has a proper multiple at most \(A\), the only possible nonzero summands in the first interval are at these three primes. Including the symmetric last interval gives exactly
\[
                    c\sum_{i=1}^3 z_i(z_i-1)\pmod {p^j}.             \tag{5}
\]

Fix a sufficiently large odd \(p\) for which \(c\) is a unit and \(j\ge1\). To set (5) equal to a prescribed \(h\), it suffices to solve
\[
              y_1^2+y_2^2+y_3^2=3+4h/c\pmod{p^j},
              \qquad y_i=2z_i-1 .
\]
Every element of \(\mathbf F_p\) is a sum of two squares: the two translates of the square set used in \(x^2=t-y^2\) each have size \((p+1)/2\), hence meet. Set \(y_3=1\) modulo \(p\), and use this observation for the remaining two squares. At least one partial derivative of the ternary form is a unit, namely \(2y_3\). Keeping any lifts of \(y_1,y_2\), the elementary one-variable Hensel lemma supplies \(y_3\bmod p^j\). With these \(z_i\), (3) gives a positive-density set of \(q\) realizing \(h\). Neither \(M,d_0\) nor the prescribed action on \(E[p]\) has changed. The same construction works for every \(h\) and leaves the corresponding middle interval unevaluated.
