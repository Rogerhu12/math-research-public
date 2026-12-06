# An integral second-derivative row on the primitive CM division orbit and nonzero Gaussian correlations

**Status.** Proved intermediate original-row and nonvanishing statements. The usual Tate–Shafarevich group and all old ray data are retained. The final size estimate does not prove the required horizontal supply.

Fix \(d=137,219,\ E=E_d:y^2=x^3-d^2x,\ K_0=\mathbf Q(i)\), its original invariant differential \(\omega_E=dx/(2y)\), invariant derivative \(\partial\), and \(\tau=-x/y\). Let \(f\) be the complete original odd Robert unit (full ray-kernel norm, twelfth power, original positive integral smoother \(v>1\) with \(v\equiv1\bmod f_d\), conductor generator \(f_d\)). The differential \(d\log f\) is over \(K_0\). Write \(b_2=\partial^2\log f\). Its poles are of order at most two at the actual old divisor \(\sum e_Q[Q]\); in particular
\[
                         b_2(P)=-\sum_Q e_Q x(P-Q).
\]
The formula follows by differentiating the sigma product for the divisor twice (\(\sum e_Q=0\)). It is odd. We work at sufficiently large good inert \(p=4n+3,\ q=p^2,\ m=q-1\), with \(K=(K_0)_p\), \(\mathcal O=\mathbf Z_{p^2}\). Let \(D_d=\dim_{\mathbf F_p}{\rm Sel}_p(E/\mathbf Q)\). Write \(T=T_1\) for the original primitive point, \(t\) for its strict \(-pT+T^q\) Lubin–Tate coordinate, \(t^m=p\), \(T_a=[a]T\) for \(a\in G=(\mathbf Z[i]/p)^\times\), and \(\omega(a)\) for the corresponding Teichmüller lift. The field projector used throughout is \(e_r g=m^{-1}\sum_{a\in G}\omega(a)^{-r}g(T_a)\). Thus \(e_r g\) has \(G\)-character \(\omega^r\).

## A second usual row from a rational function of fixed pole order

For any integral Coleman unit \(u\) on the original local disc set
\[
                  X_2(u)=t^{-(m-1)}e_{-1}(\partial^2\log u).
                                                                    \tag{1}
\]
Here \(\partial^2\log u\) is evaluated on the first division orbit. The formal differential \(\partial\log u\) and its invariant derivative are integral. Projecting their Taylor series in the strict coordinate proves (1) integral. Write \(h_k(u)=[z^{k-1}]\partial\log u(\exp_E z)\) in the true flat coordinate. Since its strict logarithm is \(z=t+O(t^q)\), the residual coefficient in (1) is exactly \((q-1)h_q(u)\bmod p\): it is the coefficient of \(t^{q-2}\), and all subsequent terms in the same character carry a factor \(t^m=p\).

For a physical Gaussian unit \(\alpha\) acting by precomposition of the Coleman series by \([\alpha]\), (1) transforms by \(\alpha^2\omega(\alpha)^{-1}\). Conjugate its scalar value by the unramified involution (fixing \(t\)) before extending linearly from raw units. The resulting operator on the scalar-extended module has residual character \(\omega^p\) and sends the branch maximal ideal \((p,\alpha-1:\alpha\in1+p\mathcal O)\) to \(p\mathcal O\). The pure-row congruence on every raw local column gives \(\sigma h_q(u)\equiv h_p(u)\pmod p\). This is the Euler-product congruence and strict coordinate comparison in [the seven-value theorem](R102-seven-complete-pure-critical-values-for-the-second-integral-coordinate.md). In particular (1), after conjugation, has precisely the same residual kernel as the true finite row. One may also see the last congruence directly: if \(a_k=[t^{k-1}]d\log u/dt\), the Euler product \(u=u(0)\prod_{i\ge1}(1-b_it^i)\) gives \(a_q\equiv\sigma a_p\bmod p^2\), and \(a_q=h_q+q\lambda h_1,\ a_p=h_p,\ v(\lambda)=-1\).

