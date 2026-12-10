# Actual auxiliary derivatives of both Robert systems detect the full Selmer group with an explicit index

Let $K,E,p,T,W,\bar T,S$ be as in [the primitive inverse derivative](2026-12-10-a-primitive-tame-derivative-of-the-original-inverse-elliptic-unit-at-every-ordinary-study-prime.md). Write $A=\mathbf Z/p^a$, $T_a=T/p^a$, and
$$
              G_a=H^1(G_{K,S},T_a).
$$
This contains the usual finite Selmer group. Let $d$ be the valuation of the explicit nonzero scalar
$$
 c=-(91^2-1)\log_\gamma(\operatorname{rec}_{\mathfrak p}^{D_\infty}(\bar\pi))/6
$$
from the actual anticyclotomic division of the $p$-only Robert unit. In particular $d$ is finite at every study prime considered here.

At each precision $a$, certain differences of actual Robert rows, with the local frames specified below, span
$$
                     p^d\operatorname{Hom}_A(G_a,A).                    \tag{1}
$$
This assertion includes primes where the empty-conductor elliptic input is zero. Each member uses the $p$-only divided Robert unit at one extra tame place and the full $648$-mark elliptic Robert input at that place and a common product $\mathfrak m$ of $r$ other places. Here $r$ is the $p$-rank of the explicit isotypic class group in the primitive-derivative theorem. The resulting rows in (1) include, on the usual Selmer group, $p^d$ times the full dual of the ordinary Tate–Shafarevich quotient.

## The two derivatives on the same ray

First choose the common $\mathfrak m$ by the primitive-derivative theorem at depth $a$, requiring that every class of $G_a$ have zero localization at every $\lambda\mid\mathfrak m$. This stronger condition follows from exactly the prime choice in that proof: over the abelian coefficient field the extensions cut out by the finite group $G_a$ again have only the tame constituent $\alpha$. This is distinct from the two constituents $\alpha^{-1},\alpha^2\beta$ needed in Ohshita's simultaneous Frobenius prescription and from $1$. All of $G_1$ also has zero localization there: its image under $T_1\hookrightarrow T_a$ lies in $G_a$ and the local $H^1$ injection holds at these places since they split on $T_a$. Denote the primitive actual class by $\eta_a=\kappa_{\mathfrak m,a}^W$ and its nonzero reduction by $\eta_1$. Write $F_{\mathfrak m}$ for the product of the degree-$p^a$ tame fields at the factors of $\mathfrak m$.

Take $n\ge a+d+1$ and a good degree-one prime $\mu$ with $N\mu\equiv1\bmod p^n$. Its CM Frobenius on $E[p^{n+1}]$ is to be $(u,u^{-1})$, with $u$ a Teichmüller unit different from $1\bmod p$. Its Kummer indices on $\pi,\bar\pi$ are respectively zero and primitive at depth $n$. Impose also $\mu_0=\psi(\mu)\equiv1\bmod\mathfrak m$, and that each marked $\lambda_0=\psi(\lambda)$ for $\lambda\mid\mathfrak m$ have index zero in $k_\mu^\times/(k_\mu^\times)^{p^n}$. These conditions are simultaneous. Prescribe the two CM coordinates independently of the ray modulo $\mathfrak m$, using the CRT at these pairwise prime moduli with the original $90$ modulus to fix the principal generator. Over the resulting abelian ray base, adjoining the radicals of $\pi,\bar\pi$ and the distinct $\lambda_0$ gives the full joint Kummer image: after reduction modulo $p$ a relation is ruled out by inflation-restriction with the nontrivial central cyclotomic scalar and by the respective distinct valuations over $K$. Nakayama gives the claim at depth $n$. The roots of unity of $K$ have order prime to $p$ and impose no further ray condition.

Let $F_\mu$ be the degree-$p^n$ subfield of $K(\mu)$. The last conditions ensure that every $\lambda\mid\mathfrak m$ splits in $F_\mu$. Conversely $\mu$ splits in $F_{\mathfrak m}$. At level $F_\mu$, form the full elliptic unit with all the additional nonzero markings at $\mu\mathfrak m$, perform all the tame derivatives $D_\lambda$ for $\lambda\mid\mathfrak m$, and descend to $F_\mu$ in $W_a$; call this $\eta_{\mu,a}$. The proof of derivative invariance from the primitive-derivative theorem applies here too: each $\lambda$ has trivial Frobenius on $F_\mu$, so deletion of $\lambda$ leaves exactly the old Euler operator on the remaining auxiliary fields. The extensions at distinct tame primes are disjoint over $K$, and the prime-to-$p$ residual character gives $H^0(F_\mu F_{\mathfrak m},W_a)=0$. Corestriction and the uniqueness of the descended derivative yield
$$
          \operatorname{Cor}_{F_\mu/K}\eta_{\mu,a}
                  =U_\mu\eta_a,\qquad
          U_\mu=1-\psi_p(\mathrm{Fr}_\mu)^{-1}(N\mu)^{-1}\in\mathbf Z_p^\times.
$$
Indeed one can first restrict both sides to $F_{\mathfrak m}$, where the norms commute with all $D_\lambda$ and the remaining group symbol $[\mathrm{Fr}_\mu]^{-1}$ acts trivially. This calculation uses the actual old norm. If $\mathfrak m$ is empty it recovers the norm in the original single-prime calculation.

