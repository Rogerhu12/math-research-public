# The single local Selmer character and the prime-power half of p+1

**Status: proved.** Fix the same original non-CM curve $E/\mathbf Q$, with nonintegral $J=j(E)$, and a genuine nonsplit-normalizer prime

$$
                         p>37,\qquad p\equiv1\pmod3 .

$$
Let $D$ be its actual projective division field, $K$ its actual quadratic normalizer field, and $C=\operatorname{Gal}(D/K)=C_{p+1}$. Use the genuine marked curve

$$
                B:y^2=x^3+b,\qquad b=-1728\Delta,

$$
where $\Delta$ is the discriminant of the chosen rational equation of $E$. Its exponent is $+1$, since $p\equiv1\bmod6$. Fix $\ell\ge5$ with $\ell^a\Vert p+1$, and put

$$
 H=C_{\ell^a},\quad F=D^H,\quad m=(p+1)/\ell^a,\quad T=C/H .

$$
The canonical subgroup of $C$ of order $m$ identifies with $T$, so restriction to this subgroup defines the projection of character support. Let $\mathcal S_T\subset\widehat T$ be the projection of the actual marked orbit support. The parent [Selmer descent theorem, §§1–4](R2119-selmer-descent-of-the-original-rotation-support-and-two-specified-quadratic-pairs.md) supplies

$$
 \mathcal S_T=-\mathcal S_T,\qquad
 \mathcal S_T-\mathcal S_T=\widehat T,\qquad
 |\mathcal S_T|\ge\lceil\sqrt{2m-2}\rceil.                         \tag{1}

$$
All these statements hold at one genuine pole, without a height hypothesis.

Write $\tau$ for the unique nontrivial quadratic character of $T$. The evenness of $m$ follows from oddness of $\ell$. We will prove that

$$
 3\mid v_p(\Delta),\qquad
 k=\frac{v_p(\Delta)}3\bmod2\in\{0,1\},\qquad
                         \delta=\tau^k                           \tag{2}

$$
identifies the **only** rotation character in which Selmer restriction can have a local defect. The integer $k$ is unchanged by replacing the rational equation: such a replacement changes $v_p(\Delta)$ by a multiple of twelve.

For any extension $\mathbb F/\mathbf F_\ell$ containing $\mu_m$, restriction is an isomorphism

$$
 \bigl(\operatorname{Sel}_\ell(B/F)\otimes\mathbb F\bigr)_\theta
 \ \xrightarrow{\ \sim\ }\
 \bigl(\operatorname{Sel}_\ell(B/D)^H\otimes\mathbb F\bigr)_\theta
                  \qquad(\theta\ne\delta).                         \tag{3}

$$
In particular every $\theta\in\mathcal S_T\setminus\{\delta\}$ actually occurs downstairs, and

$$
 \sum_{\theta\ne\delta}
       \dim_{\mathbb F}\bigl(\operatorname{Sel}_\ell(B/F)
                                      \otimes\mathbb F\bigr)_\theta
       \ \ge |\mathcal S_T\setminus\{\delta\}|
       \ \ge \lceil\sqrt{2m-2}\rceil-1.                            \tag{4}

$$
The possible loss has one specified character, with multiplicity at most two. Formula (3) does not require the local no-$\ell$-torsion condition in the parent theorem.

If $m>2$, a nontrivial $T$-character occurs in $\operatorname{Sel}_\ell(B/F)$. More explicitly the sum over $\theta\notin\{1,\delta\}$ is at least

$$
 \big|\mathcal S_T\setminus\{1,\delta\}\big|
 \ \ge\max\bigl(0,\lceil\sqrt{2m-2}\rceil-1-k\bigr),                \tag{5}

$$
and it is positive for every $m>2$. If $p\equiv1\bmod12$, then $k=0$; all nontrivial $T$-characters descend without any loss, and their total dimension is at least $\lceil\sqrt{2m-2}\rceil-1$.

## 1. The actual own-prime good model and its one sign

By the [original own-prime theorem](R2118-full-depth-inertia-and-principal-ideals.md), $E$ is potentially good supersingular at $p$. The reduction of its invariant is therefore a supersingular invariant. At $p\equiv1\bmod3$, invariant zero is ordinary. For instance on $y^2=x^3+c$, the Hasse invariant is the coefficient of $x^{p-1}$ in
$(x^3+c)^{(p-1)/2}$. It equals
$\binom{(p-1)/2}{(p-1)/3}c^{(p-1)/6}\ne0\bmod p$.
Thus $v_p(J)=0$. The original identity $c_4^3=J\Delta$ proves $3\mid v_p(\Delta)$.

