# Uniform detection at bounded Eisenstein norms for the coupled cuspidal Fourier coefficients

Write $L=\mathbf F_{p^2}$, $T=L^\times/\mathbf F_p^\times$, $T^1=\ker N_{L/\mathbf F_p}$, $m=p+1$, and identify $T$ with $T^1$ by $s\mapsto s/\bar s$. Fix a positive integer $k$ (one may take $12$), a nontrivial cubic character $\eta$ of $T$, a sign $e\in\{1,-1\}$, and a nonzero frequency $a\in\mathbf F_p$. The characteristic of the algebraically closed coefficient field $K$ is zero or a prime $\ell>p+1$. Fix a primitive $p$th root of unity $\zeta\in K$. Prescribe the usual upper unipotent and any nonsplit projective circle. Write $V_\nu$ for the finite cuspidal representation with unordered regular inducing pair $\{\nu,\nu^{-1}\}$.

**Theorem (proved).** There is a finite set $\mathcal R_k$ of positive integers prime to $30$ and equal to $1$ modulo $30$, independent of $a,p,\ell$, such that for every sufficiently large prime $p\equiv2\bmod3$ there exist $r\in\mathcal R_k$ and $\lambda\in(T^\vee)^k$ for which
$$
  \nu=\eta\lambda^e,\qquad \operatorname{ord}\nu>4,\qquad
         e_{U,\zeta^{ar}} e_{T,\lambda}\ne0\quad\hbox{on }V_\nu.       \tag{1}
$$
The assertion concerns a matrix entry, which is needed for the integral argument. The nonzero element $a$ may absorb any rescaling of the physical unipotent parameter.

## The rank-four Weil model

Normalize the fixed objects by an affine upper triangular conjugation. The geometric two-space $A$ is $L$ with basis $1,\sqrt d$, $d$ a nonsquare, the geometric torus acts by multiplication, and $U$ fixes its first basis line. Take a second copy of $L$ as the quadratic plane with form $N$. The symplectic four-space $A\otimes L$ uses the alternating area form on $A$ and the trace pairing for the norm on the second plane. Pairs $(g,t)$ with $g\in\mathrm{GL}(A)$, $t\in L^\times$, $\det g=Nt$ act symplectically by $g\otimes t^{-1}$. Simultaneous rational scalars act trivially. Use the finite Weil representation $\mathcal W$ of this symplectic space. We detail a normalization valid over either field. For a symplectic space with complementary Lagrangians $X,Y$, put the displacement operators on the functions on $Y$ with delta basis $\delta_y$. An element of $X$ multiplies this basis by the phase given by its pairing with $y$, and $Y$ acts by translation. Explicitly with alternating form $[\ ,\ ]$ one has
$$
      D(x+z)\delta_y=\zeta^{[x,y]+[x,z]/2}\delta_{y+z},
                           \qquad x\in X,\quad z,y\in Y .
$$
These operators form a basis of the matrix algebra by additive Fourier inversion and satisfy the displacement law below. Every symplectic transformation permutes that basis by an algebra automorphism, hence is implemented by an invertible matrix, unique up to scalar. It commutes with parity $\delta_y\mapsto\delta_{-y}$ because parity implements the central inversion and has trace one. The dimensions on the two parity spaces differ by one. Normalize the implementing matrix by requiring the determinant on the even space divided by that on the odd space to be one. This gives a unique normalization and a genuine representation by multiplicativity. In particular the construction works in the stated positive characteristics. For a shear fixing $X$ pointwise, given by a symmetric map $L_0:Y\to X$, the implementer is multiplication by $\zeta^{[L_0y,y]/2}$: it has the required conjugation action and determinant ratio since nonzero opposite pairs cancel. A transformation preserving both Lagrangians acts by permutation of the delta basis up to scalar. For the internal norm-one action the permutation already has determinant ratio one: this ratio is a character on the entire $\mathrm{GL}(Y)$, trivial on its perfect special linear group, and multiplication by a norm-one element has determinant one. These observations also identify the representations with characteristic-zero ones on restriction to the groups of order prime to $\ell$ below, by the same integral formulas or by the displacement basis construction over an unramified extension containing the roots of unity. In the latter construction the matrix units of the full endomorphism algebra are carried to matrix units over that ring, so the implementing basis change may be taken integral and invertible, as may the parity normalization.

