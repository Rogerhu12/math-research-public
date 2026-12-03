# R41 — The Hecke correction on the supersingular Witt lifts of the original test forms

**已证明（中间结果）。** The original next Witt digit and the main usual-primary nonvanishing objective remain unproved.

Use the original forms, finite level, marked point and Ramanujan vector $R$ of [the first divided identity](R40-the-original-divided-ramanujan-value-and-exact-hecke-propagation.md). This calculation extends [the torsion formula](R40-supplement-fixed-torsion-sums-in-the-original-hecke-error.md) beyond the CM mark and determines its first Witt change of splitting. All unramified Hecke correspondences transport the entire original tame structure. A lift below is a smooth supersingular geometric point together with a lift of the curve and its frame to $W_2(k)$, for a perfect residue field $k$. Further lifts to $W(k)$ can be used without affecting the indicated reduced quantities.

## The torsion formula and the Hasse derivative on the whole supersingular locus

Use the short model $y^2=P(x)=x^3+a x+b$ with $\omega=dx/(2y)$ and the derivation $D$ dual to $\omega$. Write the symplectic complement as $\eta=x\omega+z\omega$ in de Rham cohomology. The cup product of $\omega,x\omega$ is one in the normalization used here: the principal primitive of $x\omega$ at zero is $-1/t$ for $t=-x/y$; equivalently the Legendre period relation gives $\langle dz,\wp(z)dz\rangle=1$. Set
$$
 e=(p-1)/2,\qquad A=E_{p-1},\qquad
 c=D^{p-1}x,\qquad s_C=\sum_{0\ne P_0\in C}x(P_0).
$$
On every supersingular fibre $c$ is a nonzero constant. Supersingularity gives $D^p=0$. Thus $c$ is a $p$-th power in the one-variable field and its root has at most one simple pole, hence is constant. For its exact value choose locally a rational separating variable $v$ with $dv=\omega$: the Cartier operator kills $\omega$ by supersingularity and its kernel on rational one-forms of a smooth curve is the exact differentials. In the $p$-basis $1,v,\ldots,v^{p-1}$ this gives
$$
        c=-\big({\rm Car}(x\omega)/\omega\big)^p
          =-[x^{p-2}] P(x)^e.                                             \tag{1}
$$
The second equality follows from $x\,dx/(2y)=xP(x)^e\,dx/(2y^p)$; the polynomial has degree less than $2p-1$. Nonvanishing follows also from (2) below and the simple supersingular zeros of the Hasse invariant.

There is no unknown scale in the identity
$$
                          RA=-c\quad\text{on }A=0\bmod p .                \tag{2}
$$
Indeed the normalized Hasse invariant is $H=[x^{p-1}]P^e$. At splitting $z=0$ the projection of $R$ to the coefficients $a,b$ is $\partial=6b\,\partial_a-(4/3)a^2\partial_b$. To verify the normalization directly, set $Q=-2x^2-4a/3$. The exact identity
$$
 -\tfrac12\partial P-xP=Q'P-\tfrac12 QP'
$$
says that for these $a,b$ velocities $\nabla_\partial\omega-x\omega=d(Q/(2y))$. This is the defining variation of the first Hodge vector at $z=0$; nondegeneracy of Kodaira–Spencer and variation of the Hodge scale determine the displayed two velocities. Since $e=-1/2\bmod p$, multiply the same identity by $P^{e-1}$ and extract $x^{p-1}$. The $x$-derivative of $Q P^e$ contributes zero in that degree, proving $\partial H=[x^{p-2}]P^e$. The shift $z\mapsto z+u$ changes $RA$ by $-(p-1)u A$ by the weight rule; this vanishes on the supersingular locus. Finally $A\bmod p=H$, settling (2) for every frame.

Here simplicity of the supersingular divisor can be checked directly. Pass étale locally to a Legendre curve $y^2=x(x-1)(x-\lambda)$, where its Hasse invariant differs by a unit from
$$
 D(\lambda)=\sum_{j=0}^{e}{e\choose j}^2\lambda^j.
$$
The coefficient recursion gives, in characteristic $p$,
$$
 \lambda(1-\lambda)D''+(1-2\lambda)D'-D/4=0.
$$
Indeed $(j+1)^2{e\choose j+1}^2=(e-j)^2{e\choose j}^2$ and $e=-1/2\bmod p$. Also $D(0)=1$ and $D(1)={2e\choose e}=(-1)^e\ne0$. A root of multiplicity $2\le m\le e<p$ away from $0,1$ would make the unique lowest-order term of this differential equation have nonzero coefficient $\lambda(1-\lambda)m(m-1)$, a contradiction. Thus every zero is simple. Kodaira–Spencer evaluates the projected Ramanujan vector nontrivially there because $\langle\omega,\nabla_R\omega\rangle=1$. Hence $RA$, and by (2) $c$, is nonzero at every supersingular point. This also supplies the nonvanishing used in (1) without a restriction to the original CM fibre.

