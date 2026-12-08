# R1357 — 两次 Cartier 操作还原原新形式与完整超奇异标量

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-both-cartier-operations-recover-the-original-newform-and-its-supersingular-scalar.md)。以下保留全部证明正文。

# Both Cartier operations recover the original newform, and a supersingular value sum recovers its native scalar

Use the entire mixed second moment of the [crossed old vector](../notes/2026-12-08-the-crossed-old-vector-and-the-mixed-second-moment-of-the-two-rank-two-curves.md), with its two rank-two curves \(D=E_{-648},D'=E_{-200}\), reference \(R=E_{-45000}\), \(E_d:y^2=x^3+d\). The primes \(p\equiv11,17\bmod24\) are sufficiently large. We keep both quaternionic marks, every fixed old norm shift and the good Hecke projector of that note. The form \(f_R\) is the normalized *weight-two* newform of \(R\). Bars denote reduction at the chosen prime of the fixed coefficient field; base change to the algebraic closure of the residue field is allowed. We use the relative Cartier operator \(C\), with \(X^{(p)}\) as target, so external scalars remain linear. The Hasse invariant on the tame modular curve is denoted by \(H_a\), to distinguish it from the signed quotient of the curves.

For these primes there is an explicitly normalized scalar \(m_p\), nonzero exactly when the original second test is nonzero modulo \(p\). The whole meromorphic differential computed below satisfies
\[
                       C^2\Omega_p=m_p\, f_R^{(p^2)}\,dq'/q'.       \tag{1}
\]
Here the expression on the right denotes the regular differential with the indicated Fourier expansion at the transported cusp. Moreover \(m_p\) is a single supersingular sum, equation (8) below. Its inputs at each supersingular point are the *values* of the two divided CM theta series at the indicated finite tame correspondences. All Laurent coefficients below the highest pole drop out after projection to the reference elliptic curve. The formula does not prove that the sum is nonzero for infinitely many \(p\).

## A modular numerator and its good Hecke action

Use the Fourier convention of (6) in the preceding note. Write \(w=p^2+1\), \(\vartheta=q_0d/dq_0\), and \(V_r f(q_0)=f(q_0^r)\). Let \(F_p\) be the sum of its complete normalized mixed inputs *before* the good linear combination \(\sum_d b_d T_d\). More explicitly each term from the finite old expansion, including its old Fourier scalar, element-to-ideal multiplicities and the factor \(1/6\), has the modular factor
\[
        -k_p^2(r_b/r_a)\,
              V_{r_a}(\vartheta^{p-3}\bar P_{A,p})\,V_{r_b}\bar P_{B,p}.
                                                                    \tag{2}
\]
Here \(k_p=-p/(2\log_p(\gamma/\bar\gamma))\) as in that note, \(r_a=N a_0,\ r_b=5Nb_0\) are the actual old norm shifts, and \(P_{C,p}=(\Theta_{C,p+1}-\Theta_{C^c,p+1})/p\) with the prescribed old restrictions. The level can be taken fixed, supported on \(2,3,5\) and divisible by the conductor of \(f_R\). The nebentype of the product is trivial: the two CM theta series contribute the square of the quadratic character of \(K\) and \(AB|_{\mathbf A_\mathbf Q^\times}=1\) since the joint old character is anticyclotomic. Conjugating an individual ray character does not change its restriction to rational ideals. The theta operator preserves tame nebentype. Old dilations/depletions can all be realized at this common level. Use a fine tame modular curve \(X_1(N)\), increasing the exponents at \(2,3,5\) if necessary.

For every \(m\ge2\) and \((e,30p)=1\), the coefficient at \(12ep^m\) is exactly the complete old \(uv\)-reading on the norm-\(4ep^m\) shell, reduced modulo \(p\), before the \(b_d\). Indeed the proof of (2) only used \(r_a n+r_b n'\equiv0\bmod p\) in replacing \(1/(nn')\) by \(-(r_b/r_a)n^{-2}\). The old coefficient depends only on the finite marks, and the powers \(u,v\bmod p\) use the same generator \(\gamma\) at every \(m\). When either unshifted norm is divisible by \(p\), both are and the differentiated slot removes that summand. If \(e\) is divisible by an old prime, the coefficient at \(12ep^m\) is zero: any contributing old quaternion has norm \(4ep^m\) and the old function, extended by zero, requires its norm valuations at \(2,3,5\) to be exactly \(2,0,0\). This argument uses the *sum* of all old Fourier terms.