On the paired torus write the first multiplication as $s$ and the second as $t$. The two symplectic planes in $A\otimes L$ correspond to the map
$$
                 y\otimes z\longmapsto(yz,\bar y z).
$$
The torus acts by $u=s/t$ and $v=\bar s/t$ on the two coordinates. This gives an isomorphism from the paired torus modulo rational scalars onto $T^1\times T^1$ (kernel trivial and orders both $m^2$). The two planes are orthogonal by torus invariance, are both nondegenerate, and carry opposite alternating forms: the diagonal, the image of $1\otimes L$, is Lagrangian. Thus $\mathcal W=\mathcal H\otimes\mathcal H^\vee=\operatorname{End}(\mathcal H)$ for the degree-$p$ plane oscillator $\mathcal H$. The product acts on an endomorphism by the left Weil action of $u$ and the inverse right action of $v$. This tensor identity follows by uniqueness of the finite Heisenberg representation and the Weil linearization on the two symplectic factors (each $\mathrm{SL}_2(\mathbf F_p)$ is perfect for $p>3$).

On either nonsplit plane the restriction of the Weil representation to its norm-one torus is the regular representation minus its quadratic character $\epsilon$. Indeed the conjugation action on the basis of the $p^2$ displacements has one fixed label zero and $(p^2-1)/m$ free orbits. Thus the commuting algebra of the circle has dimension $p$. If the character multiplicities in the plane are $n_i$, this gives $\sum n_i^2=p=\sum n_i$. Exactly one character is missing. The product of all circle characters is the quadratic character, and the determinant of the plane action is trivial by perfectness of $\mathrm{SL}_2(\mathbf F_p)$. This proves the assertion, including in the residue characteristics stated. In particular the character on the circle is $m\mathbf1_1-\epsilon$.

We specify the quadratic twist in the cuspidal dictionary. For a projective character $\xi$ with $\xi|_{T^1}$ nontrivial, take the subspace for the internal character $\xi^{-1}$ on the pairs $(1,t_0)$, $N t_0=1$, and put
$$
           \widetilde\pi_\xi(g)=\xi(t)\mathcal W(g,t),\quad Nt=\det g.
$$
This is independent of $t$, with central character one. On an elliptic nonscalar $s$, its trace equals $m^{-1}\sum_{Nt=Ns}\xi(t)\operatorname{tr}\mathcal W(s,t)$. The summand's trace factor is
$$
       (m\mathbf1_{t=s}-\epsilon(s/t))(m\mathbf1_{t=\bar s}-\epsilon(\bar s/t)).
$$
The product of the two quadratic terms is constant on the norm fibre and gives zero after averaging $\xi$. The two remaining terms give
$-\epsilon(s/\bar s)(\xi(s)+\xi(\bar s))$.
In the Schrödinger model on delta functions $\delta_x$, $x\in L$, the internal $T^1$ acts by translations on each nonzero norm shell (the determinant of its action is one). There is one internal $\xi^{-1}$ line for each nonzero norm, and none at zero. Thus the dimension is $p-1$; the physical unipotent on a shell is $b\mapsto\zeta^{b c N x}$ for a fixed $c\in\mathbf F_p^\times$, and the nontrivial unipotent trace is $-1$. A regular split element is conjugate to a diagonal of unequal entries, which permutes the nonzero norm parameters by the nontrivial ratio of those entries, so its trace vanishes. This identifies $\widetilde\pi_\xi$ with $V_{\xi\epsilon}$ by [the cuspidal character table used in the coupled Fourier estimate](R2119-a-coupled-cuspidal-and-toric-first-frequency-at-the-original-prime.md). Characteristic-zero identification carries over at $\ell>p+1$ by the integral semisimple character correspondence for groups of order prime to $\ell$.

First take $e=1$. For $\nu=\eta\lambda$ use $\xi=\epsilon\nu$. The simultaneous internal character and the geometric $\lambda$-line are the weight $\lambda(s)\xi(t)^{-1}$ for the paired torus. Using $s/\bar s=u/v$ and $t/\bar t=(uv)^{-1}$ its two plane weights are
$$
                         (\epsilon\eta\lambda^2,\epsilon\eta).
