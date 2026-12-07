# The two Hilbert lines and the finite local Kummer line at a tame CM prime

Use $E_j:y^2=x^3+37^j$ over $\mathbf Q$, $j=1,3,5$, with a sufficiently large good inert $p$ and $K=\mathbf Q(\sqrt{-3})$. Set $q=p^2$, $M=q-1$, $\Phi=K_p$, $\mathcal O=\mathcal O_\Phi$, $k=\mathbf F_q$, $F'=K(E_j[p])$ and $L=F'_p=\Phi(\pi)$ with $\pi^M=p$. The unique prime of $F'$ above $p$ is totally ramified over $\Phi$. Identify $\Delta=\operatorname{Gal}(F'/K)$ with $k^\times$ through the residual CM character $\psi_j$. Write $\chi=\operatorname{Teich}\psi_j$ and let $e_1,e_p$ be the two coefficient-extended character idempotents for $\chi,\chi^p$. Use the normalized complete tame logarithm coordinates $x,y$ of [the coupled integral lattice](2026-12-07-the-coupled-tame-logarithm-lattice-and-its-fifth-digit-test.md); use the actual $e_H$ norm to $F'$ on every inert ray. Multiplying both coordinates by an $\mathcal O$-unit preserves all divisibility statements.

## An explicit local Hilbert matrix

Put $b=p(p+1)$ and let $E_{\rm AH}(X)=\exp(\sum_{r\ge0}X^{p^r}/p^r)$ be the Artin–Hasse exponential. In the character space set $A=e_1 E_{\rm AH}(\pi)$, $B=e_1 E_{\rm AH}(\pi^{b-1})$, in additive tensor notation. Their logarithm coordinates satisfy
$$
 (x(A),y(A))=(1+p,1)+O(p^{p-2}),\qquad
 (x(B),y(B))=(0,p^2)+O(p^{p-2}).                                  \tag{1}
$$
These follow term by term from the defining logarithm, where exponents $p^r$ alternate between $1,p$ modulo $M$, and $b-1\equiv p\bmod M$. The determinant has valuation two; by the integral lattice formula these form an $\mathcal O$-basis. There is no $\chi$-torsion in the local units since the only possible $p$-power roots of unity are $\mu_p$, with character $\chi^{p+1}$.

Fix a primitive $\zeta_p\in L$. Denote by $[u,v]$ the additive local Hilbert symbol using this generator and a fixed Artin convention; its overall sign will have no effect. Write a superscript $(p)$ for Frobenius on the **external** $k$-coefficients. Up to this common sign, the matrix of $[u,v^{(p)}]$ in $(A,B)$ is
$$
                  c^{-p}\begin{pmatrix}0&1\\1&0\end{pmatrix},
            \qquad c^p=-c,\quad c\in k^\times.                    \tag{2}
$$