For the $p$-only input write $k_{\mu,0}$ for the anticyclotomically divided unit over $F_\mu$, with the generator of the tame direction normalized by the primitive index of $\pi/\bar\pi$. The two-norm formula and the projection formula give
$$
 U_\mu^{-1}\operatorname{Cor}_{F_\mu/K}
          (D_\mu k_{\mu,0}\cup\eta_{\mu,a})
       =\kappa_\mu^u\cup\eta_a=-c[\mu_0]\cup\eta_a
                    \quad\hbox{in }H^2(G_{K,S\mathfrak m\mu},\bar T_a).       \tag{2}
$$
The precision $n-d\ge a$ allows the exact replacement of the first Kummer input. The only normalization of an elliptic cohomology class here uses $U_\mu$, a unit. [The two-norm identity and the exact Euler factor](2026-12-10-two-norm-conditions-isolate-a-single-prime-in-the-actual-robert-derivative.md).

## Compact frames and global separation

Choose primes $\mu_*,\mu_i$ with the same ray value at $90p^{n+1}\mathfrak m$ and the same preceding Kummer conditions. For $v_i=\psi(\mu_i)/\psi(\mu_*)$ the difference of (2) has the representative $-c[v_i]\cup\eta_a$. We define its compact lift as follows. At both places above $p$ take the local root of $v_i$ (its congruence is $1\bmod p^{n+1}$); the old residue-unit groups also have orders prime to $p$. At a factor of $\mathfrak m$ take the unique $p^a$th root congruent to one in the principal-unit group, since $v_i\equiv1\bmod\mathfrak m$. At $\mu_i,\mu_*$ take instead the unique local primitive of $\eta_a$, using $H^0=H^1=0$ for $W_a$ there; the dual residual noninvariance follows from $N\mu=1,\ u\ne1$ modulo $p$. These choices supply the relative cup, using complementary local zero conditions. Explicitly, write $v_i=dt_w$ in Kummer cocycles at the first set of places and $\eta_a=ds_w$ at the second. The local terms are $t_w\cup\eta_a$ and $-v_i\cup s_w$ respectively. Extension by zero from the open with $\mathfrak m\mu_i\mu_*$ inverted gives a class in $H_c^2(G_{K,S},\bar T_a)$. Define the row by pairing with $G_a$. Thus the local data specify actual lifts of the differences of (2). A different lift of an unrestricted class need not have the same values.

We check the separation argument at the additional ramification. For $x\in G_1$ the cup $\eta_1\cup x$ has class zero in $H^2(G_{K,S\mathfrak m},\mathbf F_p)$. Its localizations at $S$ vanish because the local fields at the finite places contain no $\mu_p$, and at $\mathfrak m$ they vanish by the imposed localization of $x$. The kernel of localization on $H^2$ with this coefficient is dual to the everywhere strictly trivial subgroup in $H^1(G_{K,S\mathfrak m},\mu_p)$. A Kummer representative in that subgroup has every finite valuation divisible by $p$, including those at the omitted primes. Class number one and $p\nmid6$ make it a global $p$th power. This proves the assertion without assuming that the full $H^2$ of the enlarged open vanishes.

Choose $b_x$ with $db_x=-\eta_1\cup x$. Applied to the unscaled cup $[v_i]\cup\eta_1$, the compact product computation of [the global separation formula](2026-12-10-auxiliary-norm-one-prime-units-separate-the-full-ordinary-selmer-group.md) gives the difference at the two Frobenius elements of
$$
           B_x(g)=b_x(g)-\frac{\alpha(g)\eta_1(g)x(g)}{\alpha(g)-1}.
$$
The additional local terms at $\lambda\mid\mathfrak m$ cancel exactly: subtracting $d(v_i\cup b_x)$ in the product leaves $-d(t_\lambda\cup b_x)$ there. The other places contribute as in the cited formula. Only the two oriented valuations $+1,-1$ of $v_i$ occur.

For a basis $x_1,\ldots,x_t$ of $G_1$, the adjacent entries in the common upper triangular representation are $\eta_1$ with weight $\alpha^{-1}$ and the $x_j$ with weight $\alpha$. Restriction to the kernel of the full abelian CM extension is injective on both blocks by the nontrivial central scalar. The $\eta_1$ entry is nonzero and the row of $x_j$ spans the full second block. Taking commutators of lifts of $(1,0)$ and $(0,e_i)$ therefore produces elements $z_i$ with central increments $e_i$. They fix every abelian ray over $K$ and all the prescribed radicals: on the kernel containing $\mu_{p^n}$ each Kummer character is abelian. Given an initial lift $g$ of the required ray and radical data choose degree-one primes for $g,gz_1,\ldots,gz_t$ in their common finite quotient. This gives the stipulated $\mu_*,\mu_i$ and the matrix of the unscaled evaluations modulo $p$ is the identity, up to the single chosen duality sign.

At precision $a$, $G_a[p]=G_1$ under the coefficient injection, by the vanishing of global $H^0(T/p)$. Cup compatibility on this subgroup uses the reduction of the same $\eta_a$ and the same local frames. Thus the unscaled rows annihilate no nonzero element of $G_a[p]$, hence no nonzero element of $G_a$. Their span equals $\operatorname{Hom}_A(G_a,A)$ by finite duality. The actual rows are exactly $-c$ times those rows, proving (1), including its indicated loss when $d>0$. The proof nowhere divides an unknown elliptic class by $p$.

Finally the usual Selmer group is a submodule of $G_a$, and its quotient by the $\mathfrak p^a$-Kummer image of the Mordell–Weil group is the usual Tate–Shafarevich subgroup at that level. Since $A$ is self-injective, every $A$-valued linear form on this quotient extends across $G_a$ after pullback. This proves the asserted detection of $p^d$ multiples on that quotient. The chosen auxiliary product and the number of separating evaluations can depend on the study prime and on its residual Selmer dimension. No bound on that dimension or on the rank of the detected quotient follows from (1).