$$
The fixed second-plane weight is present, because $\eta\ne1$. In the endomorphism model it specifies the source line of inverse character; fix a nonzero vector $v_0$ on that line. For $e=-1$ use the equality $V_{\eta\lambda^{-1}}=V_{\eta^{-1}\lambda}$, so the same argument applies with $\eta$ inverted. Different labels that differ by simultaneous quadratic twisting induce the same paired weight, which causes no problem: for each allowed $\lambda$ the above construction identifies precisely its needed eigenspace and cuspidal type.

With $X=1\otimes L$ and $Y=\sqrt d\otimes L$ in the delta model, the physical delta $\delta_0$ corresponds, up to scalar, to the identity endomorphism, because it is fixed by the entire Lagrangian $1\otimes L$ whose two projections coincide, and the Heisenberg operators on $\mathcal H$ have scalar centralizer. Translation by the complementary Lagrangian $\sqrt d\otimes L$, whose image is $(\sqrt d x,-\sqrt d x)$, sends the identity to the Heisenberg displacement $D(2\sqrt d x)$ up to scalar. Thus $\delta_x$ corresponds to $D(bx)$ for a fixed nonzero $b\in L$. The shell carrying a specified physical $U$-frequency $a r$ is precisely $cN x=ar$. The test that the paired weight projection on $\delta_x$ is nonzero reduces to whether the corresponding target-plane projection on $D(bx)v_0$ is nonzero. This proves nonvanishing of $e_T e_U$ on the identified cuspidal representation when it succeeds. For (1) use contragredients and the same assertion for $-a,\eta^{-1},\lambda^{-1},\nu^{-1}$: the adjoint for the invariant perfect bilinear pairing sends each group operator to its inverse, and $(V_\nu)^\vee=V_\nu=V_{\nu^{-1}}$. This bilinear duality uses no complex conjugation on the residue coefficient field.

## A bounded-support noncommutative calculation

The allowed target-plane characters form a full coset $\epsilon\eta (T^\vee)^{2k}$ with at most a bounded set of omitted characters (remove every target label with at least one antecedent giving $\operatorname{ord}(\nu)\le4$). Put $H=T^1[2k]$. Project to the specified $H$-restriction using its usual idempotent. Multiply it by $\prod_{\gamma\text{ omitted}}(U_t-\gamma(t))$ for a generator $t$ of $T^1$, where $U_h$ is the Weil action of $h$. If desired remove the unique missing whole-plane character too. The resulting formal expression
$$
                         B=\sum_{h\in S_0} c_h U_h
$$
in the group algebra of $T^1$ is nonzero for large $p$, since a remaining character exists; $|S_0|$ is bounded solely in terms of $k$. Its nonzero eigenspaces on the oscillator are among the permitted left target weights. Missing nonzero evaluations therefore imply $BD(bx)v_0=0$ on all the tested shells.

We give a uniform algebra lemma for any such nonzero $B$. Fix $z_0\ne0$ and a primitive cubic root $\omega\in L$. It is outside $\mathbf F_p$ since $p\equiv2\bmod3$. Suppose $BD(z_0(1+30w))v_0=0$ for all $w$ in a sufficiently large but fixed box of $\mathbf Z[\omega]$ around zero, mapped into $L$. We will contradict $v_0\ne0$. The finite Heisenberg operators satisfy
$$
 D(x)D(y)=\zeta^{[x,y]/2}D(x+y),\qquad U_hD(x)U_h^{-1}=D(hx)
$$
for the nondegenerate alternating form of the plane. Consider formal expressions $A=\sum_h A_h U_h$, $A_h$ a finite linear combination of displacements. Initially $A=B$. Left multiplication by any finite displacement expression preserves a vanishing assertion. Right multiplication by $D(v)$ with $v\in 30z_0\mathbf Z[\omega]$ preserves it on a slightly smaller box, by the first formula. We construct a bounded sequence of these operations ending with a single invertible monomial.