Here are details of the residue computation. The fixed field of $\ker(N_{k/\mathbf F_p})$ is $\Phi(\pi^{p+1})$ and contains $\mu_p$. Choose a power series representative $Z(X)$ of $\zeta_p$ of the form $1+X^{p+1}h(X^{p+1})$ with $\bar h(0)=c\ne0$: expand $\zeta_p-1$ in the uniformizer $\pi^{p+1}$. The residue of $(\zeta_p-1)^{p-1}/p$ is $-1$, so $c^{p-1}=-1$. Modulo $p$ the Laurent series $(Z(X)^p-1)^{-1}$ has just one strictly negative term, $c^{-p}X^{-b}$. Use [Vostokov's explicit reciprocity law](https://doi.org/10.1070/IM1979v013n03ABEH002077), in the normalization where the residue numerator is $d\log U\,\ell(V)-\ell(U)d\log(V^\Delta)/p$, with $\Delta$ the coefficient Frobenius and $X\mapsto X^p$, $\ell(U)=\log(U^p/U^\Delta)/p$. More explicitly, in [Benois, Theorem 1, pp. 6–7](https://www.math.u-bordeaux.fr/~dbenoua/Documents/vostokov-volume.pdf#page=7), take $L_0=\Phi$, $n=1$, $\pi_L=\pi$, $a(X)=U$, $b(X)=V$, $\zeta_{p^n}(X)=Z(X)$. The exponent is $\operatorname{Tr}_{\Phi/\mathbf Q_p}\operatorname{Res}_{X=0}(((Z^p-1)^{-1}+1/2)(d\log U\,\ell(V)-\ell(U)d\log V^\Delta/p))$ modulo $p$. The inverse is in the $p$-adically completed Laurent series ring, so its reduction used above is the inverse of the reduced series. The regular half term has zero residue here. For $U=E_{\rm AH}(tX^i)$, $V=E_{\rm AH}(uX^j)$ with Teichmüller $t,u$, the numerator is
$$
 \sum_{r\ge0} i t^{p^r}u X^{i p^r+j-1}dX
 -
 \sum_{r\ge1} jtu^{p^r}X^{i+jp^r-1}dX .
$$
For $i,j\in\{1,b-1\}$ neither diagonal contributes to degree $b-1$, and the off-diagonal contributes only the first $r=0$ term. Take the residual field trace to $\mathbf F_p$. For the ordered $(A,B^{(p)})$ average the trace of $c^{-p}t u^p$ with weights $t^{-1}u^{-p}$ over $t,u\in k^\times$. This leaves $c^{-p}$. For $(B,A^{(p)})$ the leading multiplier is $b-1=-1$ in $k$; the conjugate term of the field trace leaves $-c^{-1}=c^{-p}$. This proves (2).

## Reciprocity for a genuine global root

Let $U$ be the actual normalized norm of the smoothed original elliptic unit and suppose $e_\chi U=p^m w$ in $(\mathcal O_{F'}^\times/\mu)\otimes\mathcal O$. In particular $m=3$ is permitted under the original infinite-usual-primary hypothesis. The mod-$p$ full Kummer classes of $w$ and $w^{(p)}$ can be used, since neither $\chi$ nor $\chi^p$ occurs in $\mu(F')[p^\infty]$. At every finite place away from $p$ both unit Kummer classes are unramified, so their Hilbert symbol vanishes there. The field contains $\mu_p$ and has a single place above $p$. Global reciprocity therefore gives
$$
 [\mathrm{loc}_p w,(\mathrm{loc}_p w)^{(p)}]=0.                    \tag{3}
$$
This argument applies reciprocity to a global unit root. Dividing an identity for the original mod-$p$ symbol by $p^{2m}$ would not establish (3).

There is a second, characteristic-zero constraint. The Dirichlet unit lattice of $F'$ has $\mathcal O$-rank one in the nontrivial character $\chi$, since the complex archimedean places form the regular $\Delta$-orbit. Moreover $F'/\mathbf Q$ is Galois and has a single $p$-adic place. The local involution $\phi$ fixing $\pi$ and inducing Frobenius on $\Phi$ is thus a global automorphism of $F'$. It conjugates $\sigma_t$ to $\sigma_{t^p}$. The composite of this field involution and the external coefficient Frobenius is semilinear on the global rank-one $\chi$-lattice, and fixes both local basis vectors $A,B$. On any nonzero global $w$ it acts by an $\mathcal O$-unit times $w$. Consequently if $\mathrm{loc}_p w=aA+dB\bmod p$ is nonzero, its projective ratio belongs to $\mathbf P^1(\mathbf F_p)$. Formula (2) in (3) now gives
$$
                               a d=0.                               \tag{4}
$$
Indeed $a d^p+a^p d=0$ and the ratio is rational over $\mathbf F_p$. In the original case $m=3$, (1) identifies
$$
 a={x\over(1+p)p^3}\bmod p,\qquad
 d={y-x/(1+p)\over p^5}\bmod p .                                  \tag{5}
$$
Thus if both initial lattice tests succeed, a nonzero third digit of $x$ together with a nonzero fifth digit of $x-(1+p)y$ already rules out a global third root.

## The actual finite local line

In the same character coordinates the finite local Kummer line for the good CM curve is precisely $kB$. To see its ramification directly, take a base formal point $P$ with parameter of $\Phi$-valuation one, and choose $V$ with $[p]V=P$. Its parameter has $\Phi$-valuation $1/q$, by the height-two multiplication polynomial (equivalently use the Lubin–Tate coordinate). The group $\operatorname{Gal}(L(V)/L)$ is $E[p]$: the mod-$p$ Kummer of $P$ over $\Phi$ is nonzero, restricts injectively over the prime-to-$p$ field $L$, and the nontrivial additive image is stable under the full tame scalar group $k^\times$. In normalized valuation on $L(V)$, the valuations of $\pi$ and the parameter $t(V)$ are $q$ and $M$. This normalization is justified because their valuation ratio already forces total ramification of degree $q$ over $L$. Thus $z=\pi/t(V)$ is a uniformizer. For a nonidentity translation $\sigma$ by a $p$-torsion point, $v(t(\sigma V)-t(V))=q$, since translation by its parameter changes $t(V)$ by a unit times that parameter. Consequently $v(\sigma z-z)=q+q-2M=2$: every nontrivial cyclic quotient has upper ramification break one.

For comparison, a unit with first nonzero level $i$ prime to $p$, $0<i<b$, has Kummer break $b-i$. Indeed if $u=1+c\pi^i+\cdots$ and $\alpha^p=u$, then $v_L(\alpha-1)=i/p< v_L(\zeta_p-1)$. The extension has degree and ramification index $p$. Choose integers $a_0,d_0$ with $a_0i+d_0p=1$ and form its uniformizer $(\alpha-1)^{a_0}\pi^{d_0}$. For the translation $\alpha\mapsto\zeta_p\alpha$ the quotient of this uniformizer by its conjugate differs from one by valuation $b-i$; here $p\nmid a_0$. This gives the asserted break. On each residual eigencomponent the first nonzero level is $1$ for a nonzero $A$-component and $b-1$ for the $B$-line: the leading Artin–Hasse terms are units in their respective graded eigenspaces (apply the tame projector with coefficients extended to $k$). Pairing $E[p]$ with a torsion generator identifies its nontrivial cyclic Kummer quotients with the scalar unit extensions, so break one selects $B$.

## The fourth digit for the original two rank-two curves

Write $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_j/\mathbf Q)$. For the actual normalized global smoothed elliptic unit in the basis (1) put
$$
              \operatorname{loc}_p(e_\chi U)=a_U A+d_U B.
$$
For every sufficiently large inert $p$, if $s\ge1$, then
$$
                 v_p(a_U)\ge s,\qquad v_p(d_U)\ge s-1.             \tag{6}
$$
In particular for $j=1,3$ infinite usual $\Sha(E_j/\mathbf Q)[p^\infty]$ requires
$$
           x,y\in p^4\mathcal O,\qquad x-(1+p)y\in p^5\mathcal O. \tag{7}
$$
Thus failure of either fourth-digit vanishing implies finiteness of the whole usual primary group. This argument for (6) and (7) uses the finite Kummer line above and does not require an explicit Hilbert matrix.

Here are the global details. Distinguish $\psi=\psi_j\bmod p$ from the Kummer-unit character $\xi=\psi^p$. With the CM action $E[p]=k(\psi)$ and $\mu_p=k(\psi^{p+1})$ after extension of coefficients, the unit interpretation of $E[p]$ is $(\mu_p\otimes_{\mathbf F_p} k)\otimes_k k(\psi^{-p})$. Restriction to $F'$ has no higher $\Delta$-cohomology and gives $H^1(K,E[p])=(F'^\times/F'^{\times p}\otimes k)^\xi$. External coefficient conjugation interchanges this with the $\chi\bmod p=\psi$ constituent used for (1). It preserves both low and high ramification subspaces. Complex conjugation on $\operatorname{Sel}_p(E/K)$ is $k/\mathbf F_p$-semilinear, and descent across the quadratic extension identifies its invariant part with the usual group over $\mathbf Q$; thus $\dim_k\operatorname{Sel}_p(E/K)=s$.

Let $\mathcal V^\xi$ be the virtual units, i.e. the $\xi$ component of classes with all valuations divisible by $p$. The exact sequence of units and ideal classes gives $\dim_k\mathcal V^\xi=1+r$, where $r$ is the $k$-dimension of the residual $\xi$-class group. The ramification away from $p$ of the Kummer extension of a virtual unit is trivial. If a virtual unit is locally trivial at $p$, its Kummer extension is everywhere unramified. Conversely every unramified Kummer class on this constituent splits at the unique prime above $p$: that prime has class of order dividing $M$ since its $M$th power is $(p)$. The space of all unramified Kummer characters on this constituent has dimension $r$, by class field theory and the reflected character $\psi^{p+1}\xi^{-1}=\psi$, whose class group has equal dimension by coefficient Frobenius. This proves
$$
               \dim_k\operatorname{loc}_p\mathcal V^\xi=1 .        \tag{8}
$$
At $v\nmid p$ of good reduction, the finite Kummer condition is the unramified condition. At the finitely many bad places the groups $E(K_v)/p$ are zero for all sufficiently large $p$. In fact $H^1(K_v,E[p])=0$ there for sufficiently large $p$: the local Euler characteristic away from $p$ and Tate duality reduce this to $E(K_v)[p]=0$. At $p$, the valuation line contributes nothing to $\xi\ne1$. The Selmer group thus lies in $\mathcal V^\xi$ after restriction. Its kernel of localization at $p$ injects into $\operatorname{Hom}_\Delta(\operatorname{Cl}(F')/p,E[p])$, of dimension $r$, since the corresponding extensions over $F'$ are everywhere unramified.

The character is faithful on $\mu_6$, so passing to the relative class group for $F'/F'^{\mu_6}$ leaves this component unchanged. [De–Majumdar–Mondal, Theorem 3.2](https://arxiv.org/html/2412.13022v1#S3.Thmtheorem2) gives $r\le s\le r+1$. By [the integral finite Gras comparison for this very smoothing, (5) and (8)](2026-12-07-twelve-independent-elliptic-unit-directions-at-every-inert-depth.md), write $e_\chi U=p^\ell v$ with $v$ a generator of the global unit line, where $\ell$ is the length of the corresponding class group component. Taking the normalized prime-to-$p$ norm from $K(\mathfrak f p)$ to $F'$ identifies the two components, since every invariant ideal class is the norm-extension average on its $p$-primary part. We have $\ell\ge r\ge s-1$. For $\ell\ge s$, (6) follows immediately. For $\ell=s-1$, one has $r=s-1$, so localization of the Selmer group is nonzero. It lies in the finite local line and consequently spans the one line in (8). The image of $v$ modulo $p$, including a possible zero image, therefore has vanishing low coordinate $a$ in (1). This proves (6). The finite line uses the base local curve, whose reduction has order $(p+1)^2$ over $k$, prime to $p$, so its entire finite Kummer image is furnished by the formal points used above.

For $j=1,3$, rank at least two and root number $+1$ give $s\ge4$ under infinite usual primary group, by the Kummer sequence and the $p^\infty$-parity theorem. Applying (1) and (6) gives (7). In the rank-zero auxiliary case $j=5$, one has $s=0$ for all sufficiently large $p$ by analytic rank zero and finiteness of its usual Tate–Shafarevich group. Then $r=\ell=0$. The component of $U$ is a global generator, and its reduction generates the nonzero line (8). That line cannot be the finite Kummer line, by the same good- and bad-place conditions, since this would provide a nonzero Selmer class. Equations (2)–(4) select the other axis $kA$. In the original coordinates, $x,y$ are units and $x-(1+p)y\in p^3\mathcal O$ for this auxiliary curve.

All the ranks in this comparison are ranks of the complete Kummer or class group constituents. The $j=5$ auxiliary and $j=1,3$ targets use distinct finite characters at $37$. The nonzero low coordinate for $j=5$ alone provides no horizontal lower bound on the two target low coordinates.
