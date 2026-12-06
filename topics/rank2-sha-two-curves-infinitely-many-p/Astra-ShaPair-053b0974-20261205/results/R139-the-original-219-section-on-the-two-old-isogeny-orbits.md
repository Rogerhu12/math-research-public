# R139. The original 219 section on the two old 73-isogeny orbits

Put $K=\mathbf Q(i)$, $E:y^2=x^3-x$ with $\omega=dx/(2y)=dz$, $\delta=3-8i$, $I=E[\delta]$. Set $X=1/x^2$, $P_3=U((1+i)z)U(z)=\sigma(2z)/(2\sigma(z))$, and use the actual sign and scale of R43: $P=P_{219}$ has $P^{(4)}(0)=-23040$. Fix a generator $S$ of the order-73 group $I$, put $\chi(aS)=(a\mid73)$ for $a\ne0$ and $\chi(0)=0$, and write $\Theta f(z)=\sum_{s\in I}\chi(s)f(z+s)$. On the period-$\Omega$ curve set
$$
 B_0=P_3(\delta z),\quad C_0=P_3(\bar\delta z),\quad R=C_0/B_0 .
$$
With the paired choice of sign fixed by the original fourth derivative,
$$
 \frac{P}{B_0}=\kappa\Theta R,\qquad
 \kappa=\frac{-23040}{(\Theta D^4R)(0)},\quad
 \kappa^2=-4/\delta,\quad
 (\Theta R^2)(0)=0,\quad \kappa(\Theta R^3)(0)=-3.                 \tag{1}
$$
Passing to R87's doubled analytic frame means pulling back by $[2]$, an isomorphism on the old odd kernel. One may transport $S$ as well. Any change of $S$ by a nonsquare negates both $\Theta$ and $\kappa$.

## The degree-three multiplicity and the true ternary mark

The even degree-219 lines of $B_0,C_0,P$ have the same marked multiplier. Indeed R43 gives for $P$ the $U^{219}$ multiplier times $(-1)^{u+v}$ at the Gaussian period $u+iv$; $P_3$ has the $U^3$ multiplier with the same extra characteristic, and both multipliers transported by $\delta,\bar\delta\equiv1\bmod 2$ have the prescribed Gaussian exponential of degree 219. The divisor of $P_3$ consists of the three nonzero two-torsion marks, each once. Hence the translated zero divisor of $B_0$ is precisely the sum of their three $I$-cosets.

The geometric Weyl lift on $I$ is $\mathcal T_s f=B_0(z)f(z+s)/B_0(z+s)$. The multiplier is holomorphic and nonvanishing by the stated divisor, the operators obey the addition law, and reflection $z\mapsto-z$ sends the lift of $s$ to that of $-s$. These facts and its odd order specify the canonical Weyl lift: a competing scalar character has both square and 73rd power one. The dual subgroup $E[\bar\delta]$ similarly fixes $C_0$. Their commutator is a nondegenerate pairing: at 73 the polarizing degree has exactly valuation one, and the two Gaussian axes in $E[73]$ are complementary. The 73-Heisenberg factor is the dimension-73 finite Schrödinger representation, with multiplicity three in the 219-dimensional full space. The source $C_0$ has the invariant vector for the dual subgroup in that factor. Acting with $\sum_s\chi(s)\mathcal T_s$ gives the nonzero split Legendre vector. In the opposite polarization the finite Fourier transform of the quadratic vector gives the same line.

It remains to fix the multiplicity, since the 73 factor alone selects three copies. Normalize finite reflection in the Schrödinger factor by $f(a)\mapsto f(-a)$, so that both invariant vectors and the Legendre vector have sign $+$. Its commuting multiplicity space, with reflection, identifies with the $I$-invariant subspace of the sections. This subspace is exactly the pullback by $[\delta]$ of the full degree-three space with the original $P_3$ characteristic: the pullbacks are invariant for the displayed geometric lifts, inject, and already have dimension three. Reflection commutes with this identification. Its even part is one-dimensional. An even section with these multipliers vanishes at the three nonzero two-torsion points by the half-period signs, and the degree is three; $P_3$ generates the line. R43 equation (3) gives the very split Legendre vector of $P$ at 73 and its independent rotation proves evenness. Hence $P$ and $\sum_s\chi(s)\mathcal T_s C_0$ belong to the same one-dimensional subspace. This argument retains the original four-term 3-neighbor projection. In the finite model its true factor is the odd ternary line $\delta_1-\delta_{-1}$ paired with the odd dyadic half-characteristic (R67 and the R134 old-factor supplement); $\delta\equiv i\bmod3$ preserves that line under Fourier rotation. Equality uses the actual even global section produced by this packet. At the origin $B_0(0)=1$. The fourth derivative of $P/B_0$ is thus $-23040$.

