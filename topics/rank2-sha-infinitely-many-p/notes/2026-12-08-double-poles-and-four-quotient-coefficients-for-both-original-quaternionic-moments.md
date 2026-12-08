# A second-kind differential with double poles and four target coefficients for both original quaternionic moments

Use the actual old arrays \(W\), the fixed coefficient field \(L\), and the two ordered pairs \((225,25),(-1800,-200)\) of the [complete quaternion norm-shell identity](2026-12-08-the-fixed-weight-two-newform-in-the-complete-quaternion-norm-shells-of-both-supersingular-first-moments.md). Let \(p>7\) be a good inert prime outside the same finite exclusions, \(e=p+1,\ r=p-2,\ w=3p-1=3e-4\). Write \(\mathcal A\) for the Hasse invariant with Tate expansion one. We prove that \(H=p^{-2}T_{p,w}S\) is divisible by \(\mathcal A\) in the special fibre. The differential \(\Xi={\rm KS}(H/\mathcal A^3)\) has poles of order at most two. Its trace to \(E_{75}\) therefore uses only the tangent of the fixed modular map. We also calculate which input coefficients can occur in each such local pairing. The four coefficients are taken at the actual Frobenius quotient, with its transported old marks.

## An integral division using the full right unit

For \(q=x+jy\), right multiplication by the rational order unit \(j\) sends \((x,y)\) to \((-\bar y,\bar x)\). It preserves \(W\) on every norm shell, including the vanishing condition at the old primes. In fact \(\overline{qj}=j^{-1}\bar q\); insert the global rational element \(j\) on the left of the adelic input, using the right spherical compact at every non-old prime and the full real invariance of the weight-zero form. The \(\mathbf Q\)-linear projection onto \(L\) also preserves this equality. This argument applies to each old vector separately.

Put \(a=Nx,\ b=Ny\), and denote by \(K_+(a,b),K_-(a,b)\) the two bracket kernels with ordered weights \((p+2,1),(1,p+2)\). Then \(K_+(b,a)=-K_-(a,b)\) since \(r\) is odd, and \(e\) is even. Averaging the original sum with its right-\(j\) translate gives the characteristic-zero identity
\[
 S_1=\frac Sp=\frac12\sum_{x,y}W(x,y)
 \left(K_+(a,b)\ell_p(x)+K_-(a,b)\ell_p(y)\right)\mathbf q^{a+b},
 \qquad \ell_p(x)=\frac{x^e-\bar x^e}{p}.                       \tag{1}
\]
Here \(\ell_p(x)\) is integral since conjugation on \(\mathcal O_K/p\) acts by \(p\)-power and both \(x^e,\bar x^e\) reduce to the same norm. The divided harmonic theta series \(\sum_{x\equiv v}\ell_p(x)\mathbf q^{Nx}\) is a genuine holomorphic form at our tame level: its two weight-\(p+2\) constituents have the same scalar level, and division by \(p\) is integral on the smooth model by the expansion principle at the geometric Tate cusp. Equivalently the polynomials \(x^e,\bar x^e\) have the same even harmonic degree in the finite Weil transformation. All statements on connected components use the corresponding expansion or a fine connected enlargement as in the preceding note.

The unbracketed input has weight \(p+3\). Put
\[
 B_p=\sum_{x,y}W(x,y)(\ell_p(y)-\ell_p(x))\mathbf q^{a+b},
                    \qquad {\rm wt}(B_p)=p+3.
\]
For \(0\le j\le r\), the coefficient of \(n^j a^{r-j}\) in the bracket polynomial with \(n=a+b\) is
\((-1)^{r-j}\binom{k_f+r-1}{j}\binom{3p-3-j}{r-j}\).
This follows by expanding the powers of \(n-a\) before Vandermonde. For \(0\le j<r\) the second factor is divisible by \(p\), since it is \(\binom{2p-1+r-j}{r-j}\) with \(0<r-j<p\). At \(j=r\) the first factor is \(-1\bmod p\) for \(k_f=p+2\) and \(+1\) for \(k_f=1\). With \(\theta=\mathbf q\,d/d\mathbf q\) we obtain the integral residue identity
\[
                     2S_1=\theta^{p-2}B_p\qquad\text{in \(q\)-expansions modulo \(p\)}. \tag{2}
\]
As a homogeneous Katz-form identity it reads \(2\mathcal A^{p-2} S_1=\theta^{p-2}B_p\). Both sides have weight \(p^2+1\).

