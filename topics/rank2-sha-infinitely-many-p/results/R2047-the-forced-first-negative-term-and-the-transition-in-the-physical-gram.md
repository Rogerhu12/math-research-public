# R2047 — The forced first negative term and the transition in the physical Gram

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-forced-first-negative-term-and-the-transition-in-the-physical-gram.md)。以下保留全部证明正文。

# The forced first negative term and the transition in the physical Gram

Use [the Kronecker diagonal, (1) through (10)](../notes/2026-12-11-the-kronecker-diagonal-and-all-negative-integer-terms-of-the-original-gram.md). Write $q=p^2$, $r=p+1$, and use $b=0$ throughout. The old character is $\chi=\eta_{144}^{-2}$, $h_0=-\sum_u\chi(u)x(P_u)\ne0$, $P_u=\omega_0u/M$, $L=p r[z^r]\log(\sigma(z)/z)$ and
$$
 J(d)=J_0(d)=H(d)+\sum_{h\ge1}\frac{C_h}{d+h}.
$$
In particular $J(0)=h_0$, $C_h=C_{0,h}$. At every sufficiently large inert prime the first contribution has the **exact** residue
$$
                        p^{2-p} C_1\equiv h_0\pmod p .                      \tag{1}
$$
In particular it cannot be omitted, even for the original zero angular residue. We compute it by prescribing the principal parts of a function with the true old translation character.

## An identity in characteristic $p$

Let $D$ be the derivation dual to $\omega=dx/(2y)$ on $E:y^2=x^3+1$, pulled back to the $M\Lambda$ curve of the diagonal calculation. Work over an algebraic closure of the good residue field. Put
$$
   \kappa=\binom{(p-1)/2}{(p-2)/3},\qquad
   t_*=-D^{p-2}x/\kappa,\qquad c_*=-1/\kappa .
$$
Then $D^{p-1}x=-\kappa$ by the Cartier identity on the supersingular curve, as in [the original Newton conversion](R1410-the-exact-newton-transform-of-the-original-supersingular-derivative.md). The coefficient of $z^{p-1}$ in $x(z)$ reduces to $\kappa$ by Wilson, and $(\log(\sigma/z))''=z^{-2}-x$ gives $L\equiv-\kappa$. In particular $c_*L\equiv1$. In the Lie coordinate truncated as in the diagonal calculation the relevant expansion is
$$
                           t_*=c_*z^{-p}+z+O(z^{p+1}).                    \tag{2}
$$
Indeed $D^{p-2}z^{-2}=(-1)^{p-2}(p-1)!z^{-p}=z^{-p}$ in characteristic $p$. The other negative powers vanish. In nonnegative degrees the derivative of $t_*$ is one, and the constant and degree $p$ are absent by the unit action: $t_*(\epsilon z)=\epsilon^{-p} t_*(z)=\epsilon t_*(z)$ for $\epsilon^6=1$. All uses of this coordinate may be made with the characteristic-zero expansions followed by reduction. The coordinate change $t(z)/z$ is integral through degree $q-2$ by the formal exponential recursion, which suffices for extracting the indicated coefficients even after a pole of order $2p$ and $p-2$ differentiations.

For a unit label $u$ let $v=p^{-1}u\bmod M$ and put
$$
                         E_v(z)=z^{-1}+a_v+b_v z+O(z^2).
$$
The actual algebraic functions $E_u$ of the diagonal satisfy
$$
 D^{p-2} E_u=
    -t_* E_v^p + c_*(a_v E_v-D E_v)^p .                                   \tag{3}
$$
Both sides have the same nontrivial translation character on $\Lambda/M\Lambda$: the character at $v$ raised to the $p$th power is the one at $u$. The only possible poles are over the origin. At the chosen origin the left has principal part $-z^{1-p}$. On the right the first term has principal part
$$
               -c_* z^{-2p}-c_*a_v^p z^{-p}-z^{1-p}.
$$
The last term in (3) cancels the first two terms of this principal part, since $a_v E_v-D E_v=z^{-2}+a_v z^{-1}+(a_v^2-b_v)+O(z)$. Translation gives agreement over every pole. The difference is therefore constant, and that constant must vanish by the nontrivial character. This proves (3).

Taking the constant in (3) gives
$$
                 [z^{p-2}]E_u=c_*(a_v^2-2b_v)^p=c_* x(P_v)^p .           \tag{4}
$$
Here $(p-2)!=1$ in the residue field, and (2) includes the absence of a $z^p$ term. The last identity follows by taking the second logarithmic derivative of $zE_v$ at zero in the original sigma quotient. Its linear logarithmic term, including the translation correction, cancels from $a_v^2-2b_v$.

## Exact first digit