Write $v_p(b)=6r+3k$, where $r\in\mathbf Z$ and $k\in\{0,1\}$, and put $b_0=b/p^{6r+3k}$. Scaling by $p^r$ gives, over $\mathbf Q_p$,

$$
 B\simeq B_0^{(p^k)},\qquad B_0:y^2=x^3+b_0,\qquad v_p(b_0)=0.    \tag{6}

$$
The curve $B_0$ has good ordinary reduction. Its quadratic twist in (6) becomes isomorphic to it after adjoining $\sqrt p$.

Here $3\nmid p+1$, so the original projective inertia has order $p+1$ and is all of $C$. Arithmetic Frobenius conjugates its generator by the $p$-th power, which is inversion. The decomposition group is the full dihedral group. Consequently $D$ has a unique place $w$ above $p$, and

$$
 e(D_w/\mathbf Q_p)=p+1,\qquad f(D_w/\mathbf Q_p)=2 .

$$
Its maximal abelian subextension is biquadratic. Since $\mathbf Q_p$, for odd $p$, has exactly three quadratic extensions, this contains all of them, in particular $\sqrt p$. As $H$ has odd order, $F_v=D_w^H$ already contains $\sqrt p$. Both $B/F_v$ and $B/D_w$ have good reduction. The extension $D_w/F_v$ is totally ramified, with group $H$; their common residue field is $\mathbf F_{p^2}$.

If $p\equiv1\bmod12$, a good elliptic curve of invariant 1728 is ordinary as well: for $y^2=x^3+Ax$, its Hasse coefficient is
$\binom{(p-1)/2}{(p-1)/4}A^{(p-1)/4}\ne0\bmod p$.
So $v_p(J-1728)=0$, and $c_6^2=(J-1728)\Delta$ gives $2\mid v_p(\Delta)$. Together with the divisibility by three this gives $k=0$.

For global quadratic notation, the determinant squareclass field is
$\mathbf Q(\sqrt{p^*})$, where $p^*=(-1)^{(p-1)/2}p$. Its restriction to $C$, and hence to $T$, is $\tau$. Locally its ramified inertia character is the character of $\sqrt p$; an unramified quadratic factor is trivial on $C$. Thus (2) does not assume that $\sqrt p$ belongs to $F$ globally when $p\equiv3\bmod4$.

## 2. Exact character of the local Weil--Châtelet kernel

Set $L=D_w$ and $q=F_v$ in this section. Use the good model supplied by (6). Its reduction sequence is

$$
 0\longrightarrow B_1(L)\longrightarrow B(L)
      \longrightarrow \widetilde B_0(\mathbf F_{p^2})
      \longrightarrow0.                                         \tag{7}

$$
Reduction is onto by smooth Hensel lifting. Multiplication by $\ell$, hence by $|H|$, is invertible on the pro-$p$ formal subgroup. All its $H$-cohomology in positive degree vanishes, by averaging. Since $H$ is totally ramified, it acts trivially on the last term of (7). Therefore

$$
 H^1(H,B(L))
   \simeq H^1\bigl(H,\widetilde B_0(\mathbf F_{p^2})\bigr)
   =\operatorname{Hom}\bigl(H,\widetilde B_0(\mathbf F_{p^2})\bigr).
                                                                    \tag{8}

$$
In particular its $\ell$-torsion has dimension at most two.

We also need the action on (8), not just its dimension. The rotations in $C$ are inertia, and hence act trivially on the residue field. They conjugate $H$ trivially, since $C$ is cyclic. If $k=0$, the chosen good curve and isomorphism in (6) are already defined over $\mathbf Q_p$; the entire action of $T$ on (8) is trivial. If $k=1$, the isomorphism uses $\sqrt p$. A rotation changing the sign of $\sqrt p$ changes that isomorphism by $[-1]$. The action of $T$ on the reduction group, and on (8), is consequently multiplication by $\tau$. This proves that the local restriction kernel

$$
 \ker\bigl(H^1(F_v,B)\longrightarrow H^1(D_w,B)\bigr)[\ell]
                                                                    \tag{9}

