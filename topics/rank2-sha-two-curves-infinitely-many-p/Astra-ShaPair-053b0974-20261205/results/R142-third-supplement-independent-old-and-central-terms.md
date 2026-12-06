# Independent old and central terms at the next singular digit

Keep the R142 simultaneous ordinary study primes $p$, its fixed marked points $p_*,t_*=9p_*\in E_{137}[\delta]$, and the notation of the preceding mixed-division supplement. We now fix the split-Cartan action modulo $p^3$ as
$$
 C=\operatorname{diag}(1+pu,(1+pu)^{-1}),\qquad
         u\in(\mathbf Z/p^2)^\times .
$$
The determinant is one, $p^3\mid Q-1$, and $N_Q/p^2=-u^2\bmod p$. All logarithms $j_k$ for $k=1,2,3$ use one compatible choice of roots of unity. For each approximating prime the intermediate degree from the old ray is still prime to $p$.

## Fixed signed function and its term

On $E_1$, let $w=P_{137}/(U\circ[\delta])=A_{137}(X)/B_\delta$ and
$$
       G(V)=\prod_{s\in I} w(V+s)^{\chi(s)},\qquad
                         H=D\log G,\qquad I=E_1[\delta].
                                                                            \tag{1}
$$
The function is defined over the fixed field $K(I)$ with the chosen Legendre labelling; the term at zero has exponent zero. On the order-$137$ orbit, $w$ has a zero of order four at $O$ and has no zero or pole at the other points. Indeed $U\circ[\delta]$ does not vanish there, and the original $P_{137}$ has degree $137$. If it vanished at one of the $136$ nonzero points, it would vanish at every one by the transitivity of the CM Galois action on $I^\times$ and the rational zero divisor. Transitivity also follows from the primary Gaussian ray sequence, which imposes any nonzero scalar modulo $\delta$ independently of the dyadic normalization. This would exceed the degree together with the zero at $O$. In particular $G$ has order $4\chi(-s)$ at each $s\in I^\times$. Hence $H$ has a simple pole there and is nonconstant. The fixed functions, the rational differential and the whole marked divisor spread over the integers of $K(I)$ away from a fixed finite set. Outside this set the indicated orders are preserved, and the degrees of $G$ and $H$ are their characteristic-zero degrees. At every study prime used here the old points, the coefficients and the invariant differential reduce over $\mathbf F_p$.

For $A,B$ on the complementary nonzero study axes, define $Z=\iota(X_0-Y_0+A-B)$ as in the preceding supplement, and retain the odd lift to the R85 double frame. Write $\beta=\delta p$, $n=137p^2$. At a point $V=Z+s$ outside the zero and pole sets define the normalized actual signed fourth coefficient
$$
 J_\beta^P(V)=
 \frac{D^4\!\left(P_{137}(\beta z)/P_{137}(z)^n\right)(V)}
      {\beta^4 P_{137}^{(4)}(0)}
  =\frac{B_\beta(V)^{137}}{A_{137}(X(V))^n}.
$$
The undifferentiated numerator has order four because $\beta V=O$. The equality follows by factoring out $U^{137}$ and using $U(0)=1$. Such geometric $V$ have nonzero $p$-primary component, so for all sufficiently large $p$ none is a pole or a zero of any of the fixed required functions: only finitely many torsion points belong to each fixed divisor in characteristic zero. The division commutation $B_\beta(Z+s)=B_p(\delta Z) B_\delta(Z+s)^{p^2}$ therefore gives the exact, simultaneous old projection
$$
       \prod_{s\in I}J_\beta^P(Z+s)^{\chi(s)}=G(Z)^{-137p^2}.
                                                                            \tag{2}
$$
This includes both original factors $A_{137}$ and $B_\delta$. The contribution in the $p^3$ logarithm, divided by $p^2$, is $-137\,j_1(G(Z))$.

## The first tame unit coefficient