Choose any nonzero coefficient $A_{h_0}$, supported at a finite set $E$ of distinct plane elements. For some $w=30z_0(1+j\omega)$, $0\le j\le |E|^2$, the numbers $[x,h_0 w]$, $x\in E$, are pairwise distinct. For each nonzero difference $x-x'$ at most one residue $j$ is forbidden, since $30h_0 z_0,30h_0 z_0\omega$ form a basis. Take $p>|E|^2+1$. The expressions $D(-i h_0w)A D(iw)$ for $0\le i<|E|$ have at $h_0$ the original coefficients multiplied by the $i$th powers of these distinct phases. The Vandermonde matrix is invertible over $K$ since $\zeta$ has order $p$. A linear combination isolates a single nonzero term at $h_0$. Normalize it to $1$ by a left displacement and scalar. No new torus elements entered. If only $h_0$ remains, the expression is already invertible. Otherwise replace the normalized expression by
$$
                      A D(v)-D(h_0v)A,\qquad v=30z_0.
$$
Its $h_0$ coefficient vanishes. For any other surviving $h$, its two displaced support sets differ by $(h-h_0)v\ne0$ since distinct norm-one rotations act without fixed nonzero vectors. A nonempty subset of size less than $p$ cannot be invariant under a nonzero translation of order $p$. Thus at least one other coefficient remains nonzero, and in fact each previously surviving $h\ne h_0$ remains. Repeat. At most $|S_0|$ stages are required. At every stage the number of displacements, the size of every chosen $j,i$, and the right displacement coordinates in the abstract lattice $30 z_0\mathbf Z[\omega]$ are bounded recursively in terms of the initial $|S_0|$ alone (a Vandermonde step uses at most the current support size many expressions, a subtraction doubles it). Take $p$ larger than all these recursive bounds and the original box larger than the sum of all right shifts occurring along an expansion. The final single invertible term must then kill $D(z_0)v_0$, impossible. This argument allows arbitrary varying rotations $h$ including the generator used to suppress the omitted characters. Left displacements have no size restriction.

Choose $x_0\in L^\times$ with $cN x_0=a$ and put $z_0=bx_0$. The tested elements $x=x_0(1+30w)$ have $cN x=a\,N(1+30w)$. The latter norms in the fixed Eisenstein integer box are positive integers $r\equiv1\bmod30$, independent of $p$, prime to $30$. Their finite set is $\mathcal R_k$. The contradiction proves (1).

## The actual cubic direction

**Corollary (proved).** For every fixed $\delta>0$ and every sufficiently large exceptional $p$ on a non-CM curve over $\mathbf Q$ with binary sign $\chi_{-3}$, write $J=1728(1-u^2)$ as in [the Cardano theorem](R2119-the-two-fixed-cardano-directions-and-their-individual-conductor-bounds.md). For either direction $[u\pm1]$ which is ramified at all three places $2,3,p$ one has
$$
                  \prod_{t\nmid6p,\;3\nmid v_t(u\pm1)} t
                         > p^{1-\delta}
$$
where $t$ runs over primes. This includes **arbitrary rational denominators**.

Suppose the opposite. At a true pole $\ell$, use the orientation of the low ternary weight seen at frequencies $1\bmod3$ and the matching binary standard line in [the denominator theorem, §1](R2119-the-denominator-of-the-actual-cubic-direction-ramified-at-two-three-and-p.md). We have $\ell\ge2p-1>p+1$. Its simultaneous range $Y/20$ tends to infinity by a fixed power, and [the isolated coefficient theorem](R2119-integral-toric-differentials-with-a-prescribed-isolated-fourier-coefficient.md) includes all indices of $\mathcal R_{12}$. Apply (1) with the actual additive frequency parameter at this pole over $\overline{\mathbf F}_\ell$. The matrix is the reduction of the matrix in (2) of the denominator theorem, which is zero there for **every** one of these pairs. This contradiction gives integrality. Now [the archimedean theorem](R2119-a-nearly-linear-bound-for-the-cardano-direction-ramified-at-two-three-and-p.md) gives the contradiction in the integral case by [R2065 (2)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md). This leaves the cases of a trivial local cubic at the original prime or a larger conductor outside the range.