Let \(T_d^{[w]}\) denote the ordinary tame Hecke operator on weight \(w\) modular forms, with the integral Fourier-coefficient normalization. Let \(U_{12}=U_2^2U_3\) at the fixed old level, normalized by coefficient extraction. Put
\[
            N_p=U_{12}\sum_d b_d T_d^{[w]}F_p,\qquad
            m_p=[q_0^{p^2}]N_p .                                    \tag{3}
\]
All coefficients \(b_d\) are the ones for the *quaternionic* projector \(e_R\). We do not claim that this polynomial isolates a single eigenspace on weight \(w\) modular forms. At Fourier index \(n\), \(T_d^{[w]}\) sums over \(h\mid(d,n)\) with coefficient \(h^{w-1}\); all characters here are trivial. In the residue field \(h^{w-1}=h^{p^2}=h\) for these good integers. The factor \(h\) is precisely the central term in the quaternionic identity
\[
                         T_jT_d=\sum_{h\mid(j,d)}h\,T_{jd/h^2}.
\]
The central quaternion multiplication by \(h\) preserves both normalized logarithms and the old central-trivial test. Thus for \((j,30p)=1\) the Fourier index \(jp^m\) of \(N_p\) computes the same mixed reading as the original \(T_j e_R\). This equality uses \((d,12p)=1\) and holds for overlapping good factors of \(j,d\) as well.

The crossed raw second equality continues to hold with \(T_j e_R\) inserted: the projector at the reference toric character still kills the crossed vector, since the good \(T_j\) commutes with that projector and acts by the eigenvalue \(a_j(R)\) on the whole isolated packet. Thus minus four times this mixed reading equals the true raw second moment of \(T_j e_R{\cal E}c\) on that sphere. For \(m=2\) it is \(a_j(R)\) times the original raw second reading, with its fixed nonzero factor \(k\) from the original projected vector. In particular \(m_p=-k M_2/2\bmod p\) in the normalization of the preceding note, where \(M_2\) is the original binomial moment and \(M_0=M_1=0\bmod p\).

For \(m\ge3\) the raw second reading modulo \(p\) on the *actual* spherical eigenvector is zero. To verify the possibly special lower boundary, group the forward neighbors at radius \(m\) by their vertex at \(m-1\). Their weight-two function values sum to minus the value at its backward vertex, since the spherical Hecke eigenvalue \(a_p(R)=0\) at the inert prime. For \(m-1\ge2\) all the forward neighbors have the same first wild exponent \(i\bmod p\) as that vertex. If \(m=3\), the \(p\) different lifts of a fixed radius-one vertex to radius two have first exponents running through the whole of \(\mathbf F_p\). Their squared-exponent sum is zero modulo \(p\). If \(m\ge4\), the exponent of the radius-\((m-2)\) vertex is already defined, and its squared weight repeats \(p\) times. This argument holds after the entire old torus integration. It also applies after \(T_j e_R\). On the newform side \(a_{jp^h}(R)\equiv0\bmod p\) for \(h\ge1\), by \(a_p=0\) and the weight-two good Hecke recursion. Finally \(R\) is additive at \(2,3,5\): the minimal discriminant valuations are positive and less than twelve for the displayed equation at these primes, and its \(j=0\) is integral. Thus \(a_j(R)=0\) if \(j\) is divisible by any of the old primes. The old support just checked gives the same zero, since the \(d\)'s are coprime to \(30\). We have proved the full Fourier identity
\[
                  [q_0^{j p^2}]N_p=m_p\,a_j(R)\quad(j\ge1).          \tag{4}
\]
Both sides are cuspidal. In particular (4) identifies the *original* form at all old and study-prime multiples.

## From the two Cartier operations to one proper elliptic curve

Use the Kodaira–Spencer normalization \({\rm KS}((du/u)^2)=dq_0/q_0\) at the Tate cusp. Define \(\Omega_p={\rm KS}(N_p/H_a^{p+1})\); this has weight two before applying Kodaira–Spencer, since \(w-2=(p-1)(p+1)\). It is regular away from the supersingular points, with poles of order at most \(p+1\) there, since \(H_a\) has simple zeros at fine level. It has no poles at any cusp: the original forms are cuspidal, the tame Hecke and degeneracy maps preserve cusp forms, and \(H_a\) is a unit there. Its Fourier expansion at the chosen cusp is \(N_p\,dq_0/q_0\). In relative Cartier at that cusp \(q_0^{h-1}dq_0\) survives exactly if \(p\mid h\), in which case it becomes \(q_1^{h/p-1}dq_1\). Thus (4) proves (1) as an equality of meromorphic differentials on the connected curve by expansion at the cusp. In applying relative Cartier the same Fourier variable and level structure are carried to the twisted cusp, and external coefficients are unchanged. With absolute Cartier the coefficients on the right of (1) would instead have \(p^2\)-th roots. In particular *every* residue of \(\Omega_p\) is zero: relative Cartier carries a simple residue to the same scalar at the transported point, and (1) is holomorphic there.