For each $E_u$ the Cartier identity is $\mathcal C(E_u\omega)=E_{u/p}\omega$, by the simple poles, residues and the translation law. It gives
$$
                [z^{q-p-1}]E_u
          =\bigl([z^{p-2}]E_{u/p}\bigr)^p=c_* x(P_{u/p^2})^q .
$$
In taking coefficients of the differential with a simple pole one needs the parameter through degree $q-p+1$, within the integral window. Equivalently take the regular character sums before using Cartier, as in (10) of the diagonal calculation. The $q$-Frobenius of $E$ is $[-p]$ by trace zero at $p$. Thus the last expression is $c_* x(P_{u/p})$. Since $\chi(p)=1$ (the inert Frobenius of $E_{144}$ also squares to $[-p]$), summation gives
$$
              [z^{q-p-1}]\sum_u\chi(u)E_u(z)=-c_* h_0 .
$$
Formula (9) of the diagonal calculation, with $a=p-1$, now yields
$$
               p^{2-p} C_1\equiv L^{2-p}(p-1)!(-c_* h_0)=h_0
                           \pmod p ,
$$
by $L^{p-1}=1$ in the residue field. This proves (1).

## Valuations on the progression and in the critical annulus

Write $e=p-2$. For every $j\ge1$ set $d=p^j-1$, $n=rd$. The normalized physical norm of the full binomial theorem satisfies
$$
  v_p(T_0(d))=\min(0,e-j),\qquad
  v_p(G_n)=v_p(n!)-d+v_p\binom{n+1}d+\min(0,e-j).                         \tag{5}
$$
In fact $H(d)\equiv h_0\bmod p$ by the analytic estimate in the diagonal calculation and its value at zero. Every summand with $h\ge2$ has positive valuation, since $v_p(C_h)\ge (p-3)h$ while $v_p(p^j+h-1)$ is $v_p(h-1)$ for $2\le h\le p^j$ and is at most $\log_p(2h)$ otherwise. For $j=e$ the two leading terms add to $2h_0$ modulo $p$. For all other $j$ they have different valuations. The multiplier in (3) of the diagonal calculation is a unit. This proves both assertions in (5). In particular the exact projection formula at these exponents is
$$
               v_p(X_n)=v_p(N_p(d))+\max(0,j-e).
$$
Indeed $v_p(n+1)=1$, $d$ is a unit, $M_{C,0}(d)=(p/B)dN_p(d)$ and the original companion factor is a unit.

There is also a large range with **additional** divisibility of the full binomial quotient. Put $A_*= (p-3)(1+p^e)$. There exists a single $u_*\in\mathbf Z_p^\times$ with $u_*\equiv-1\bmod p$ such that for every $1\le m\le\lfloor A_*/3\rfloor$ and positive integer $u\le p^m$ prime to $p$,
$$
   \min(m,v_p(T_0(p^e u-1)))=\min(m,v_p(u-u_*)) .                            \tag{6}
$$
To see this remove from (5) of the diagonal calculation the terms with $h>1$ and $h\equiv1\bmod p^e$. After the substitution $d=p^e U-1$ and multiplication by $U/h_0$, the resulting analytic function is
$$
 F(U)=\frac{C_1}{p^e h_0}+
        \frac U{h_0}\left(H(p^e U-1)+
         \sum_{h\not\equiv1\bmod p^e}\frac{C_h}{h-1+p^e U}\right).
$$
It is restricted integral with coefficientwise reduction $1+U$. Indeed the retained denominators have $v_p(h-1)<e$ and expand geometrically, and the coefficients have the stated exponential decay. Also $C_h/h_0$ is in $\mathbf Q_p$ by the limit (6) of that calculation and rationality of $J(d)/h_0$ in (1). The same holds for $H(d)/h_0$ on nonnegative integers by subtraction, and hence on $\mathbf Z_p$ by continuity. Thus the restriction of $F$ takes values in $\mathbf Z_p$. Since $F(U)-F(V)$ is $(U-V)$ times a unit congruent to one, lifting the simple root gives $u_*$ in $\mathbf Z_p$ and $v_p(F(u))=v_p(u-u_*)$.

Each omitted $h$ is at least $1+p^e$. For $u$ as in (6) the loss from its denominator is at most $e+m+\log_p(2h)$. Consequently its valuation is at least $m$, since $(p-3)h-\log_p(2h)$ is increasing on this range and $A_*/3>e+\log_p(2(1+p^e))$. This proves (6). In particular there is exactly one such residue modulo $p^m$ giving the extra $m$ digits in that range. We have used the analytic function only after the indicated removal. This argument does not require analytic continuation across a dense set of possible singularities. Neither (5) nor (6) proves the required nonvanishing at the distinct argument $0$ of the original Newton function.