$$
is $\delta=\tau^k$-isotypic. If this kernel is zero, the assertion has the same meaning. All lifts from $T$ give the same action: replacing a lift by an element of $H$ acts trivially on group cohomology.

The parent theorem proves that the analogous local kernel is zero away from $p$, including at residue characteristic $\ell$ and at 2 and 3. Its proof uses the unramified formal-group filtration, finite-field trace, Lang's theorem and the prime-to-$\ell$ component group. None of these places creates another character in (9).

## 3. Global restriction and surviving original support

The parent theorem also proves $B(D)[\ell]=0$: a rational $j=0$ curve has no rational cyclic $\ell$-isogeny for $\ell\ge5$, and full $\ell$-torsion in the normal dihedral field would force $\mu_\ell\subset D$, contradicting its exponent-two abelianization. Inflation--restriction hence gives the $T$-equivariant isomorphism

$$
                H^1(F,B[\ell])\simeq H^1(D,B[\ell])^H.             \tag{10}

$$
Under (10), a Selmer class upstairs has a unique global preimage. Its obstruction to satisfying the local Kummer condition downstairs belongs to (9); there are no other local obstructions. There is thus an exact sequence at its first two terms

$$
 0\longrightarrow\operatorname{Sel}_\ell(B/F)
   \longrightarrow\operatorname{Sel}_\ell(B/D)^H
   \longrightarrow H^1(H,B(D_w))[\ell].                            \tag{11}

$$
Surjectivity onto the last group is not asserted.

Since $\ell\nmid m$, the $T$-representation is semisimple in characteristic $\ell$. Equations (8)--(11) prove (3). The parent integral support argument applies to the full lattice
$(B(D)/B(D)_{\rm tors})\otimes\mathbf Z_\ell$. Integral $T$-idempotents and the nonzero fixed vectors of a cyclic $\ell$-group on each nonzero reduction show that every $\theta\in\mathcal S_T$ occurs in $\operatorname{Sel}_\ell(B/D)^H$. Equations (4)--(5) follow.

For the positive assertion after (5), if every occurring character except possibly $\delta$ were trivial, then
$\mathcal S_T\subset\{1,\tau\}$. Its difference set would have at most two elements, contradicting (1) when $m>2$. This proves occurrence of a genuinely nontrivial rotation character, without claiming that the resulting Selmer class comes from a non-torsion point.

## 4. Every prime-power half gives the specified p-twist pair

Suppose now

$$
                        p=2\ell^a-1>37,\qquad \ell\ge5,\ a\ge1 .

$$
Because $p$ is prime, $\ell^a\equiv1\bmod3$; the alternative would make $p$ divisible by three. Since $\ell^a$ is odd, also $p\equiv1\bmod4$. Thus $p\equiv1\bmod12$, $m=2$, and $k=0$.

The field $F=D^H$ has degree four and is exactly $K(\sqrt p)$: it contains both $K$ and the determinant squareclass field $\mathbf Q(\sqrt p)$, which are distinct because $K$ is unramified and inert at $p$. Equation (1) now forces
$\mathcal S_T=\{1,\tau\}$. Its nontrivial character survives by (3). Quadratic restriction, with $\ell$ odd, identifies this eigenspace with

$$
                    \operatorname{Sel}_\ell(B^{(p)}/K)\ne0.
                                                                    \tag{12}

$$
Writing $d_K$ for the squareclass defining $K$, quadratic restriction once more yields the specified rational pair

$$
 s_\ell(B^{(p)}/\mathbf Q)
       +s_\ell(B^{(pd_K)}/\mathbf Q)\ge1.                           \tag{13}

$$
For $a=1$, this is the second pair of the parent theorem. For $a>1$, the same conclusion holds even when $\ell\mid a_p(B_0)$, so local $\ell$-torsion is present and unrestricted Selmer descent would have a defect. That defect has the opposite character from (12). No lower bound on a pole's normalized depth and no nonvanishing of the quadratic signed rational point was used.

In particular zero of both Selmer groups in (13) excludes this original input for every such exponent $a$. If both curves have positive root number, the parity statement proved in the parent theorem makes at least one of these Selmer dimensions at least two. No class-group comparison at the small auxiliary primes 5 or 7 is inferred here.

The conclusion is a necessary condition on the genuine original curve, field and pair of twists. It neither asserts uniform vanishing of these Selmer groups nor supplies an absolute bound on the original exceptional prime.
