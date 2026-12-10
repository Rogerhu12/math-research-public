# Ordinary cubic ideal classes detecting the actual rational Kummer subspaces at width six

**Proved.** Keep the three local hypotheses and notation of [the width-six descent](R2119-the-original-two-division-cubic-in-the-three-isogeny-descent-of-the-width-six-mordell-curves.md). In particular $p\equiv1\bmod3$, $J=a^3/b^p$ is nonintegral, $F=\mathbf Q(\sqrt D)$ is the sign field of $E[2]$, and $p$ and 2 are nonsplit in $F$. The rotation field is unrestricted. Let
$$
 \mathcal U=\operatorname{Hom}(\operatorname{Cl}(F),\mathbf F_3),
 \qquad r=\dim\mathcal U .
$$
For a line $l\subset\mathcal U$ take the cubic subfield $T_l$ of its $S_3$ extension over $\mathbf Q$, unique up to conjugation. For every rational prime $q$ nonsplit in $F$ let $\mathfrak l_q$ denote the prime of $T_l$ corresponding to its unique $\mathbf Q_q$ factor. Write $c_q(l)$ for its class in the additive quotient
$$
                 C_l=\operatorname{Cl}(T_l)/3\operatorname{Cl}(T_l).
$$
For $s$ one of the actual values $p,p^2$ at $p\equiv1\bmod9$, $2p$ at $4\bmod9$, $2p^2$ at $7\bmod9$, or the auxiliary value $1$, set
$$
 \beta_s(l)=v_2(2s)c_2(l)+v_p(s)c_p(l)
          -\sum_{q\mid b,\ 3\nmid v_q b}v_q(b)c_q(l)\quad\in C_l.             \tag{1}
$$
All the indicated primes are nonsplit by the hypotheses. This is a test on **ordinary** ideal classes with no ray conditions.

Put $B_s:y^2=x^3+D^3(s/b)^2$, with its standard three-isogeny $\phi_s:B_s\to B'_s$. Let $V_s$ be the image of the rational Kummer map $B'_s(\mathbf Q)/\phi_s B_s(\mathbf Q)$ and $W_s=V_s\cap\mathcal U$, via the common kernel character $\chi_D$.

1. Every line in $W_s$ satisfies $\beta_s(l)=0$. On the **original line** $l_E$ cut out by $E[2]$ one always has $l_E\subset W_1$, hence $\beta_1(l_E)=0$. Thus if the following class in the original cubic field is nonzero, the original line gives a nonzero element of $\mathrm{Sha}(B_s)[\phi_s]$:
$$
                v_2(s)c_2(l_E)+v_p(s)c_p(l_E).                              \tag{2}
$$
In particular for $p\equiv1\bmod9$, $c_p(l_E)\ne0$ puts the very same line into the two actual isogeny Tate–Shafarevich groups. This needs no lower bound on the denominator.

2. Let $a_s$ be the number of lines in $\mathcal U$ passing (1), and $u_s=\lfloor\log_3(1+2a_s)\rfloor$. If $d_s,d'_s$ are the two explicit Selmer dimensions in the width-six descent, then
$$
 \dim \mathrm{Sha}(B_s)[\phi_s]\ge r-u_s,\qquad
 \operatorname{rank} B_s(\mathbf Q)\le d_s+d'_s-r+u_s.                     \tag{3}
$$
For $p\equiv1\bmod9$ let $a_*$ count the lines with $c_p(l)=\beta_1(l)=0$, and put $u_*=\lfloor\log_3(1+2a_*)\rfloor$. For any two different $s,t$ among $1,p,p^2$,
$$
 \dim W_s+\dim W_t\le r+u_*,\qquad
 \dim\mathrm{Sha}(B_s)[\phi_s]+\dim\mathrm{Sha}(B_t)[\phi_t]\ge r-u_* .       \tag{4}
$$
In particular if $a_*=0$ at least one of the two actual targets loses at least $\lceil r/2\rceil$ from its elementary rank bound $d_s+d_s'$. The two targets have equal such bounds. These are necessary tests. The class quotients can be trivial, and a vanishing obstruction need not give a rational point.

3. Apply the identical definitions with $F'=\mathbf Q(\sqrt{-3D})$ in place of $F$, giving $r',u'_s,u'_*,W'_s$ on the dual side. At every actual target the two savings in (3) add:
$$
 \operatorname{rank}B_s(\mathbf Q)
 \ \le\ d_s+d'_s-(r-u_s)-(r'-u'_s).                                      \tag{5}