Apply the published original maximal-minor expansion on this \(\omega^p\) branch to the complete Robert unit. For \(G_0=D_d\) or \(D_d+1\), its coefficients are in the \((G_0-1)\)-st power of that maximal ideal. In the case \(G_0=D_d\) every actual column is killed modulo \(p\) by the true finite row. The previous paragraph supplies the extra digit on every column in this case. It follows that
\[
                              v_p X_2(f)\ \ge D_d.                     \tag{2}
\]
This uses the same original minor and usual local conditions as [the integral mixed row](R102-supplement-the-integral-mixed-coleman-row-and-critical-carry.md). In particular \(v_pX_2(f)\le3\) suffices for \(\Sha(E_d/\mathbf Q)[p^\infty]=0\), by the original rank-two Kummer exact sequence and the registered parity of \(D_d\).

## The two complementary unit coefficients of the same fixed \(\tau\)

First, \(e_1\tau=t u_1,\ u_1\in\mathcal O^\times\), by strictness and integrality. There is also
\[
                            e_{-p}\tau=p\,t^{-p}u_{-p},
                 \qquad u_{-p}\in\mathcal O^\times .                 \tag{3}
\]
To check its unit coefficient it is enough to use \(E_1\): the fixed unramified twist rescales the flat coefficient of degree \(m-p<q\) by a unit. In fact \(d\log((x-d)/(x+d))=-4d\,\tau\,\omega_E\) on \(E_d\). For \(d=1\) put \(\eta=-4\tau\omega_E\) and \(w=x^{-1/2}\sim z\) at \(O\); \(y=-w^{-3}\sqrt{1-w^4}\), \(z=\int_0^w(1-u^4)^{-1/2}du\), and \(\eta=-4w\,dw/(1-w^4)\). The absolute Cartier operator fixes \(\eta\). In the strict coordinate the invariant differential reduces to \(dt\): its strict logarithmic derivative is integral, equals 1 through degree \(q-2\), and this suffices through the indices used here. More explicitly, both coefficients of \(\eta\), of degree \(q-1-p=p(p-1)-1\) and of degree \(p-2\), coincide with those of \(-4\tau\) times \(dt\) in that prefix. Cartier therefore identifies the first with the \(p\)-th power of the second. The second is the residue of \(z^{1-p}\eta\); in the required range \(z(w)^p=w^p+O(w^{5p})\bmod p\). Consequently it is
\[
       -4\sum_{a=0}^{n}\frac{C_a}{4a+1},\qquad C_a=4^{-a}\binom{2a}{a}.
\]
Modulo \(p\), \(C_a=(-1)^a\binom{2n+1}{a}\). Pairing \(a,2n+1-a\) in the full sum gives two identical summands. By the elementary partial-fraction identity for \(\sum(-1)^a\binom Na/(x+a)\), twice this short sum (before multiplication by \(-4\)) is \((2n+1)!\,4^{2n+1}/\prod_{a=0}^{2n+1}(4a+1)\), a unit. The remaining terms of the tame evaluation have an additional factor \(p\). This proves (3). Only the first dual \(u_1\) is needed for the trace identity (4) below.

## The primitive Fourier component in characteristic zero

For \(a\in G\) put \(C(a)=\sum_{c\in G}\tau(T_c)b_2(T_{ac})\). The sum belongs to \(K_0\), as the full set of divisions and the Gaussian endomorphism defining \([a]\) are defined over \(K_0\). Write \(\chi=\omega\), with its values regarded as algebraic roots of unity at the chosen prime. The exact Fourier identity is
\[
             \sum_{a\in G}\chi(a) C(a)
               =m^2(e_1\tau)(e_{-1} b_2)=m^2p\,u_1 X_2(f).            \tag{4}
\]
In particular the first factor is nonzero. We verify the second is nonzero in characteristic zero, with the old numerator and \(p\)-Euler condition specified.