Let \(b:X\to R\) be a fixed nonconstant modular parametrization, obtained by the natural degeneracies to the modular curve of the rational newform followed by its elliptic quotient and an isogeny to the displayed curve. Choose the standard degeneracy with pullback \(b^*\omega_R=c_f f_R\,dq_0/q_0\), where \(\omega_R=dx/(2y)\). Here \(c_f\) is a nonzero rational independent of \(p\). Restrict to primes prime to the degree \(d_b\), the numerator and denominator of \(c_f\), and the finitely many bad levels and models. The reduction gives the same finite map of degree \(d_b\). All formulas below may be read over the algebraic closure of the residue field, summing all geometric supersingular points of this fixed level.

For a local parameter \(t\) at a supersingular point \(x_0\) write \(\Omega_p=A_{x_0}t^{-p-1}dt+\cdots\). Then \(C\Omega_p\) has at worst a double pole, with coefficient \(A_{x_0}\) at \(t^{(p)}\), and has zero simple residue. It defines a proper de Rham class \(\beta\) on \(X^{(p)}\): subtract \(d(-A_{x_0}/t^{(p)})\) on the neighborhood of each such point and use these meromorphic primitives as the Čech transition data. They can be taken on Zariski neighborhoods by choosing local uniformizers. This construction uses only a double pole; it does not assert that arbitrary residue-free differentials of higher pole orders in characteristic \(p\) have proper classes. The map of this proper class to global differentials under the conjugate filtration is \(C^2\Omega_p\), since Cartier kills the exact changes on overlaps. Under Hodge projection to \(H^1(\mathcal O)\), the class is represented by the indicated principal parts with one common Čech sign.