The formula of the torsion calculation holds on every supersingular fibre and for *every* lift just defined:
$$
       \overline{(A'-A)/p}=s_C^p/(\ell c).                                \tag{3}
$$
Here $A'$ is transported over the degree-$\ell$ cyclic isogeny, and $\ell>2$ is fixed and good. The Eisenstein distribution formula (2) of that calculation holds for arbitrary characteristic-zero elliptic lattices, hence is an algebraic identity on the correspondence (and applies to every lift). Both sides are integral at the primes here, so the divided left side already depends only on the reduced fibre and kernel. The proof there of $F=D^{p-3}x/c,\ U=DF,\ DU=1$, the leading term $U\sim c^{-1}t^{-p}$, and the division-polynomial formula for $U(P_0)$ uses only supersingularity, the short model and inversion parity. In general these give $F=U^2/2-x^p/(2c^2)+B$ for some constant $B$.

To see $B=0$, use the characteristic-zero isogeny distribution $\sum_{T\in E[2]}x(P_0+T)=4x(2P_0)+\sum_{0\ne T\in E[2]}x(T)=4x(2P_0)$, since the latter three roots have sum zero. Apply $D^{p-3}/c$ after reduction. The multiplier on the right becomes $2^{p-1}=1$. Consequently $\sum_{T\ne0}F(T)$ is the constant coefficient at zero of $F(2P_0)-F(P_0)$. A local coordinate making the latter constant zero is obtained by lifting to $W$ and taking the formal elliptic logarithm through degree $p$. Its only possible nonunit denominator through this degree is $p$; the corresponding degree-$(p-1)$ coefficient of $\omega/dt$ is zero modulo $p$ since ${\rm Car}(\omega)=0$. The normalized logarithm is therefore an integral coordinate to this precision. Its reduction satisfies $v(2P_0)=2v(P_0)+O(v^{p+1})$, sufficient because $F$ has pole order $p-1$. The constant coefficients of $F(2P_0)$ and $F(P_0)$ indeed coincide. Since $U$ is odd and regular at nonzero 2-torsion, $\sum_{T\ne0}F(T)=3B$. This proves $B=0$ for $p>3$. The fixed rational division-polynomial addition law and its chord-slope summation used there are identities for a general elliptic lattice and specialize at good primes. This finishes (3).

For clarity the normalization of $s_C$ also governs the exact change of the splitting:
$$
                 z'=\ell z+s_C,\qquad c'=\ell c\bmod p .                 \tag{4}
$$
Indeed Vélu's short-coordinate identity is $\phi^*x'(P_0)=\sum_{T\in C} x(P_0+T)-s_C$ when $\phi^*\omega'=\omega$. Translating on an elliptic curve acts identically on $H^1_{\rm dR}$, hence $\phi^*[x'\omega']=\ell[x\omega]-s_C[\omega]$. The required transport of the second vector is $\phi^*\eta'=\ell\eta$. This proves the first equality. Differentiating the rational function identity $p-1$ times proves the second.

## A single correction for all good Hecke correspondences

On the lifts put $h=\overline{A/p}$, and define
$$
                 I=z^p-ch\in k.                                           \tag{5}
$$
Here $z,c$ are read in the special fibre, and $h$ uses the specified $W_2$ point. Equations (3) and (4) imply $I'=\ell I$. The canonical CM splitting at the original source is $z=0$: on the lemniscatic short model $x\omega$ is the opposite CM eigenvector and its pairing with $\omega$ is one. The level-one $A$ vanishes identically at the characteristic-zero CM point since $p-1=2\bmod4$. Thus $I(x_0)=0$, and every actual transport of this lift by good prime-to-$p$ isogenies has $I=0$.

Write $f=f_d,\ G=(R^{p-1}f-A^2 f)/p$ as before. The whole-supersingular identity $R^p f=0\bmod p$ follows from differentiation of its global undivided congruence. Consequently the value $R^p f/p\bmod p$ is well defined on a framed $W_2$ lift. At fixed underlying lift a change $\eta\mapsto\eta+u\omega$ changes this value by exactly $u^p f$: in (3) of the Ramanujan note for $n=p,k=2$, all intermediate terms with $2\le m=p-j\le p-1$ are divisible by $p^2$, the $m=1$ term after division is a multiple of $R^{p-1}f=A^2f=0\bmod p$ on that fibre, and $m=p$ gives $u^p f$ by Wilson. Thus
$$
                \mathcal B_{p,d}=\overline{R^p f/p}-I f                 \tag{6}
$$
is independent of the complement on a given underlying lift and Hodge vector. It is a prime-to-$p$ Hecke eigensection there with eigenvalues $\ell a_\ell(A_{\rm target})$, since $T_\ell R^p f=\ell^p a_\ell(A_{\rm target})R^p f$, $I'=\ell I$, and the target elliptic curve supplies the original eigenvalues. The formula is for the complete correspondences. On the canonical CM chain the $I f$ term vanishes.

One can also remove (6)'s first Hecke propagation error using a function of the special fibre alone. Since $RA=-c$ there, on lifts
$$
             \overline{R^p f/p}= \overline{RG}-2ch f,\qquad
   \mathcal B_{p,d}=\overline{RG}-(ch+z^p)f .
$$
It follows that
$$
             \overline{RG}-2z^p f=\mathcal B_{p,d}-I f                    \tag{7}
$$
has the same Hecke eigenvalues on the whole enhanced supersingular locus. Equivalently the geometric error in the Ramanujan identity is $2T_\ell(s_C^p f')$; by (4) this is $2(T_\ell-\ell a_\ell)(z^p f)$. Thus the nonzero propagated errors arise from one and the same explicitly corrected splitting term for every auxiliary.

At the original marked characteristic-zero point $f(x_0)=0$, so the corrections involving a multiple of $f$ have identically zero value there. The original first digit still asks for $R^p f(x_0)/p^2\bmod p$, with the signed scale in (4) of the Ramanujan note. The Hecke eigenidentities proved here hold after **one** division, and an eigenidentity for a trace does not control pointwise values at its neighbours or their next Witt digit. No vanishing at any neighbour has been deduced from an original usual-primary hypothesis.