Use any complex embedding of the algebraic torsion and the roots of unity. In the complex lattice \(\Omega_d^+\mathbf Z[i]\), \(T\) has the form \(\Omega_d^+ c_0/p\) with \(p\nmid c_0\), contributing a nonzero \(\chi(c_0)^{-1}\). Write \(\psi=\psi_d\) and \(F=f_d\) in this paragraph. As in the original ray calculation of the integral mixed row, the positive half of the old packet consists of \(Q=\Omega_d^+h/F\), \(h\in H\), where \(H\) is the set of residues modulo \(F\) of the normalized generators \(\psi(\mathfrak b)\) for ideals prime to \(F\). There is exactly one generator with residue in \(H\) per such ideal. Indeed \(\alpha/\psi((\alpha))\in\mu_4\) factors through the old residue units, is the identity on \(\mu_4\), and has kernel \(H\). The other half is the negative packet. The odd quotient doubles the positive \(\wp\) sum, since \(\chi(-1)=-1\) and \(\wp\) is even. The twelfth power is retained. The second derivative of a translated smoothed theta contributes \(-v^2\wp(P+Q)+v^2\wp(vP+vQ)\), up to a constant annihilated by \(\chi\). Since \(vQ=Q\), this gives the multiplier \(-v^2(1-\chi(v)^{-1})\), nonzero for \(p\nmid v(v-1)\) by primitivity of \(\chi\). The signs and factor 24 here correspond to positive packet minus negative; reversing the original quotient reverses the entire row.

For a positive-packet term, the scaled lattice numerator \(z=\ell pF+ph+F a c_0\) ranges precisely over \(z\bmod F\in pH,\ z\bmod p\ne0\); its weight is \(\chi((Fc_0)^{-1}z)\). Thus \(z=\kappa\psi(\mathfrak b)\) exactly once, where \(\kappa=p/\psi((p))\) is a fixed Gaussian unit at this prime and \((\mathfrak b,pF)=1\). Besides the foregoing \(-24v^2(1-\chi(v)^{-1})\), this gives the nonzero factor \((pF/\Omega_d^+)^2\chi(\kappa/(Fc_0))\kappa^{-2}\) times
\[
   L^{(pF)}(\eta,1),\qquad
   \eta(\mathfrak b)=\chi(\psi(\mathfrak b)\bmod p)
                  \frac{\overline{\psi(\mathfrak b)}^{\,2}}{N\mathfrak b}.
                                                                    \tag{5}
\]
The omitted places in this notation are precisely the old and new omitted places in the lattice enumeration. A good Euler factor of the primitive unitary character removed at an imprimitive old place has nonzero multiplier \(1-\eta(\mathfrak l)/N\mathfrak l\). The new character is nontrivial on the full \(p\)-unit group. The \(\wp\)-summation at weight two agrees with the Abel limit from \(s>1\): after subtraction of the common unshifted kernel each translated difference is \(O_{p,d}((1+|\ell|)^{-3})\), uniformly as the extra real exponent decreases to zero. The common terms cancel upon character summation.

Here is a direct nonvanishing proof avoiding any central-value hypothesis. On each of the finitely many residue classes defining \(\eta\), its archimedean dependence is \(e^{-2i\theta}\); for \(\eta^2\) it is \(e^{-4i\theta}\). Counting by lattice tiles in a disc of radius \(R\) gives angular sum \(O_{p,d}(1+R)\) on each class: the boundary uses \(O_{p,d}(1+R)\) tiles, the integral of the phase on the full disc is zero, and the integral of the gradient bound \(O(1/r)\) is \(O(R)\). Thus both incomplete \(L\)-series extend holomorphically to \({\rm Re}\,s>1/2\) by partial summation. The incomplete Dedekind zeta function has a simple pole at one. For real \(s>1\), its third power times \(|L^{(pF)}(\eta,s)|^4|L^{(pF)}(\eta^2,s)|\) is at least one, by logging the Euler products and using \(3+4\cos v+\cos(2v)\ge0\) for every prime power. A zero of (5) would make this product tend to zero. This proves nonvanishing of (4).

## Fixed-field integers, their nonvanishing and their size

