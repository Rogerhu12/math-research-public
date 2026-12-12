# Two digits of the short equation suffice for the mixed angular test

Use the notation and the reciprocity convention of [the two divided derivatives formula](R2119-two-divided-derivatives-for-the-first-full-precision-angular-test.md). In particular $q=p^2$, $e=q-1$, $e_2=qe$, $s=q(q+p)$, $K=2s-s/p$, $A=T^{e^2}$, $V=(\alpha T)^q$ and $\mathcal F$ has multiplication series $M(T)=pT-T^q$. Write
$$
 d=\alpha-\alpha^p,\qquad N=\alpha^{p+1},\qquad D=T\partial_T,
 \qquad \operatorname{tr}=\operatorname{Tr}_{\mathbf F_q/\mathbf F_p}.
$$
Here $\alpha$ is Teichmüller of nonrational residue, and we use the same letter for its residue. Fix the primitive parameter $\pi$ of order $p^2$ in this coordinate, and the same primitive root of unity throughout.

**Theorem (proved).** For every product $f$ of the $f_m$ of [the angular theorem](R2119-a-full-precision-hilbert-measure-condition-already-at-cartan-depth-one.md) with integral exponents, the weighted self-pairing
$$
 S_E(f,f;\alpha)=\sum_{\beta\equiv\alpha\bmod p}
       \frac{\alpha-\bar\alpha}{\beta-\bar\beta}
           [f(P),f(\beta P)]_{p^2}\pmod{p^2}
$$
on a rational good supersingular short equation depends only on that equation modulo $p^2$. Here $P$ corresponds to $\pi$, the sum is over labels modulo $p^2$ and brackets mean Hilbert exponents. This applies in particular to $f=f_2^2 f_3$.

## 1. Variations of the second input

For two possibly different rational equations use the same parameter, labelling and root for the two inputs, and denote the resulting pairing by $S(F,G;\alpha)$, where $F,G$ are the normalized input series. The proof of the two divided derivatives formula applies unchanged. The separate rational leading constants pair trivially as there, and the distribution is used on the second input alone. Inversion of the labels gives
$$
 S(F,G;\alpha)=-N S(G,F;1/\alpha).                              \tag{1}
$$
Indeed simultaneous multiplication of the labels by $\beta$ acts on the root by $\beta\bar\beta$, and
$d(1/\alpha)/d(1/\beta)=(d(\alpha)/d(\beta))(\beta\bar\beta/N)$ with $d(z)=z-\bar z$.

By [the three digits theorem](R2119-three-lifting-digits-suffice-for-the-mixed-angular-test.md) it suffices to vary a short equation $y^2=x^3+a x+b$ modulo $p^3$. Write
$$
 \partial=6b\partial_a-\tfrac43 a^2\partial_b,\qquad
 \beta_0=[X^{p-2}](X^3+a X+b)^{(p-1)/2}\bmod p .
$$
The two directions $\partial$ and $(4a,6b)$ are a basis since the discriminant is a unit. Scaling by $u\in1+p^2\mathbf Z_p$ leaves the torsion labels unchanged. More precisely the strict parameter changes by $t_{uE}(T)=u^{-1}t_E([u]T)$, and the functions are invariant under the isomorphism of short equations. Thus it suffices to treat
$E'=E+p^2 z\partial$ in coefficient notation, allowing another such scaling of $E'$ below. Put $c=-z\beta_0\bmod p$, and suppose $c\ne0$ as the other case is already proved. Nonvanishing of $\beta_0$ and $\partial\mathcal H=\beta_0$ modulo $p$ for the Hasse coefficient $\mathcal H$ are recalled in [the rational residue-disk theorem, §1](R2119-the-zero-digit-determinant-is-constant-on-every-rational-supersingular-disk.md).