$$
For $p\equiv1\bmod9$ the sum of the two actual ranks is at most
$$
            2(d_p+d'_p)-(r-u_*)-(r'-u'_*).                                 \tag{6}
$$
Thus (1) can be used on both sides even when no line on the dual side has been distinguished. A zero upper bound in (5), or a bound below two in (6), forces $\log\operatorname{den}J\le L(p)/2$ by the [squared norm theorem](R2119-squared-divisibility-of-the-common-mordell-trace-norm-at-every-original-pole.md).

## The norm of a trace-zero element as an ideal class

Fix $l$. The conjugation action on the unramified cyclic cubic extension over $F$ is inversion by the ordinary ideal class identity $\mathfrak a\overline{\mathfrak a}=(N\mathfrak a)$. This gives the stated $S_3$ closure. At a nonsplit $q$ its unique prime over $F$ on the quadratic level has trivial cubic Artin symbol, since the prime is fixed and its symbol is inverted. Thus $T_l\otimes\mathbf Q_q=\mathbf Q_q\times F_q$. For $z$ in this algebra let $a,b_0$ be the valuations of its two nonzero components, normalized in their respective fields, and let $e,f$ be the ramification index and residue degree of $F_q$. If $v_q(Nz)=n$, then $a+fb_0=n$. Modulo 3 this says
$$
 (a,b_0)\equiv n(1,0)+u(1,e),\qquad u=b_0/e,
$$
because $ef=2$. The second vector is the valuation of the rational prime. No coprimality or integrality of the element was used.

At a split $q$ the local cubic algebra is unramified, either a field or completely split. In the field case the valuation automatically comes from a scalar. In the completely split case, if $\operatorname{Tr}z=0$, its minimum component valuation occurs at least twice. When the sum is divisible by three, all three valuations consequently agree modulo three. Thus at any split prime with $3\mid v_q(Nz)$ the ideal again comes from a rational scalar modulo ideal cubes.

Take $z\in T_l$ of trace zero and norm $2s/b$. At every split prime the norm exponent is divisible by three. Applying both calculations to $(z)$ shows that its class modulo cubes is the right side of (1) since all scalar ideals are principal. Hence $\beta_s(l)=0$. The characterization by the isogeny preimage cubic in [§3 of the width-six descent](R2119-the-original-two-division-cubic-in-the-three-isogeny-descent-of-the-width-six-mordell-curves.md) applies to any such line. Indeed only the identification of its affine splitting field enters that calculation. It does not require the entire Selmer group to be a line. This proves the first test on $W_s$.

## A base representation supplied by the invariant

Take a short rational equation for $E$ with cubic roots $e_1,e_2,e_3$ and elliptic discriminant $\Delta$. The element $z_0=\sqrt D(e_2-e_3)$ belongs to the cubic field fixed by the transposition of the last two roots. Its conjugates use the three cyclic differences with the same choice of $\sqrt D$. Its trace is zero and
$$
 (N z_0)^2=D^3\Delta/16,\qquad
 [\Delta]=[1/J]=[b^p]=[b]\quad\text{in }\mathbf Q^\times/\mathbf Q^{\times3}.
$$
Hence $[N z_0]=[2/b]$, by squaring the latter class and using that squaring is invertible on this quotient. Multiplication by a rational scalar gives exactly the required norm at $s=1$. The same preimage cubic argument gives $l_E\subset W_1$. Subtracting (1) at 1 gives (2), and the class is in Selmer by the width-six descent. Its failure to come from a rational point is exactly detection in the indicated isogeny kernel of the Tate–Shafarevich group.

## Simultaneous dimensions

The auxiliary $s=1$ has the same Selmer description. The prime $p$ now has good reduction if it does not divide $D$, and $s=1$ leaves the same local ratio at 3. The two unramified character groups embed as before. The subspace $W_s$ has $(3^{\dim W_s}-1)/2$ lines, all counted in $a_s$. Thus $\dim W_s\le u_s$ and $\dim V_s\le d_s-r+u_s$. The Kummer exact sequence identifies the cokernel of $V_s$ in isogeny Selmer with $\mathrm{Sha}(B_s)[\phi_s]$. This proves (3) since the rank is the sum of the two rational Kummer dimensions, the rational three-torsion on both sides being zero. For two entries differing in their $p$-exponents, a line in the intersection passes both class tests. Subtraction forces $c_p(l)=0$, and then $\beta_1(l)=0$. The intersection has dimension at most $u_*$, giving (4) by the dimension formula.

Finally, write $D^\flat=-3D$. The standard isogeny out of $B'_s$ is the dual up to the rational identification of its target with $B_s$ by scaling by 3 and a possible sign. Indeed its equation starts with coefficient $(D^\flat)^3(s/b)^2$ and ends with coefficient $3^6D^3(s/b)^2$. Its kernel is the image of $B_s[3]$ under the first isogeny by the division polynomial. All support primes of (1) are also nonsplit for $F'$. At 2 the character is the product of a ramified and an unramified character, at $p$ the factor $-3$ is square, and at any other support prime either $D$ is ramified or $q\equiv1\bmod3$. The same trace-plane argument needs only the squareclass of $D^\flat$, so no fundamental normalization changes the norm. The dual savings follow and addition gives (5) and (6).