## Rational arithmetic in the two old orbits

Write $D(X)=U(\delta z)/U(z)^{73}$, $D(0)=1$. Its only denominator before passage to $X$ is the original $U$, and its divisor and invariance under $i$ give a polynomial of degree 18. The origin-normalized conjugate polynomial corresponds to $\bar\delta$. Since $X((1+i)z)=-4X/(1-X)^2$, define
$$
 B=D(X)(1-X)^{36}D\bigl(-4X/(1-X)^2\bigr),\qquad C=\bar B .
$$
Using $P_3=U^3t$ with $t^2=1-X$ gives
$$
 R=C/B,\qquad P/B_0=A_{219}(X)/B .
$$
In particular the calculation uses the full degree-54 polynomial of R43. The divisor of $D$ lies over $T_0+I^\times$, $T_0=(0,0)$; more explicitly its zeros on $E$ are exactly those 72 points. The translation by $T_0$ sends $X$ to $1/X$. Thus $\mathscr A=K[X]/(X^{18}D(1/X))$ represents the 18 unshifted $I^\times/\mu_4$ coordinates. No $B$-denominator vanishes there.

The companion script computes $D$ by the first 73 Hurwitz coefficients from $r=1/\wp,\ r''=2-6r^2,\ (\log U)''=r,\ X=r^2$. The operator $[2]^*$ in $\mathscr A$ is substitution of $16X(1-X)^2/(1+X)^4$; 2 has order 9 modulo 73 and generates the squares modulo $\mu_4$. The sum over the chosen orbit minus its companion, multiplied by four, is the signed sum. The conjugate of an orbit sum $v$ is computed as $\mathrm{Tr}_{\mathscr A/K}(v)/9-v$. These expressions depend only on the two sets of nine roots: the regular trace sums over all roots and the classes of the two cosets are permuted by the Gaussian CM action. With $D_z=d/dz$ the exact outputs are
$$
 (\Theta D_z^4R(0))^2=-\delta\,23040^2/4,\quad
 (\Theta R)(0)=(\Theta R^2)(0)=0,\quad
 -23040(\Theta R^3)(0)=-3(\Theta D_z^4R)(0).
$$
Each nine-point orbit product of $R$ equals $1/512$, and the unweighted sum on all of $I$, including 0, is $-\delta$. These establish (1) including the sign convention. The full translate trace $\sum_{s\in I}R(z+s)$ descends by $[\delta]$ to an even function with possible simple poles only at the three nonzero two-torsion points. Each such pole is ruled out by evenness, so the trace is constant. Additive quadratic convolution $\Theta^2=73-\sum_{s\in I}[s]^*$ now gives $\Theta(P/B_0)=\kappa(73R+\delta)$.

## A fixed elliptic unit with the actual residue coefficients

There is an exact expression of the original differential through translates of a single old rational function. With the same choice of $S,\chi$ define
$$
 L(Z)=\prod_{s\in I^\times/\mu_4}\bigl(1-X(Z)/X(s)\bigr)^{\chi(s)} .