## The Hasse factor at every supersingular point

At a geometric supersingular point \(P\) of the fine tame curve, choose any integral lift of the marked elliptic curve and nonvanishing differential over the completion \(R\) of a maximal unramified extension at \(p\). For every subgroup of order \(p\) in the generic fibre let \(\phi_D:E\to E_D=E/D\) be the quotient and choose an integral local frame \(\nu_D\) near its reduction, the same Frobenius quotient \(P^{(p)}\) with all tame marks pushed forward. Fix an integral local frame \(\nu\) at \(P\) and put \(\phi_D^*\nu_D=\lambda_D\nu\).

Here are the local field and derivative estimates required below. A height-two special formal group has \(p\)-series whose first nonzero term after reduction has degree \(p^2\). At an unramified lift the intervening coefficients are multiples of \(p\). Hence all nonzero \(p\)-division parameters have valuation \(1/(p^2-1)\). More explicitly, adjoining \(\rho^{p^2-1}=p\) and putting \(z=\rho v\) in the \(p\)-series, the equation after division by \(p\rho\) reduces to \(v+u v^{p^2}\), \(u\ne0\). Each of the \(p^2\) distinct roots lifts by Hensel. The conjugation \(\rho\mapsto\zeta\rho\) multiplies the reduced labels \(z/\rho\) by \(\bar\zeta\), equal to scalar multiplication by \(a\) on the group when \(\bar\zeta=a\in\mathbf F_p^\times\): addition reduces to addition of labels and reduction is injective on the \(p^2\) points. Consequently every cyclic \(D\) and its marked quotient are defined over the subextension of ramification index \(e\) fixed by \(\mathbf F_p^\times\). The entire set of subgroups is stable under Galois. The quotient power series has simple zeros at the \(p\) points of \(D\) and is a unit times their Weierstrass product in the unit disk near its special origin, since its reduction has inseparable degree \(p\) there. Its linear coefficient is a unit times the product of the \(p-1\) nonzero parameters. This proves
\[
          v_p(\lambda_D)=1/e,\qquad v_p(t_D)\ge 1/e,                 \tag{3}
\]
where \(t_D\) is any integral target parameter vanishing at a chosen unramified lift of \(P^{(p)}\). Every local expression below is evaluated in these actual quotient coordinates.