Let $t,t'$ be the two strict parameters, and $w_E(t)dt$ the elliptic invariant differential. We claim that after the indicated scaling
$$
 \begin{split}
    w_E(t)(t'-t)/p &\equiv cT^p &&\pmod{p,T^{pq}},\\
    t' &\equiv t_E(\mathcal F(T,-cT^{pq})) &&\pmod{p,T^{q^2}} .
 \end{split}                                                      \tag{2}
$$
In the first formula one truncates before dividing. Indeed the coefficient induction of the three digits theorem, with one digit less in the input, gives $t'-t=0$ modulo $(p^2,T^p)$ and $(p,T^{pq})$. The degree-$p$ coefficient of $(t'-t)/p$ reduces to $c$ by comparing $t_E(M)=[p]_E(t_E)$ through degree $p$ modulo $p^3$. In that comparison $[t^p][p]_E\bmod p=\mathcal H$, also as a polynomial in the short coefficients, by the formal logarithm identity for multiplication by $p$. For the latter identity the coefficient is congruent to $p[t^p]\log_E(t)$ since the lower nonlinear terms of $[p]_E$ have coefficients divisible by $p$. The coefficient of the invariant differential at $t^{p-1}$ is the Hasse coefficient by Cartier.

The difference of the two parameter maps in the elliptic law, divided by $p$ and reduced through degrees $<pq$, is a homomorphism to the additive law in this range, since the target laws agree modulo $p^2$. It equals $w_E(t)(t'-t)/p$ by the differential of subtraction. The series $T^p,T^q$ are additive to this precision since the first nonlinear degree of $\mathcal F$ is at least $q$ by Teichmüller scaling. Subtracting them successively leaves zero, since a first nonzero monomial must have degree a power of $p$. Scaling by $u=1+p^2 v$ changes the coefficient of $T^q$ by $-v$ and preserves the coefficient at $T^p$, since $[p^2]T/p\equiv -T^q$ modulo $(p,T^{pq})$ with the same truncation convention. This proves the first formula in (2).

For the second, the reduced formal difference in the source law between $t_E^{-1}\circ t'$ and the identity is an endomorphism starting at degree $pq$. Its first coefficient is $-c$ by the same multiplication equation in degree $pq$ modulo $p^2$. On the left the only contribution from $t'-t$ is $-pc$, by substitution of $-T^q$ in the terms divisible by $p$. Terms of index at least $pq$ have no effect there since $M(T)^i$ has coefficient divisible by $p^2$ in degree $pq$ for $i\ge pq$. On the right the coefficient is $p[T^{pq}](t'-t)$ modulo $p^2$, by the differential of $[p]_E$ and its reduction $-t^q$. The series $-cT^{pq}$ is itself an endomorphism after reduction, since the law is rational and $-c$ is a residue scalar. The next possible initial degree is $q^2$. This proves (2).

Denote by $G,G'$ the normalized series of $f$ on $E,E'$, and put
$$
   L_G=DG/G,\qquad g_i=[T^i]L_G\bmod p,
   \qquad g_0=\operatorname{ord}_T G\bmod p .
$$
The first input $F$ below can be either $G$ or $G'$. Its logarithmic derivative $L_F$ has the same reductions $g_i$ through all $i<pq-1$ by (2). We will use
$$
 [T^{pi}]L_F\equiv[T^i]L_F\pmod p,\qquad
 [T^{2p^j}]L_F\equiv0\pmod{p^j}.                                  \tag{3}
$$
Indeed $[T^2]L_F=0$, and the logarithmic derivative of a rational integral unit satisfies the ghost-component congruence at $ip^j$ and $ip^{j-1}$ modulo $p^j$. This follows by factoring the unit into $(1-T^n)^{b_n}$ with $b_n\in\mathbf Z_p$, successively cancelling its leading coefficients. The same applies to $G$.

Through degrees $\le\lfloor K/q\rfloor<pq-1$ we have
$$
  \log(G'/G)=p B+p^2 C,\qquad
       B=\hat c T^{p-1} L_G,                                      \tag{4}
$$
with $\hat c$ any rational integral lift and $C$ integral in this range. This follows from (2) and the chain rule, since $w_E(t)dt/dT$ is the invariant differential coefficient of the source law and is one modulo $p$ as in the three digits theorem. Before the optional scaling, for $4\le i\le p-3$ even,
$$
              [T^i]C=z\partial g_i/i\pmod p .                     \tag{5}
$$
Here $\partial g_i$ means differentiation of the low integral expression on the short equation before reduction. This follows from the exact additive expansion through these degrees, since the strict Lubin–Tate logarithm equals $T$ to degrees $<q$. A final scaling by $1+p^2v$ could add $v g_i$ in (5). We address this scaling explicitly in §5. Both $B$ and $C$ have zero constant and degree-two terms and are even.

## 2. Residue denominator and a low monomial

Write $Y=Z_2-1$, $x=T^{p+1}$ in the denominator series of the divided derivatives formula, and let $\eta=[x^p]\bar Y$, $\gamma=\eta^{-1}$. We have $\eta^p=-\eta$ by raising $\zeta_{p^2}$ to $p$ and using the cyclotomic polynomial at the first level in $\lambda=p\pi-\pi^q$, $\lambda^e=p$. In particular $\gamma^p=-\gamma$. For use below put
$$
 U=\bar Y^\varphi,\qquad
 \mathcal L(U)=\sum_{i=1}^{p-1}(-1)^{i-1}U^i/i .
$$
The superscript $\varphi$ acts on coefficients. Then for some $b_0\in\mathbf F_q$,
$$
  \mathcal L(U)= -\eta x^p-\eta x^{q-p+1}+b_0x^q+O(x^{q+2}).       \tag{6}
$$
Indeed Teichmüller inertia acts on $x$ by every $r\in\mu_{p-1}$, and on the root by the same power $r$. Thus $1+U(rx)=(1+U(x))^r$ in this range modulo $p$, since the parameter precision is below $e_2$. The difference between $\mathcal L((1+U)^r-1)$ and $r\mathcal L(U)$ starts at $U^p$, which through $x^{q+1}$ contributes only at $x^q$. Thus outside $q$ only powers congruent to one modulo $p-1$ occur. In the indicated range starting at $p$ they are $p+j(p-1)$, $0\le j\le p-1$. Below $q-p+1$ the expansion of $Y$ involves only multiples of $p$, by raising to $p$ and comparing with the expansion of $\zeta_p$ in $\lambda^{p+1}$ modulo $\pi^{e_2}$. This leaves only the leading term there. At $x^{q-p+1}$ the coefficient is that of $U$ itself. To compute it, compare
$$
              (1+Y(\pi))^p=\zeta_p
$$
through $x^{q(p-1)+p}$ at $x=\pi^{p+1}$. In this range $p=x^{q(p-1)}$ up to a relative error of order $x^{(p-1)e}$, and $\lambda^{p+1}=x^q(1-p x^{-(p-1)})^{p+1}$. The first correction in the latter has degree $q(p-1)+q-(p-1)>q(p-1)+p$. On the right the coefficient in question is zero, as the exponent is not divisible by $q$. On the left the contributions are $[x^{q-p+1}]U$ and $\eta$ from $pY$. All mixed terms of $Y^p$ with a factor $p$ have degree at least $q(p-1)+q$ after accounting for it. Coefficient carries from lower degrees on either side cannot enter from $x^p$, as after removing one the lower pure powers start at $x^q$. This proves (6).

The reciprocal $\mathcal R$ in the formula equals $\gamma T^{-s}+O(1)$ modulo $p$ by the three digits theorem. Modulo $p^2$ its terms below $-s$ come from the second part of its definition,
$$
    -p\sum_{i=1}^{p-1}\frac{(-1)^{i-1}}i\bar Y^{pi-2q}.
$$
In a coefficient against $L_F$ at any multiple of $p$, contracting all exponents by $p$ replaces this part divided by $p$ by
$$
                -\mathcal L(U)U^{-2p}                              \tag{7}
$$
against $L_F\bmod p$, by (3). The leading coefficient of $U^{-2p}$ is $\eta^{-2}=\gamma^2$, at degree $-2s/p$ in $T$, and its first possible relative correction is $x^q$ since $U$ below $x^{q-p+1}$ involves only multiples of $p$.

For each term of the second-input variation $S(F,G';\alpha)-S(F,G;\alpha)$ we calculate the reduction after multiplying by $d/(p\gamma c)$. In particular a raw residue $p\gamma c X$ contributes $\operatorname{tr}(d X)$, and one of the form $p\gamma c X/d$ contributes $\operatorname{tr}(X)$. We will verify the required divisibility as we go. In the mixed-order part first treat the single low term $\hat c [T^0]L_G\,T^{p-1}$ of $B$. Realize its contribution using the second input
$$
                 1+p\hat c [T^0]L_G\,(\alpha\lambda)^{p-1}.
$$
Its higher logarithm terms affect none of the residues, since the possible $p^2 C$ correction here starts at $2p-2>p+1$. In the residue formula this input can be represented by
$$
  1+\hat c [T^0]L_G\,\alpha^{p-1}T^{s-2q}W_0^{e+p-1},
  \quad p=\pi^{e_2}W_0(\pi)^e,\quad
          \lambda=-\pi^q W_0(\pi),\quad W_0=1-AW_0^e .
$$
The corrected logarithm through $K$ is just this nonconstant term since $2(s-2q)>K$, and its substituted derivative in the other numerator term starts after $K$. The normalized result is
$$
 \operatorname{tr}\left(d\alpha^{p-1}g_0
              (g_{q+1}+g_{q+2p-1}+2g_{3q-1})\right).                \tag{8}
$$
For details, the $Y^{-q}$ term of $\mathcal R$ uses $[T^{2q}]L_F$, zero modulo $p^2$ by (3). Its first possible relative correction modulo $p^2$ is at least $T^{q(p+1)}$, since $Y$ has no term strictly between $x^p$ and $x^{2p}$. In (7) we need total positive degree at most $(2s-(s-2q))/p=pq+q+2p$ after extracting the denominator monomial, or at most $q+1$ in $x$. The first two terms of (6) then pair with indices $p(q+1)$ and $q+2p-1$ of $L_F$, respectively. The $x^q$ coefficient pairs with $2p$ and vanishes. The first relative correction in $U^{-2p}$ is too late after including the leading $x^p$ of the logarithm. Finally $W_0^{e+p-1}=1+2A+O(A^2)$ modulo $p$. This correction uses only the leading term of the second reciprocal part, $p\gamma T^{-K}$, since $K-(s-2q)-e^2=3q-1<q(p+1)$. This proves (8).

## 3. The other mixed-order residues

In all remaining appearances of $B$ write $B_*=\hat c T^{p-1}(L_G-[T^0]L_G)$. Formula (4) in the mixed-order numerator gives, through the required precision,
$$
  pB_*(V)-B_*(V^p)-p C(V^p)-p A (D B_*)(V) .
$$
Indeed the $A^2$ term of the change is divisible by $p$ and starts above $s$, and one needs $C$ only through degree $p+1$. The last displayed term has degree at least $e^2+(p+3)q>s$, so has no effect. The normalized residues are
$$
\operatorname{tr}\left(d\sum_{i=4}^{q+1}
                  \alpha^{p-1+i}g_i g_{q+1-i}\right),              \tag{9}
$$

$$
-\operatorname{tr}\left(d\sum_{t=4}^{p+1}
                  \alpha^{p(p-1+t)}g_t g_{q-1+p(2-t)}\right),       \tag{10}
$$

$$
-\operatorname{tr}\left(d\sum_{t=4}^{p-3}
                  \alpha^{pt} ([T^t]C/c) g_{p+1-t}\right).         \tag{11}
$$
All sums of input coefficients in what follows can be taken over even indices. For (9) the remaining index is $q(q+1-i)$ before (3). For (10) the degree $r=pq(p-1+t)$ exceeds $s$ and the largest $t$ with $r\le K$ is $p+1$. In (7) we need the logarithm through degree $2s/p-r/p=q(p+3-t)$, below the second term of (6). Thus only the leading coefficient $\gamma$ occurs and the index left is $p(q-1+p(2-t))$, giving (10). For (11) the remaining index before (3) is $pq(p+1-t)$. The term $t=p-1$ vanishes by $g_2=0$, and $t=p+1$ vanishes by $\operatorname{tr}(d N)=0$.

## 4. The two divided derivatives

Write $H_j(S)=j B_j(S)$ where $B_j$ is the divided derivative of $G$ from the two divided derivatives formula. By (2), with bars on reduced series suppressed, for $j=q-2,q-p-1$ one has
$$
       B_j'(S)-B_j(S)=-c S^{pq}H_{j+1}(S)
                \quad\text{through degree }s-qj\text{ modulo }p . \tag{12}
$$
The prime in this formula means the series for the changed equation. To justify it, the relative precision needed for $G$ is at most $s-qj+j+1<q^2-1$. Modulo $p$ the changed function is $G(\mathcal F(T,-cT^{pq}))$ in this range, since the special equations agree. In the coefficient of $U^j$ after $T=\mathcal F(S,U)$ the shift $-cT^{pq}$ can be replaced by $-c S^{pq}$ since $j<pq$. By associativity this shifts $U$ in the law. The derivative of the law in its second argument is one modulo $p$ by its invariant differential. Hence through shift degree two this is ordinary translation of $U$. For explanation at the divided logarithm, take the logarithmic derivative in $U$ and extract $[U^{j-1}]/j$ as in the two divided derivatives formula. The coefficient of shift degree one is $H_{j+1}(S)$ and that of degree two is $(j+1)H_{j+2}(S)/2$. The latter is zero for $j=q-p-1$ and too late for $j=q-2$. In general a term of shift degree $i$ has pole order at most $j+i$ in $S$ before multiplying by $S^{ipq}$, by the integral logarithmic derivative expansion. Thus every term of shift degree at least three is too late. This proves (12).

The normalized contribution of the term $-pJ_\alpha$ is therefore
$$
 \operatorname{tr}\left(
     \alpha^p[T^{2q}]L_F(T) H_{q-1}(\alpha T)
      -\alpha^p[T^{q+p}]L_F(T) H_{p-1}(\alpha^p T)\right).         \tag{13}
$$
For the second term first take index $(p+1)q$ with $H_{q-p}$, and then use $H_{q-p}=H_{p-1}^p$ in characteristic $p$ by Cartier invariance of a logarithmic differential in $U$, followed by (3).

Here are the two terms of (13), with their respective signs,
$$
\operatorname{tr}\left(
    (\alpha^{p+2}-\alpha^p)g_0g_{3q-1}
       -\sum_{t=0}^{2p} t^{p-2}\alpha^{p(t+1)}g_tg_{2p-t}\right),   \tag{14}
$$

$$
\operatorname{tr}\sum_{t=0}^{p+1}
        \left(\alpha^{2p-1+t}g_t g_{q-1+p(2-t)}
             -\alpha^{p+t}g_{p(t+1)-1}g_{p+1-t}\right).            \tag{15}
$$
To verify these expansions, one has
$$
 H_j(S)=[U^{j-1}]\sum_{n\ge0}g_n\mathcal F(S,U)^{n-1}
                  \pmod p .
$$
Through the total degrees needed for (13), namely at most $3q-1$ for the law,
$$
 \mathcal F(S,U)=S+U+\sum_{a=1}^{p-1}
                 \frac{(-1)^{a-1}}a S^{q-pa}U^{pa}\pmod p .        \tag{16}
$$
For example use the source logarithm $z(T)=T-T^q/(p(1-p^{q-1}))+\cdots$, supported on degrees $1$ modulo $e$. At degrees $2e+1,3e+1$ its coefficients are divisible by $p$, as follows by comparing $z(M(T))=p z(T)$ there. Indeed the only possible nonlinear substitutions from $T^q$ use one or two factors $-T^q$ and all other factors $pT$, and from degree $2e+1$ at most one factor $-T^q$. On solving $z(\mathcal F)=z(S)+z(U)$ the interactions of one or two higher terms in the $q$th power are divisible by $p^2$ before division by $p$. This proves (16) by the binomial coefficients at $pa$.

For $H_{p-1}$ the nonlinear part of (16) is invisible. The coefficient $\binom{n-1}{p-2}$ is $-1$ for $n\equiv0$, $+1$ for $n\equiv-1$ and zero otherwise, modulo $p$. This includes $n=0$ by the geometric expansion. Taking $n=pt$ and $n=p(t+1)-1$ respectively and applying (3) gives (15).

For $H_{q-1}$, using just $S+U$ gives $\binom{n-1}{q-2}$, contributing only at $n=0,q-1,2q,3q-1$ among even indices in range. The middle two terms disappear by (3). A single nonlinear term can occur only for $n=pt$ by the last base-$p$ digit in the binomial expansion of $(S+U)^{n-2}$ together with the factor $n-1$. Its coefficient at $U^{q-2}$ after removing the power of $S$ is
$$
 -[u^{p-1}](1+u)^{t-1}\sum_{a=1}^{p-1}(-1)^{a-1}u^a/a
      =-\frac d{dt}\binom{t-1}{p-1}=-t^{p-2}
$$
as a polynomial identity over $\mathbf F_p$. Here one uses
$(1+U)^{pt-2}=(1+U^p)^{t-1}(1+U)^{p-2}$ modulo $p$. With two nonlinear terms the last digit requires $n\equiv1,2\bmod p$, when $\binom{n-1}2=0$. With three only $n\le2$ is possible and the product has a factor $g_2$. Higher counts cannot enter. This gives (14).

## 5. The cancellations away from the edges

For any expression $Z(\alpha)$ already inside the residue field define
$$
     \operatorname{Sym} Z=Z(\alpha)+N^2 Z(1/\alpha),\quad
     T_i=\operatorname{tr}(\alpha^i),\quad
     E_*=T_1+T_{2p+1},\quad Z_*=T_{2p-1}+T_3 .
$$
All the displayed reductions (8)–(15) are identical for the two choices of first input by (2), (3) and the reductions of the indicated indices. By (1) the desired full variation multiplied by $d/(p\gamma c)$ is the sum of their symmetrizations, since $d(1/\alpha)=-d/N$. In (14) the initial difference cancels under this operation. The sum cancels by replacing $t$ by $2p-t$, which reverses $t^{p-2}$ and matches the powers under inversion.

Write the additive coefficients as in [the zero-digit theorem](R2119-both-zero-digit-coordinates-and-the-divided-hurwitz-slope.md),
$$
 X(z)=z^{-2}+\sum_{i\ge4}(i-1)G_i z^{i-2},\qquad
 I_i=6\sum_m n_m((m+1)^i+(m-1)^i-2-2m^i)
$$
for $f=\prod f_m^{n_m}$ and even $i$. For $4\le i<e$ the actual logarithmic derivative is $[T^i]L_G=I_iG_i$, by the additive expansion and the source logarithm. Here $I_i\bmod p$ depends only on $i\bmod p-1$ and vanishes when $i\equiv2\bmod p-1$. We use the rational Kronecker transposes of [R1763](R1763-original-supersingular-Cartier-Kronecker-moments-and-four-marked-CM-Hasse-digits.md) and their extensions in [the supersingular CM vector theorem, §2 and §4](R2119-a-supersingular-symbol-annihilating-every-inert-cm-orbit.md), including its torsion-pole boundary references. In particular for even $4\le t\le p-3$,
$$
 g_{p(t+1)-1}
       =\beta_0^{-1} I_t(\partial G_t/t+\theta G_t)\pmod p .        \tag{17}
$$
Indeed R1763 (6) uses its index $2$ and exponent $t$ here, so its kernel is $K_{t,1}=-\partial G_t/t-\theta G_t$.

In (10), (11), (15) consider $4\le t\le p-3$, and put $v=p+1-t$. The indices $q-1+p(2-t)=p(v+1)-1$ and $p(t+1)-1$ are covered by (17). Use (5), $z/c=-1/\beta_0$, and move $p$th powers of $\alpha$ through the trace. For the part without the additional scaling, the sum for these indices reduces to
$$
 \operatorname{tr}\sum_t\frac{I_t I_v}{\beta_0}
        \left(\alpha^{p+t}G_t\frac{\partial G_v}{v}
                    -\alpha^{t+1}\frac{\partial G_t}{t}G_v\right).
$$
In detail (10) contributes $-(\alpha^{2p-1+t}-\alpha^{p+t})g_t g_{q-1+p(2-t)}$ inside the trace, while (11) contributes
$(\alpha^{p+t}-\alpha^{t+1}) I_t(\partial G_t/t)g_v/\beta_0$. Combining with (15) cancels both appearances of $\theta$. Symmetrization kills the displayed sum by $t\leftrightarrow v$. The extra scaling in (5), if present, contributes a fixed multiple of
$\operatorname{tr}\sum_t(\alpha^{p+t}-\alpha^{t+1})g_tg_v$, which cancels by the same exchange.

It remains to treat (9) away from its exceptional indices. The symmetrized version can be read by temporarily including the index $i=0$. Put
$$
       P=\sum_{i=0}^{q+1} \alpha^{i-1}g_i g_{q+1-i}.
$$
Then $P(1/\alpha)=P(\alpha)$ by reversing the index, so that
$\operatorname{Sym}\operatorname{tr}(d\alpha^p P)=-\operatorname{tr}(d^2 P)$.
Except at $0,2,p+1,q-p,e,q+1$, the summands of $P$ cancel with their Frobenius transposes in $P+P^p$. Here are the details. For $i=a+pb$ with $2\le a\le p-1$, $1\le b\le p-2$, and $a,b$ of the same parity, the conjugate exponent corresponds to $i'=b+1+p(a-1)$. The Kronecker expression
$$
       G_{a+pb}=-(p-a)!\beta_0^{a-p} K_{b,p-a}\pmod p
$$
and the same expression for the other three indices give
$$
      G_iG_{q+1-i}=-G_{i'}G_{q+1-i'}\pmod p.
$$
Indeed the kernel pairs are $K_{b,p-a},K_{p-1-b,a-1}$ and their transposes. The factorial products are $(p-a)!(a-1)!$ and $(p-1-b)!b!$, opposite by Wilson, and the powers of $\beta_0$ agree. The amplitudes match because $i'\equiv i\bmod p-1$.

For the remaining indices, conjugation and reversal reduce to $i=a$ with $4\le a\le p-1$ even, or to the excluded list. First suppose $a\le p-3$. For $b=p+1-a$, use the rational boundary identities
$$
 (b-1)!G_b=\beta_0^{b-1}G_a,\quad
 G_{q-p+b}=-(a-1)!\beta_0^{b-1}G_{1+(a-1)p},\quad G_{pb}=G_b
                \pmod p .
$$
The first identity with $a,b$ exchanged and the second show
$G_a G_{q+1-a}=-G_{1+(a-1)p}G_{pb}$, as required. At the two further indices $a=p-1$ and $i=2p$, reversal pairs $a=p-1$ with $q-p+2$ whose amplitude is zero since its weight is $2$ modulo $p-1$ and its Hurwitz coefficient is integral by the positive-digit boundary formula. Their Frobenius transposes are $1+(p-2)p$ and $2p$, whose product vanishes by (3). This covers the boundary without dividing by a Hurwitz coefficient.

## 6. Edge calculation and two identities

The $i=q+1$ term in (9) is zero by $\operatorname{tr}(dN)=0$, and the term $i=0$ used temporarily for symmetry is absent from (9). The other possible exceptions $2,e$ pair to zero. The indices $p+1,q-p$ in (9) give after symmetrization
$(E_*-Z_*)g_{p+1}g_{p-1}$, since $g_{q-p}=g_{p-1}$. We also have $g_{3p-1}=0$, by $3p-1\equiv2\bmod p-1$ and integrality of $G_{3p-1}$ by R1763 (6). Thus the remaining symmetrized terms of (10), at $p-1,p+1$, give $(E_*-Z_*) g_{p+1}g_{p-1}$. In (15) the indices $0,2,p-1,p+1$ give
$$
          (Z_*-E_*) (g_0 g_{q+2p-1}+g_{p+1}g_{p-1}).
$$
Indeed the surviving powers inside the trace there are
$g_0g_{q+2p-1}(\alpha^{2p-1}-\alpha^{2p+1})+
g_{p-1}g_{p+1}(\alpha^{3p}-\alpha^p)$. Finally $\operatorname{Sym}\operatorname{tr}(d\alpha^{p-1})=E_*-Z_*$ in (8). Adding these expressions gives the full normalized variation
$$
          (E_*-Z_*)\big(g_0 g_{q+1}+g_{p+1}g_{p-1}
                                  +2g_0g_{3q-1}\big).              \tag{18}
$$

We first show $g_{3q-1}=0$. Write $w(T)dT$ for the source invariant differential and $L_G/w=\sum \Lambda_i T^i$ integrally. Logarithmically differentiate the $[p]$ distribution of the function in the invariant differential to get
$$
       \sum_{M(T)=Z}\sum_{i\ge0}\Lambda_i T^{i-1}
                  =p\sum_{i\ge0}\Lambda_i Z^{i-1}.                 \tag{19}
$$
This identity holds on the open disk, as the preimages of $Z$ are the translates by $p$-torsion of any one preimage. The normalization changes the distribution only by a constant. The Laurent sums can also be read coefficientwise by the power sums below, which converge for each coefficient. The reciprocal power sum is $p/Z$. For $n>0$ the sum of the $n$th powers of the roots of $T^q-pT+Z=0$ is
$-n[X^n]\log(1-pX^e+ZX^q)$. Its coefficient at $Z$ is $-n p^j$ if $n=q+je$, $j\ge0$, and zero otherwise. As $\Lambda_2=0$, (19) therefore gives
$$
       0\equiv q\Lambda_{q+1}+p(2q-1)\Lambda_{2q}
                      +p^2(3q-2)\Lambda_{3q-1}\pmod{p^3}.
$$
The differential satisfies $w(T)=(1-pT^e)w(M(T))$, so its inverse is one modulo $p$, supported on multiples of $e$, with degree-$e$ coefficient $p$ modulo $p^2$. Consequently $\Lambda_{q+1}\equiv g_{q+1}\bmod p$, $\Lambda_{2q}\equiv p g_{q+1}\bmod p^2$ by (3), and $\Lambda_{3q-1}\equiv g_{3q-1}\bmod p$. On division by $p^2$ the first two terms cancel and $-2g_{3q-1}=0$.

For the other identity use the first-level vanishing of the Miller component at the orbit $\{2,2p\}$, as stated and justified for arbitrary rational good supersingular lifts in [the complete first-level local symbol theorem, §2](R2119-the-complete-first-level-local-symbol-obstruction-on-rational-good-disks.md). It applies to $f_m(P_1)$ on this orbit by taking its ratio with the translate by a label whose square is not one, and inverting the resulting difference operator on the orbit. The discriminant factor, the removed rational leading constant and any power of $\lambda$ project to zero in this orbit of the local Kummer group. For the latter assertion inertia acts on $\lambda$ up to roots of unity of order prime to $p$.

To read the conclusion, apply the integral orbit projector to the unit series $T^{-[T^0]L_G}G(T)$ by multiplying Teichmüller translates with $\mathbf Z_p$ exponents. Evaluation at $\lambda$ commutes with this operation. In the logarithm it keeps exactly degrees $2$ or $2p$ modulo $e$. The degree-two coefficient is zero. The only possible terms of the projected logarithm through degree $q+1$ are
$$
        a_{2p}T^{2p}+a_{q+1}T^{q+1},\qquad
   a_{2p}=\frac{[T^{2p}]L_G}{2p},\quad
   a_{q+1}=\frac{[T^{q+1}]L_G}{q+1}.
$$
In this assertion one must retain the powers of the $T^{2p}$ term when passing from logarithm to unit. Equivalently the unit through that degree equals $\exp(a_{2p}T^{2p})(1+a_{q+1}T^{q+1})$, where only powers of index less than $p$ occur. In particular its coefficients at $2p$ and $q+1$ are the indicated ones and it has no term below $2p$ except one at degree zero. Both coefficients are integral by (3). The value is a $p$th power of a principal unit $1+u$ with $v_\lambda(u)\ge2$, by its depth. For $u=c_2\lambda^2+\cdots$ the coefficients at $2p$ and $q+1=e+2$ in this power are $\bar c_2^p$ and $\bar c_2$ respectively. Indeed in $u^p$ the mixed terms start at depth $e+2p$ and pure terms have degree divisible by $p$, while the only other term that can contribute is $pu$. Since the two recorded coefficients are rational, their reductions are equal. Thus
$$
                 g_{q+1}=\overline{[T^{2p}]L_G/(2p)} .              \tag{20}
$$

Put $Q=I_{p+1}/p\bmod p$. This is integral because $I_2=0$, and $I_{2p}\equiv2 I_{p+1}\bmod p^2$ by expanding powers of each rational unit to first order about its square. Hence (20) gives $g_{q+1}=Q\bar G_{2p}$. Also $g_{p+1}=Q\beta_0$ by $pG_{p+1}\equiv\beta_0$, and $g_{p-1}=-g_0\bar G_{p-1}$ by $I_{p-1}\equiv-12\sum n_m$.

Finally
$$
                   \bar G_{2p}=\beta_0\bar G_{p-1}.                 \tag{21}
$$
For a direct verification, R1763 (1), (3) in the additive parameter through degree $p$ give
$$
             (d/dz)^{p-2}X= -\beta_0 z+\Xi^p\pmod p ,
             \qquad [z]\Xi=\theta .
$$
Here the integral truncated logarithm agrees with the indicated parameter and the invariant differential to all degrees used, since the source $X$ is needed only through degree $2p-2<q-3$. At $z^p$ the left coefficient is $(p-2)![z^{2p-2}]X=-\bar G_{2p}$, while the right one is $\theta^p=-\beta_0\bar G_{p-1}$ by R1763 (5). This proves (21). In particular
$g_0g_{q+1}+g_{p-1}g_{p+1}=0$ including when $g_0=0$. Both terms in (18) now vanish, proving the theorem.