In the chosen study completion select $A$ on the connected line and $B$ on the étale line. The reduction of $X_0-Y_0$ has bounded order, lies in $I$, and can take only finitely many values as $p$ varies. Denote its image under $\iota$ by $z_0$. After adjoining all unramified elements and completing, the connected part of this ordinary CM group is the multiplicative formal group with its unit tangent, and its étale part is constant; one may use the ordinary Igusa isomorphism of R43. The height-one multiplicative identification over the completed maximal unramified ring is also stated and used in Coates–Li, §5, (5.7), [Proc. London Math. Soc. 121 (2020), published text](https://api.repository.cam.ac.uk/server/api/core/bitstreams/f04f256e-595e-4e01-8a4d-6565bc568f65/content). Only this height-one formal-group statement is used here; none of that paper's analytic nonvanishing statements is invoked. Write $\ell=\zeta_p-1$ and normalize $v(\ell)=1$ after passing to the tame extension by $\mu_p$. The tangent of $\iota A$ has first coefficient $\ell c$ with $0\ne c\in\overline{\mathbf F}_p$ in the invariant coordinate. For $b=\operatorname{red}(-\iota B)$ off the fixed bad locus, the quotient at the two allowed nonzero connected coordinates is
$$
    \frac{G(Z_0+2\iota A-\iota B)}{G(Z_0+\iota A-\iota B)}
       =1+\ell\,cH(z_0+b)\pmod{\ell^2},
        \qquad Z_0=\iota(X_0-Y_0).                                         \tag{3}
$$
This is the ordinary first differential of the fixed rational function at a unit. The number of exceptional $b$ in the order-$p$ étale line is bounded by the fixed divisor degrees.

For all study primes outside a subset of relative density zero, some allowed $b$ has $cH(z_0+b)\notin\mathbf F_p$. Here is an elementary uniform estimate. Put $h(z)=H(z_0+z)$ and bound its degree by a fixed $d$. On the geometric étale $p$-torsion Frobenius acts by $a_p=\operatorname{tr}(\mathrm{Fr}_p)$ modulo $p$ by the elliptic characteristic polynomial. If every allowed coefficient in (3) were in $\mathbf F_p$, then
$$
                 h([a_p]b)=c^{1-p}h(b)
$$
at all but $O(d+\deg G)$ points of that line, since $h$ is defined over $\mathbf F_p$. Let $\mathfrak p_{\rm et}$ be its annihilator as a Gaussian module. The lattice of pairs of Gaussian integers $(x,y)$ satisfying $x\equiv a_p y\bmod\mathfrak p_{\rm et}$ has real rank four and index $p$. Minkowski's theorem in a four-dimensional box gives a nonzero pair with $|x|,|y|\ll p^{1/4}$. Thus $\mathrm N x,\mathrm N y\ll\sqrt p$, both coordinates are nonzero, and they are units at the two study primes for large $p$. Divide their common Gaussian factor. Both multipliers act bijectively on the étale line, so that
$$
                    h([x]z)=c^{1-p}h([y]z)
$$
there apart from the same fixed number of exceptions. The degree of the difference is at most $d(\mathrm N x+\mathrm N y)<p-O(d+\deg G)$ for large $p$, hence the identity holds as rational functions. Translating by $\ker[x]$ and by $\ker[y]$ shows that both kernels stabilize $h$: the complementary map is a bijection on the relevant kernel by coprimality. These maps are separable and the translation stabilizer of a nonconstant degree-$d$ map has order at most $d$. This forces $\mathrm N x,\mathrm N y\le d$.

Thus for an exceptional study prime, its trace $a_p$ satisfies $p\mid\mathrm N(a_p y-x)$ for some pair in a fixed finite list. Up to $X$, there are $O(\sqrt X)$ possible integral traces. Each nonzero norm on the list is $O_d(X)$ with $O_d(\log X)$ rational prime divisors. A vanishing norm fixes the trace, and a primary Gaussian prime with this trace has fixed real part; there are $O(\sqrt X)$ possibilities for its imaginary part. In total there are $O_d(\sqrt X\log X)$ exceptional rational primes. The positive-density R142 classes retain positive density. No estimate for Gaussian primes in shrinking sectors is needed.

## Independent values on the actual Frobenius conditions

We spell out why the non-cyclotomic coefficient in (3) survives the previous Kummer conditions. Work first over $L=K(E[\delta],E[p],\sqrt2,\sqrt{137})$, with $\mu_p\subset L$, and let $L_{\rm loc}=\widehat{\mathbf Q_p^{\rm nr}}(\zeta_p)$. Use the chosen study embedding into this local extension. The elementary Kummer characters imposed by the full Cartan to level $p^3$, by its determinant, and by the first division translations of $P$ and $T$ have, over the local base, Kummer classes in the span of $\zeta_p$ and units in $1+p\mathcal O_{\widehat{\mathbf Q_p^{\rm nr}}}$. In detail, the ordinary formal multiplicative identification over the completed unramified ring identifies the connected $p^3$-torsion field with the cyclotomic tower, while all the étale torsion is unramified by the CM splitting. Each of $P,T$ has prime-to-$p$ reduction because $p\nmid\#E(\mathbf F_p)$. Its unique lifted prime-to-$p$ torsion piece has an unramified $p$-division, and its remaining formal piece has multiplicative coordinate in $1+p\mathcal O_{\widehat{\mathbf Q_p^{\rm nr}}}$. Adjoining these two $p$-th roots and $\mu_{p^3}$ accounts for this local compositum. Its exponent-$p$ characters come from the two radicals and from the unique degree-$p$ subextension of the cyclotomic tower: if the two radical fields meet the cyclic $p^2$ tower in its degree-$p$ line, the same assertion follows by dividing out that joint line, since the additional local radicals here have trivial first tame coefficient whereas $\zeta_p$ does not. Equivalently the two are disjoint from the cyclic tower over this base. Fixed unramified old and synchronized rays introduce no further ramification.

A principal unit with coefficient outside $\mathbf F_p$ modulo $\ell^2$ is outside this span in $L_{\rm loc}^\times/L_{\rm loc}^{\times p}$. Indeed the higher units above have zero first coefficient, $\zeta_p$ spans the prime-field line and a $p$-th power with residue $1$ has zero linear coefficient. By (3) the ratio of the two displayed $G$-values therefore supplies a new character even over the fixed global base $L$. At least one of $A,2A$, with this same $B$, has its own Kummer character independent of the imposed field. For that choice Chebotarev permits $j_1(G(Z))$ to take any value on the family (1) of the preceding supplement, with the strengthened determinant-one Cartan fixed modulo $p^3$. The two original Kummer translations still give exactly this chosen $A,B$; the nonzero complementary-axis contraction at depth $p^2$ survives. An extra normal extension of degree prime to $p$ for the old ray does not consume this new elementary character.

The marked scalar at this precision must be retained. Keep the actual intermediate $e=(\bar\pi_Q-1)/(2\delta p)$ and the global leading scalar $L(e)$ of $\operatorname{Nm}_{[e]}h$ in the preceding notation. The same norm tower gives the exact third-digit accounting
$$
             j_3(C_Q)=137p^2 j_1(L(e))+j_3(D_{A,B})\quad\bmod p^3,          \tag{4}
$$
and the original cofactor supplies $8 j_3(C_Q)=N_Q z+r\operatorname{adj}(1-C)s$. Once a Frobenius class producing the desired $j_1(G(Z))$ is chosen, vary it by a commutator over $K(E[p^3])$ giving a primitive central translation $\Delta z$ in the original marked division torsor. The full-translation and centre theorem of R112 and the 6f31 full-depth proof supplies this commutator, keeping the entire two Kummer translation columns unchanged. It can be taken over the fixed old fields and the synchronized prime-to-$p$ rays; raising to their prime-to-$p$ degree if necessary retains a generator. Both $G(Z)$ and $D_{A,B}$ belong to the fixed torsion ground field with the marked old points. After adjoining $\mu_{p^3}$ their respective radical extensions are abelian over that field, so such a commutator fixes $j_1(G(Z))$ and $j_3(D_{A,B})$. At the corresponding new primes (4) consequently gives
$$
          \Delta j_1(L(e))=-\frac{u^2}{8\cdot137}\,\Delta z\quad\bmod p .
                                                                            \tag{5}
$$
In particular $j_1(G(Z))$ and $j_1(L(e))$ admit all pairs of values on the specified marked families.

## The actual single angular moment on these fibres

Private 957 R363, canonical proof `c6213d7e822947aaef58aa9cfe0d02ca891a5c02`, now proves for these same singular Cartans and all eligible depths that $j_k(\mathcal B_{Q,\Im})=c_p s_Q j_k(Z_Q)$, with the same integral scalar as on the nonsingular fibres. Use the R138 orientation and the common study embedding $i\mapsto i_p$. In this orientation $\bar\pi_Q=1+pu$ and $\pi_Q=(1+pu)^{-1}\bmod p^3$, so $(\pi_Q-1)/\pi_Q=-pu\bmod p^3$. The exact convolution and the zero real moment in the previous supplement give
$$
 j_3(\mathcal B_{Q,\Im})
 =-s_Q\,pu\,M_{Q,j_2}/(4i_p)\pmod {p^3}.
$$
Any integral lift of $j_2$ in $M_{Q,j_2}=\sum_{t\in E_1[\pi_Q]^\times}j_2(t)P_{137,\mathrm{ar}}(t)$ gives the same residue modulo $p^2$. The old sign $s_Q$ is exactly the old factor of R363 at this marking and cancels. Since $Z_Q=C_Q^8$ and $p\mid j_3(D_{A,B})$ by the earlier mixed-division identity, (4) becomes the actual original reading
$$
 M_{Q,j_2}
  =-\frac{32 i_p c_p}{u}
     \left(137p\,j_1(L(e))+\frac{j_3(D_{A,B})}{p}\right)
        \pmod {p^2}.                                                       \tag{6}
$$
The division by $p$ on the right takes an element of $p(\mathbf Z/p^3)$ into $\mathbf Z/p^2$. Reducing (6) modulo $p$ gives $M_{Q,j_1}=32i_p c_p\,j_1(E_{A,B})/u$, in the degree-$p$ root convention of the previous supplement. In each central variation above the field of $D_{A,B}^{1/p^3}$ is fixed and the complete Cartan and the actual Kummer rows and columns retain the stated values. By (5),
$$
           \Delta M_{Q,j_2}=4i_p u\,c_p\,p\,\Delta z\pmod {p^2}.           \tag{7}
$$
These are evaluations of the true additive $j$-weighted unary source. The independent values of $j_1(G(Z))$ and $j_1(L(e))$ do not determine $c_p$. On this family a central difference with $\Delta z$ a unit has a nonzero second digit in (7) exactly when $c_p$ is a unit. Vanishing of all such second digits also allows a nonzero $p$-divisible $c_p$.
