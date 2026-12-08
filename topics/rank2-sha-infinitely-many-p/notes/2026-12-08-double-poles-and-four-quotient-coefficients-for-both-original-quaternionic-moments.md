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