By the weight-\(w\) geometric Hecke formula the lift of \(H\) at the source is \(p^{-2}\sum_D\lambda_D^w S_1(E_D,\nu_D)\). The normalization follows from \(S=pS_1\) and \(T_{p,w}\) having the factor \(p^{-1}\) before the isogeny sum. Each summand has valuation at least \(w/e-2=1-4/e>0\). Their sum is defined over the original unramified ring and so vanishes modulo \(p\). Applying this at every geometric supersingular point proves, by the simple zeros of \(\mathcal A\), that there is a regular form
\[
        H=\mathcal A\, H^{(1)}\pmod p,\qquad {\rm wt}(H^{(1)})=2p.   \tag{4}
\]
In particular the pullback of \(t=-x/y\) on the target \(E_{75}\) only needs its first jet in (5) of the preceding note. If \(\mathcal A=s\,\nu^{p-1}\) locally in the special fibre, \({\rm KS}(\nu^2)=v(s)\,ds\), and \(b^*\omega_{75}=g(s)\,ds\) for the fixed modular map with any actual tame depletion included, that formula becomes
\[
     \Lambda_p=\frac{c_b K_p}{\deg b'}\sum_{P\ {\rm ss}}
          g(0)v(0)\left(H^{(1)}/\nu^{2p}\right)(P).                \tag{5}
\]
Here \(b'=(1-{\rm Fr}^{2m})b\), \(K_p\in\mathbf F_p^\times\) is the explicit Cartier coefficient of \(x\omega_{75}\), and \(\Lambda_p=-12e\delta\tau_p M_{ij,p}\) is the scalar for the particular original row. This uses \(\Xi={\rm KS}(H^{(1)}/\mathcal A^2)\); its zero residues also follow from its Cartier image being holomorphic. At a ramification point of \(b\) with \(g(0)=0\) the local summand is zero.

## Four coefficients on the actual quotient

Fix integral lifts of the two local uniformizers \(s,t\) and the de Rham frames \((\nu,\eta)\), \((\nu_D,\eta_D)\), normalized to have symplectic pairing one. Use common frames around the respective residual marked points. On the target disk write \(S_1=F(t)\nu_D^w\) and write the source Hecke expression relative to \(\nu^w\). Put
\[
     \nabla_{\partial_s}\nu=a\nu+b_0\eta,\quad
     \nabla_{\partial_t}\nu_D=a'\nu_D+b'_0\eta_D,\quad
     \phi_D^*\eta_D=c_D\nu+(p/\lambda_D)\eta .
\]
The constants \(b_0,b'_0\) are local units by Kodaira--Spencer. The entry \(c_D\) is integral since the subgroup extends to a finite flat subgroup of the good elliptic model and the isogeny acts on integral de Rham cohomology. On the generic fibre choose the local branch through \(D\); the degeneracy map to the source is étale there. Horizontality of its pullback gives, by equating the two coefficients of \(\nabla(\phi_D^*\nu_D)\),
\[
 t_D'=\frac{\lambda_D^2 b_0}{p b'_0},\qquad
 \lambda_D'=\frac{\lambda_D^2 b_0 c_D}{p}
            +\frac{\lambda_D^3 b_0 a'}{p b'_0}-\lambda_D a .       \tag{6}
\]
Here primes on \(t_D,\lambda_D\) denote source differentiation, and \(a',b'_0\) are target connection entries, evaluated at \(t_D\). In particular \(v_p(t_D'),v_p(\lambda_D')\ge 2/e-1\).

Let \(F_j=[t^j]F\). The finite functional giving \(H^{(1)}(P)/\nu^{2p}\) in the chosen coordinate \(\mathcal A/\nu^{p-1}=s\) is the reduction of
\[
   p^{-2}\sum_D\sum_{j=0}^3 F_j
       \left(w\,\lambda_D^{w-1}\lambda_D't_D^j
              +j\,\lambda_D^w t_D^{j-1}t_D'\right).                 \tag{7}
\]
Interpret the second term as zero when \(j=0\). Indeed \(H(0)=0\bmod p\) and this is the derivative of its local coefficient at \(s=0\), up to the discarded tail. The derivative of the full pullback section is a rigid convergent sum on each generic branch. For each \(j\) the valuation of each term including \(p^{-2}\) is at least \((j-3)/e\), by (3) and (6). The series of differentiated target terms converges at \(t_D\) by this same bound. For \(j\ge4\) the total Galois-stable sum has positive valuation and belongs to the unramified field, hence is zero modulo \(p\). For \(0\le j\le3\) the lower bound is strictly greater than \(-1\); the trace of each column is integral. Replacing any one of the four coefficients by a different lift of the same residue also changes (7) by a multiple of \(p\). This proves that the four coefficients of \(S_1\bmod (p,t^4)\) on this actual target suffice, including its true tame character. In a different parameter one divides the derivative in (7) by the unit derivative of \(\mathcal A/\nu^{p-1}\). All choices of lift and coordinates give the intrinsic expression (5).

The inputs in (7) vary with \(p\): (2) identifies them with the homogeneous divided differential operator on the actual norm theta series. Equations (4)--(7) establish a uniform bound of four on the number of local target coefficients and a first-jet formula for the fixed map. The nonvanishing of the resulting weighted sum for infinitely many \(p\) remains unresolved.

## The fixed weight-four subspace and the normalization on \(\theta f_{75}^{[M]}\)

Write \(f=f_{75}^{[M]}\) in its original rational \(q\)-normalization. All exclusions below enlarge the fixed finite set only. For a realized input, including a difference of two inputs, set \(D=S_1\bmod p\), and keep the homogeneous relation \(2D\mathcal A^{p-2}=\theta^{p-2}B\). The physical scalar vanishes on differences for which \(B\) belongs to \(\mathcal A M_4\); on the comparison input \(B=\theta f\) its geometric projection has value exactly one. Here is a proof of both assertions.

First specify the projection when the entire Cartier output has not already been identified with a multiple of \(f\). For any of the differentials of at most double pole on the supersingular divisor used here set
\[
 I(\xi)=\sum_{P\ {\rm ss}}\operatorname{Res}_P((t_{75}\circ b')\xi),\qquad
 {\cal L}(\xi)=\frac{c_b K_p}{\deg b'} I(\xi).
\]
The sum evaluates the double polar coefficients of \(\xi\) against the cotangent values of \(b^*\omega_{75}\) at the same points; changing any linear local test by a term of order at least two has no effect. Simple polar parts give zero. The trace to \(E_{75}\) has poles only at \(O\), of order at most two, hence its Cartier image is holomorphic and
\[
       b'_*\mathcal C\xi
           =(\deg b'/c_b)\,{\cal L}(\xi)^{1/p}\omega_{75}.
\]
This is the same calculation with \(x\omega_{75}\) as in the preceding note. It applies also before one knows whether individual residues of \(\xi\) vanish, because its trace has a single possible pole and \(t_{75}\) vanishes at that pole.

The functional \(I\) has good Hecke eigenvalues \(a_\ell(f)\). Indeed its local pairing is that between a double polar differential modulo simple poles and a cotangent value. For an étale change of parameter the two factors transform by inverse scalars. At a prime \(\ell\) away from the tame level and \(p\), the correspondence is étale on both sides above the supersingular points. On differentials its action is pullback on the quotient side followed by trace on the source side: the factor \(\ell^{-1}\) in the weight-two formula is exactly the Kodaira--Spencer change for the isogeny. Dividing the higher-weight numerator by the appropriate power of the Hasse invariant commutes with this operation in characteristic \(p\), since the Hasse section is compatible with pullback of frames under a prime-to-\(p\) isogeny. Thus the adjoint in this local pairing is the transposed Hecke correspondence on \(b^*\omega_{75}\), equivalently \(\langle\ell\rangle^{-1}T_\ell\). The fixed form has trivial diamond and is an eigenform at every such prime. This proves the assertion without inferring an eigenrelation on two meromorphic functions from their values at a single cusp.

Suppose \(B=\mathcal A G\) for \(G\in M_4\), on the original fixed tame level. There is a *fixed* polynomial \(P\) in finitely many good Hecke operators separating this space from the system \(\ell\mapsto\ell a_\ell(f)\). To see this, work first over a fixed number field containing the eigenvalues of the full characteristic-zero weight-four space, including Eisenstein series and old multiplicities. No constituent has the specified system of traces at all good primes: the semisimplified representation of the cyclotomic twist of \(f\) has Hodge--Tate weights \(\{1,2\}\), whereas every weight-four constituent has weights \(\{0,3\}\), also for the sum of the two Eisenstein characters. Chebotarev and equality of traces would identify these semisimplifications. Use a fixed auxiliary prime for the Galois representations, independently of the study prime. For each constituent choose a good prime at which a trace differs. A product of the corresponding linear factors, to sufficiently large fixed powers to kill any generalized space, annihilates \(M_4\); it is nonzero at the indicated twisted trace system. Outside a finite set this value is a unit, and the same fixed polynomial kills the full residual \(M_4\). Indeed coherent cohomology and base change on the fixed proper tame model identify that space with the reduction of a fixed characteristic-zero lattice outside finitely many primes. Exclude the finitely many primes used in the polynomial or in the coefficient lattice. One can take all coefficient conjugates upon choosing separating primes for all constituents: equivalently one can work throughout over a fixed larger unramified coefficient field at the study prime.

In weight \(w\) use \(P((\ell T_{\ell,w})_\ell)\). The \(q\)-expansion formula gives \(\ell T_{\ell,w}\theta^{p-2}G=\theta^{p-2}T_{\ell,4}G\bmod p\), including the diamond term, since \(w-4-2(p-2)=p-1\). Consequently \(P((\ell T_{\ell,w})_\ell)S_1=pC\) with \(C\) an integral tame form. Applying the same polynomial to \(H=p^{-1}T_{p,w}S_1\) gives \(T_{p,w}C\). Its reduction has filtration at most \(p+1\), by \(w(UC)\le p+(w(C)-1)/p\) and the weight congruence \(w(UC)\equiv2\bmod p-1\). Thus in the weight-\(w\) bundle it has at least two Hasse factors, so the corresponding divided differential has at most simple supersingular poles. Its \(I\) is zero. Hecke equivariance now gives
\[
         P((\ell a_\ell(f))_\ell)\,I(\Xi)=0,\qquad I(\Xi)=0 .       \tag{8}
\]
In particular for either physical input, nonzero \(\Lambda_p\) requires a nonzero projected component of the genuine supersingular quotient \(M_{p+3}/\mathcal A M_4\).

We compute the normalization on one explicit class of that quotient. The supersingular coefficient \(a_p(f)\) is zero and \(Uf=-p V f\) exactly in characteristic zero. This remains true after the fixed tame depletion. Hence \(U f\bmod p=0\) and \(\theta^{p-1} f=f\) in \(q\)-expansions modulo \(p\). The input \(B=\theta f\) therefore gives \(S_1=\mathcal A^3 f/2\) in weight \(3p-1\). For the comparison use the two integral forms
\[
 H_h=p^{-1}T_{p,w_h}(E_{p-1}^{\,h} f),\qquad
 w_h=h(p-1)+2,\qquad
 \Xi_h={\rm KS}(H_h/\mathcal A^h),\qquad h=2,3,                  \tag{9}
\]
where \(E_{p-1}\) is the normalized holomorphic Eisenstein lift. The geometric input for the stated normalization is \(\Xi_3/2\). Changing its chosen characteristic-zero lift of \(S_1\) by \(pC\) adds the already harmless \(T_{p,w}C\). The \(p\)-integrality in (9) follows from \(Uf=-pVf\) and \(E_{p-1}\equiv1\bmod p\) at the cusp. In the same cusp put \(E^\circ=(E_{p-1}-1)/p\), and define the meromorphic differential \(Y\) by its expansion \((U^2(E^\circ f)\bmod p)\,d\mathbf q/\mathbf q\). Its existence, with the inverse coefficient Frobenius if needed, follows from either of these global Cartier identities:
\[
                   \mathcal C\Xi_h=-{\rm KS}(f)+hY .               \tag{10}
\]
Indeed the huge \(p^{w_h-1}V\) correction disappears after division by \(p\), and \(E_{p-1}^h=1+hpE^\circ\bmod p^2\) in the Tate expansion. Both \(f\) and this expansion of \(E^\circ\) have rational coefficients. This calculation by itself need not identify the full \(Y\) with \(f\).

We compare the double polar parts of the two differentials in (9). At a supersingular point with fine tame marks use the crossed Frobenius and Verschiebung branches of the order-\(p\) correspondence, over the completed unramified ring. In the standard nodal description (Katz--Mazur, *Arithmetic Moduli of Elliptic Curves*, chapter 13, including the crossings theorem and the \(\Gamma_0(p)\) moduli problem), take as coordinates the differential factors \(\lambda,\mu\) of the isogeny and its dual, so \(\lambda\mu=p\). Here is why these particular factors give parameters. On the special Frobenius branch \(\lambda=0\) and \(\mu\) is the source Hasse invariant times a unit; conversely on the Verschiebung branch \(\mu=0\) and \(\lambda\) is the target Hasse invariant times a unit. These zeros are simple at the supersingular point. Thus they generate the maximal ideal of the regular node, and the exact duality product gives the indicated integral presentation. This use of a fine level avoids the thickness of the unmarked coarse curve.

Choose source and target local coordinates \(s,t\) whose reductions are the corresponding Hasse sections evaluated on the chosen frames. On the \(\mu=0\) component identify the source with the Frobenius twist of the target. If that identification sends \(\nu_t^{(p)}\) to \(c\nu_s\), then
\(\lambda=c\,t\) and \(s=c^{p-1}t^p\) there. The nonvanishing frame conversion \(c\) need not be constant along the branch. In particular the coefficients of \(\lambda\) in \(t\), and of \(\lambda^p\) in \(s\), have the *same* residual value \(r_0=c(0)^{-1}\). On the opposite branch \(s=d_0\mu+O(\mu^2)\), \(d_0\ne0\), with no prescribed frame sign.

At a branch over an integral lift with \(s=0\), \(v_p(\lambda)=1/e\) as above. Write \(\sim\) for equality of the leading terms at this valuation. Lifting the branch expansions to the node gives
\[
     \lambda^e/p\ \sim -d_0/r_0,\qquad
     {d\lambda\over ds}\ \sim-{\lambda^2\over d_0p},\qquad
     t\sim r_0\lambda,\qquad {dt\over ds}\sim r_0\,{d\lambda\over ds}.  \tag{11}
\]
For detail, along \(\mu=p/\lambda\), the two leading terms of \(s\) are \(r_0\lambda^p+d_0 p/\lambda\), both of valuation \(p/e\). Pure terms of higher degree on the branches, mixed terms, and \(p\)-corrections to their coefficients have strictly larger valuation. The derivative of the second term with respect to \(\lambda\) has valuation \((p-1)/e\); differentiating the first term brings an extra \(p\). Each term of the remainder has valuation after differentiating at least its original valuation minus \(1/e\), strictly larger than \((p-1)/e\). For \(t\), the single leading term has valuation \(1/e\) and the differentiated remainder has positive valuation. These arguments apply also to the actual Eisenstein coefficient \(E_{p-1}(E_D,\nu_D)=t_D+O(p)\); differentiating the integral target \(p\)-correction adds \(p O(1)\,dt_D/ds\).

The target value \(f(E_D,\nu_D)\) reduces at all these quotients to the target coefficient \(f(P^{(p)},\nu_t)\). In the derivative of a summand for \(H_3\), the derivative hitting this last factor contributes positive valuation, as do the higher terms discarded in (11). Compare the coefficient of \(f(P^{(p)},\nu_t)\) in that derivative with its coefficient in \(H_2(0)\). Before tracing, the latter coefficient has valuation zero since \(p^{-2}\lambda^{2p}t^2\) does. The ratio of leading factors is
\[
    (3p+2) r_0 \lambda^{p-1}{d\lambda\over ds}
              \ \sim\ (3p+2)\ \equiv 2\pmod{\mathfrak m}.
\]
This compares coefficients and so also treats a zero of \(f\) at the marked point. The trace belongs to the unramified ring in both cases. Consequently \(H'_3(0)=2H_2(0)\bmod p\). Also \(H_3(0)=0\bmod p\), by the same isogeny bound as in (4). The local divided differentials now give
\[
                    \Xi_3-2\Xi_2
                  \ \text{has at most simple supersingular poles}.    \tag{12}
\]
All are sent to \(O\) by \(b'\). Its trace is holomorphic on \(E_{75}\) (a single possible simple pole of a differential has residue zero), and the Cartier operator on the holomorphic line there is zero. Applying the trace to (10) and using (12) proves
\[
 b'_*(Y)=b'_*{\rm KS}(f),\qquad
 b'_*\mathcal C(\Xi_3/2)=b'_*{\rm KS}(f)
                     =(\deg b'/c_b)\omega_{75},\qquad
                     {\cal L}(\Xi_3/2)=1 .                           \tag{13}
\]
This fixes the normalization on the actual \(\theta f\) line of the supersingular quotient. The two old inputs in (1) still require their own component in this pairing. Equation (13) certifies that the pairing itself is nonzero for every sufficiently large inert study prime.