$$
Then $L(O)=1$, $\operatorname{div}L=\sum_{s\in I^\times}\chi(s)[s]$, and the automorphism of the old division field acting on $I$ by $a$ sends $L$ to $L^{\chi(a)}$. Each of the two orbit polynomials has degree nine. For $A$ in the polar divisor of $R$ put
$$
 r_A=\operatorname{Res}_{A}(R\,\omega)
       =\frac{C(X(A))}{B'(X(A))D_zX(A)} .
$$
The poles are the distinct points $T+s$, for nonzero $T\in E[2]$ and $s\in I^\times$. The simple zeros of $C_0$ are on the three corresponding $E[\bar\delta]$-cosets, which meet the denominator zeros only at the three canceled two-torsion points. Each remaining $X$-orbit is unramified. Then the identity of differentials, with exact old coefficients, is
$$
                 \frac{P(Z)}{B_0(Z)}\,\omega
                         =\kappa\sum_A r_A\,d\log L(Z-A).                  \tag{3}
$$
Indeed its two sides have the same simple-pole residues by (1) and $\chi(-s)=\chi(s)$. Their difference is holomorphic. Summing pullbacks by all $I$-translations kills the left side by $\sum\chi=0$; it kills each differential on the right because $\prod_{s\in I}L(Z+s)$ has zero divisor and is constant. On holomorphic differentials this trace is multiplication by 73. This proves (3), including the absence of a holomorphic period term. For the degree-137 ratio in R136 the proof applies with its corresponding old kernel and character, and all the poles lie on a single old half-period coset. In (3) the fixed algebraic residues need not be integer multiplicities. The original section additionally contains the factor $B_0=P_3(\delta z)$. In particular its rigidified application to (2) still requires the true nonconstant $w_x$; (3) does not replace it by an unweighted norm.

## The original angular trace and the endpoint

Keep R134's labels at $Q=\pi\bar\pi\equiv1\bmod8$: $i_Q=i\bmod\bar\pi$, $x\in\mathbf F_Q^\times/\mu_4$, $e=(Q/73)$, $\epsilon_3=(Q/3)$, and $s_Q=\epsilon_3(a-27b\mid 73)$ for $\bar\pi=a+ib$. Evaluate the same table at the conjugate prime $(\pi)$, where the original opposite kernel $E[\bar\pi]$ is separable and $[\pi]$ is the $Q$-power Frobenius. This choice avoids inverting the angular label. In the first argument write $T=a'S_{219}$. The second argument of R134, in the same generator, is $[\beta]T$ with $\beta\equiv \bar\delta_X i_Q/x\bmod\bar\pi$. Choose $\beta\equiv0\bmod\delta$ as well; the ideals are coprime. Choose $v\pi\equiv1\bmod\bar\pi$. Put $D_{\bar\pi}(X)=U(\bar\pi z)/U(z)^Q$ and
$$
 B_{3,\bar\pi}(Z)=D_{\bar\pi}(X(Z))D_{\bar\pi}(X((1+i)Z)),\qquad
 w_x(Z)=\{B_{3,\bar\pi}([v\delta]Z)B_{3,\bar\pi}([v\beta]Z)\}^{-1}.
$$
As rational functions $B_{3,\bar\pi}=P_3(\bar\pi z)/P_3(z)^Q$. At $(\pi)$ its numerator has the étale pullback of the three nonzero two-torsion sections as its divisor and its denominator has their $Q$-fold multiples. The ground scalar is fixed by the value 1 at $O$. Consequently it is regular and nonzero on $E[\bar\pi]$. The arithmetic theta rigidification of R85 gives $P_{3,\rm ar}(T)^Q B_{3,\bar\pi}(T)=1$ at all those points; this also follows by multiplying the two R85 identities for $U$ at $T,(1+i)T$. Applying this at $[v]T$ and using Frobenius on the residue field yields $P_{3,\rm ar}(T)=1/B_{3,\bar\pi}([v]T)$ after reduction. Thus $w_x(T)$ is the true product $P_{3,\rm ar}(\delta T)P_{3,\rm ar}(\beta T)$, and $w_x$ is invariant under the entire old $I$ by its chosen endomorphisms. The ratio of the two sections of equal index at $T$, $P_{\rm ar}(T)/P_{3,\rm ar}(\delta T)$, specializes to $P(T)/B_0(T)$ by the same R85 ratio rule. The odd mixed evaluation points avoid the two-torsion pole cosets in every factor involving $R$; the $w_x$-factors are evaluated on $E[\bar\pi]$.

Write $\operatorname{Tr}_{\bar\pi}f(V)=\sum_{[\bar\pi]Y=V}f(Y)$. R134 and the absolute R135 scaling $A=-1$, including the full ternary sum, give
$$
 H_Q(x)\bmod\pi=-\frac{2\kappa\epsilon_3}{e\bar\pi}
       \sum_{s\in I}\chi(s)(\operatorname{Tr}_{\bar\pi}(w_x R))(s).          \tag{2}
$$
Indeed the mixed points are $T+s$. Their images are $[\bar\pi]s$; relabeling contributes $(\bar\pi\bmod\delta\mid73)=(a-27b\mid73)=\epsilon_3 s_Q$. Here the root modulo the fixed ideal $\delta$ is $i=-27$. The scalar descent uses the paired $\kappa,\chi$; a place of the finite old division field above $(\pi)$ can be chosen for the computation. The zero term in the original $\sum_T$ may be included because $P(0)=0$. Formula (2) retains all originally allowed labels and both signs of $e$.

For the original $g=0$ pencil define the rational function of $h$ by
$$
 \mathcal N_x(h)=\prod_{s\in I^\times}
  \{\operatorname{Norm}_{[\bar\pi]}(1+h w_x R)(s)\}^{\chi(s)} .
$$
It has value 1 at zero, and its logarithmic derivative there is the sum in (2). Its leading coefficient quotient at infinity is also 1. The $w_x$-terms cancel between equally many $I$-translates, and the divisor of $\operatorname{Norm}_{[\bar\pi]}R$ is that of $R$ since $[\bar\pi]$ permutes both Gaussian old kernels and fixes the two-torsion. The remaining constant cancels against $\sum\chi=0$. Each of the two old nine-point products of $R$ is $1/512$, including all four $\mu_4$ lifts by fourth powers. The first nonlinear old signed moment which survives is cubic in this row, whereas it is quadratic in the $137$ row. The first derivative in (2) remains the actual angular coefficient. The endpoint and the cubic constant do not by themselves give a nonidentity auxiliary product on the progressions of R137.

There is a whole-function explanation for the equality of the two endpoint products. Set $r(z)=U(\bar\delta z)/U(\delta z)$, $\lambda=1+i$, and $V(Z)=\prod_{s\in I^\times}r(Z+s)^{\chi(s)}$. In $\mathcal O/(\delta)$ one has $\lambda=47$ and $\lambda^{36}=-1$, so $\chi(\lambda)=-1$. The actual degree-three reference gives $R(Z)=r(Z)r(\lambda Z)$; changing $s$ to $[\lambda]s$ in the second product gives the identity of rational functions
$$
          \prod_{s\in I^\times}R(Z+s)^{\chi(s)}=V(Z)/V([\lambda]Z).
$$
The $[\bar\pi]$-norm preserves the identity, with pullback by $[\lambda]$ commuting with that norm since $Q$ is odd. This global equality applies to the multiplicative endpoint; the coefficient in (2) still uses the additive signed sum of $w_xR$.

The single-leg products in this cancellation are themselves nontrivial. If $h_\pm$ are the nine-point products of $r(s)$ in the two old orbits, the same finite-algebra calculation gives
$$
 h_++h_-=(-1+3i)/32,\qquad h_+h_-=1/512,\qquad
 h_+/h_-+h_-/h_+=-6-3i .
$$
Thus $V(O)=(h_+/h_-)^4$ is a fixed nontorsion algebraic unit (the trace of the ratio is nonreal). Both nine-point products for the actual degree-three $R$ are $h_+h_-$, so this unit cancels from its endpoint. More explicitly, $\operatorname{div}V$ is the pullback by $[\bar\delta]$ of $\operatorname{div}L(Z-T_0)$, $T_0=(0,0)$: the weighted denominator cosets cancel, $[\bar\delta]$ permutes $I$, and $(\bar\delta\bmod\delta\mid73)=(6\mid73)=1$. Consequently the multiplicative quotient above is the pullback by $[\bar\delta]$ of
$$
 \frac{L(Z-T_0)}{L([\lambda]Z-T_0)} .
$$
Its downstairs divisor is $\sum_{T\in E[2]^\times,s\in I^\times}\chi(s)[T+s]$, since $[\lambda]^{-1}T_0$ consists of the other two nonzero two-torsion marks. The residues of its logarithmic differential are the even weights $\chi(s)$. The residues of the original even function times $\omega$ at opposite points have opposite signs; their exact expression is (3).

The standalone exact script also checks the full section identity after reduction at $1193$, with $i=1007$, $S=(169,706)$ and $\kappa=4$. It uses the published coefficients of $A_{219}$ and genuine elliptic addition, visiting 237 distinct regular $X$-values. The characteristic-zero identity follows from the marked multiplicity argument and the exact fourth-jet calculation above.

## Exact certificate and review

The [standalone certificate](../scripts/r139-old-legendre-projection.mjs) computes in the degree-18 Gaussian quotient algebra with rational BigInt arithmetic and verifies the signed jets, all stated old moments, both nine-point products, the single-leg products and their traces. It then verifies the complete original section at all 237 regular X-coordinates in the indicated fibre. The root independently executed the complete script (466 ms), matched all 55 A219 coefficients to the canonical R43 supplement, and read the whole proof. The separate global reviewer independently read and ran it. The finite fibre check calibrates the actual section; the characteristic-zero identity is proved by the marked multiplicity and exact jet arguments. None of these checks proves horizontal angular nonvanishing.