There is a fixed positive integer \(B_d\), independent of \(p,a\), with \(B_d C(a)\in\mathbf Z[i]\). To check this simultaneously at every finite place, pass to one fixed field of everywhere potentially good reduction made good (the CM curve acquires good reduction at its finitely many bad places after a fixed finite extension). The horizontal poles of the fixed functions \(\tau,b_2\) have bounded torsion orders. On a smooth proper model a fixed multiplier clears all vertical poles, leaving integral values wherever the section avoids the horizontal poles. At a place of residue characteristic different from \(p\), a point of order \(p\) still has order \(p\), whereas the reductions of all those poles have order dividing a fixed integer. At \(p\) every \(T_c\) reduces to \(O\), where both functions are regular and \(\tau\) vanishes. Therefore \(B_d C(a)\) belongs to the maximal ideal above \(p\). As \(K_0/\mathbf Q\) is unramified there, the integers
\[
                         H(a)= B_d C(a)/p\in\mathbf Z[i]                \tag{6}
\]
are defined for all sufficiently large eligible \(p\). There is no varying conductor-dependent normalization denominator in (6). Alternatively, the direct [Gaussian Euclidean reciprocity formula](R104-gaussian-euclidean-reciprocity-for-the-original-torsion-trace.md), equations (5)–(6), expresses the whole table C(a)/p on one fixed old algebraic alphabet with Gaussian integer coefficients over a fixed denominator. It proves the same assertion without choosing any new division field.

For each \(a\), choose a Gaussian representative \(w(a)\equiv\chi(a)\bmod p^4\) by centering its two integer coordinates. For \(s\in G\) form the actual Gaussian integers
\[
                            Z_s=\sum_{a\in G}w(a)H(sa).                 \tag{7}
\]
Their congruence modulo \(p^4\) is \(\chi(s)^{-1}m^2 B_d u_1 X_2(f)\), by (4). Thus \(D_d\ge4\) forces \(p^4\mid Z_s\) for *every* \(s\). Conversely any \(Z_s\not\equiv0\bmod p^4\) proves the vanishing in (2). At least one \(Z_s\ne0\) in characteristic zero: its \(\chi\)-Fourier sum over \(s\) is \((\sum_a w(a)\chi(a)^{-1})(\sum_b\chi(b)H(b))\), whose first factor is \(m\bmod p\) and whose second is nonzero by (4)–(5).

On each complex lattice the primitive \(p\)-grid has distance \(\gg_d p^{-1}\) from each fixed old pole; this follows from its fixed torsion order coprime to \(p\). The number of points within distance \(r\) from such a pole is \(O_d((1+pr)^2)\). Consequently \(\sum_{T\ne O}|\tau(T)|\ll_d p^2\) and \(\sum_{T\ne O}|b_2(T)|\ll_d p^2\log p\). Summing over *all* ratios decouples the two factors, so
\[
 \sum_{a\in G}|H(a)|\ll_d p^3\log p,\qquad
           \max_{s\in G}|Z_s|\ll_d p^7\log p.                         \tag{8}
\]
The same bound holds for the conjugate embedding. At a nonzero \(Z_s\), one of its real and imaginary coordinates is a nonzero rational integer satisfying (8), and under \(D_d\ge4\) it is divisible by \(p^4\). The raw normalization \(m^2\) has already been kept in (4) and (7). Characteristic-zero nonvanishing and (8) leave three powers of \(p\) and a logarithm between the upper bound and the required divisibility.

For clarity, the analogous rows \(t^{-(q-h)}e_{1-h}\partial^h\log f(T)\) for \(2\le h\le p\) have residual \((q-1)_{h-1}h_q\), a unit multiple of the same first coefficient, and the same minor argument applies after conjugation. To accuracy \(p^4\) their underlying native coefficient indices are still among \(q+j m,\ 0\le j\le3\), together with the original vanishing first coefficient. Indeed \(\partial=L'(t)^{-1}d/dt\) with the first factor integral and supported in powers of \(t^m\). Applying the first derivative to the logarithm already gives integral coefficients. These many derivative orders do not furnish as many independent original digits.