Push \(\beta\) forward by \(b^{(p)}\) in proper de Rham cohomology and compare with the basis \(\omega_R^{(p)},(x\omega_R)^{(p)}\) on the target elliptic curve. That this is a basis follows also from the local calculation at the origin with \(t_R=-x/y\): \(\omega_R=(1+\cdots)dt_R\), \(x\omega_R=(t_R^{-2}+\cdots)dt_R\) with zero residue. Its primitive principal part is \(-1/t_R\); the Hodge class of \(x\omega_R\) pairs nontrivially with \(\omega_R\). Consequently the coefficient of \((x\omega_R)^{(p)}\) in the proper pushforward is exactly
\[
 S_p=\sum_{x_0\ {\rm ss}} A_{x_0}
      \left(\frac{(b^{(p)})^*\omega_R^{(p)}}{dt^{(p)}}\right)(x_0^{(p)}).
                                                                     \tag{5}
\]
This is Serre duality for the Hodge projections: in the numerator pair all primitive principal parts \(-A_{x_0}/t^{(p)}\) with the pullback differential, and in the denominator pair \(-1/t_R\) with \(\omega_R\). The two signs cancel. In particular this formula uses the actual differential of \(b\), even at ramification points, which can contribute zero. Pullback/trace adjunction here is that for the proper curve, so a flat fiber is not counted a second time. For the de Rham description by principal parts see [Poonen, *Algebraic de Rham cohomology of an elliptic curve*](https://math.mit.edu/~poonen/papers/deRham_for_curve.pdf).

The remaining, unspecified multiple of the holomorphic differential in this pushforward is killed by Cartier at the inert prime. Directly, with \(M=(p-1)/2,\ j_0=(p-2)/3,\ d=-45000\), one has
\[
        C(\omega_R)=0,\qquad C(x\omega_R)=K_p\omega_R^{(p)},\qquad
                    K_p=\binom M{j_0}d^{M-j_0}\ne0\bmod p .          \tag{6}
\]
Multiply the numerator of each differential by \((x^3+d)^M\), take out \(y^{-p}\), and read its coefficient of \(x^{p-1}\). The degrees are less than \(2p-1\). The same formula applies on the \(p\)-twist over this rational model. The finite separable trace of differentials commutes with relative Cartier (equivalently use the Cartier formula and trace in the function fields, or conjugate filtration functoriality). By (1), its proper pushforward after the second Cartier is \(d_b m_p\,\omega_R^{(p^2)}/c_f\). Equations (5) and (6) give
\[
                            m_p=(c_f/d_b)K_p S_p.                    \tag{7}
\]
Thus no holomorphic part omitted from the local primitive computation can affect the answer.

## Supersingular values without high theta derivatives

We make (5) intrinsic and remove high differentiation from its inputs. Let \(B_p=E_{p+1}/12\bmod p\), at level one and pulled up to the fine level. The Serre derivative \(\partial_k\) has \(q\)-expansion \(\vartheta-kE_2/12\), and \(E_{p+1}\equiv E_2\bmod p\). Thus \(\vartheta f=H_a\partial_k f+k B_pf\) by \(q\)-expansion. Applying this to \(H_a\), canceling the common \(H_a\), gives \(\partial_{p-1}H_a=B_p\). If \(\nu\) is a local frame of the Hodge bundle and \(t=H_a/\nu^{p-1}\) at a supersingular point, then \(t\) is a parameter and
\[
       dt=(B_p/\nu^{p+1})\,{\rm KS}(\nu^2)\quad\hbox{at that point}.
\]
The connection/frame term is multiplied by \(H_a=0\). In particular \(B_p\) has no zeros on this finite locus. For the theta and Kodaira–Spencer normalizations see [Katz, *A result on modular forms in characteristic p*](https://web.math.princeton.edu/~nmk/old/modformcharp.pdf) and [Katz, *p-adic properties of modular schemes and modular forms*](https://web.math.princeton.edu/~nmk/old/padicpropMFMS.pdf).

Write \(G_b\) for the weight-two section corresponding to \(b^*\omega_R\). At \(x_0\) above, \(A_{x_0}=(N_p/\nu^w)/(B_p/\nu^{p+1})\), and the second factor in (5) is the \(p\)-th power of \((G_b/\nu^2)/(B_p/\nu^{p+1})\). Hence
\[
     S_p=\sum_{x_0\ {\rm ss}}\frac{N_p G_b^{\,p}}{B_p^{p+1}}(x_0).
\]
Frobenius here raises the *geometric* value of \(G_b\) to the \(p\)-th power at the geometric point. It does not act on the external coefficients in \(N_p\).

One can evaluate \(N_p\) here using no theta derivatives. In (2) commute differentiation past the dilation: \(V_r\vartheta^h=r^{-h}\vartheta^h V_r\). On supersingular fibers \(\vartheta^{p-3}\) on a section of initial weight \(p+2\) multiplies it by \(B_p^{p-3}\prod_{j=0}^{p-4}(p+2+j(p+1))=B_p^{p-3}\); the constant is \((p-2)!=1\bmod p\). Thus \(F_p=B_p^{p-3}V_{0,p}\) on this locus, where \(V_{0,p}\) is the same complete finite old sum as (2), with each displayed modular factor replaced by
\[
      -k_p^2 r_a r_b\,
                    (V_{r_a}\bar P_{A,p})(V_{r_b}\bar P_{B,p}).
\]
Its weight is \(2p+4\). To transport this simplification through (3), observe that on the supersingular locus every prime-to-\(p\) isogeny \(\phi:E_x\to E_y\) of degree \(l\) on the Hecke correspondence satisfies \(\phi^*B_{p,y}=l B_{p,x}\). Indeed Hasse is natural under pullback of Hodge fibers. Differentiate that equality at a zero of Hasse, and use the Kodaira–Spencer transformation \({\rm KS}_y(\nu_y^2)=l^{-1}{\rm KS}_x((\phi^*\nu_y)^2)\) on the correspondence. The latter follows from Gauss–Manin and the scaling of the alternating polarization by \(l\), or from \(q_y^d=q_x^a\) and \(\phi^*(du_y/u_y)=a\,du_x/u_x\) on each Tate branch with \(l=ad\). This proves the asserted scale for \(B_p\) on *all* branches, including the old degeneracies. The integral Fourier normalization of \(T_d\) is \(1/d\) times the sum of the Hodge pullbacks by the orders-\(d\) subgroups with the transported level; similarly the standard \(U_\ell\) uses \(1/\ell\) times the allowed old subgroups. These factors are independent of weight. Every term in \(U_{12}T_d\) has degree \(12d\). Consequently
\[
 \boxed{\quad
 \begin{split}
    m_p&=\frac{c_f K_p}{d_b}
       \sum_{x_0\ {\rm ss}}\frac{V_p\,G_b^{\,p}}{B_p^4}(x_0),\\
    V_p&=\sum_d b_d(12d)^{-2}\,
                   U_{12}^{[2p+4]}T_d^{[2p+4]} V_{0,p}.
 \end{split}\quad}                                                   \tag{8}
\]
Indeed \((12d)^{p-3}=(12d)^{-2}\) in the residue field. The supersingular evaluation has weight zero: \(2p+4+2p-4(p+1)=0\). No fine-level orbit or old correspondence in (8) has been replaced by the value at a single marked point.

For sufficiently large indicated \(p\), nonvanishing of this complete scalar modulo \(p\) gives finiteness of both usual \(\Sha[p^\infty]\)'s by the original second-moment criterion. Formula (8) identifies exactly which finite-field pairing would prove this. It preserves both varying divided theta values and the projection; separate nonvanishing of any one of these inputs, or nonvanishing of the pre-Cartier modular numerator, does not certify nonvanishing of the sum.
