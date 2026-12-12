# A uniform fourth root of surviving cusp types by two representations of a phase

**Theorem (proved).** In the notation and over every coefficient field of [the first support bound](R2119-a-power-lower-bound-for-the-surviving-principal-types-at-every-cusp-in-every-tame-characteristic.md), one has
$$
                    m_s^4\ \ge\ \frac{p-1}{16}
$$
for each sign $s$. Hence at every nonintegral original point the number of necessarily failing principal characters on either applicable binary row of R1923 is at least $((p-1)/16)^{1/4}-2$.

Use §§1–2 there. In particular $F(y)=\zeta^{Ay+B/y}$ with $AB\ne0$, $g=F+eF^{-1}$, $S=\operatorname{sp}(g)$, $|S|=m_s$, and
$$
             \operatorname{sp}(F^j+e^jF^{-j})\subset S^j .
$$
The same holds after every multiplicative dilation of $y$. For $\lambda=\pm1$ write $C_\lambda(z)=\zeta^z+\lambda\zeta^{-z}$.

## 1. Two decompositions

For positive $a,b$ among the pairs $(1,2),(1,3)$ put $L=a^2+b^2$. Use exponent vectors $(x,z)$ for the phase $Axy+Bz/y$. Any vector with $xz=j^2$ is a dilation of the phase of $F^j$. Compare the two decompositions
$$
       (1,a^2)+(1,b^2)=(2,L)
            =(2a^2/L,L/2)+(2b^2/L,L/2).
$$
Multiply the two signed sums of phases on each side, with signs $e^a,e^b$ respectively, and subtract. The common sum of vectors cancels. The two differences give, up to the common factor $e^b$,
$$
      C_{\lambda}(\alpha/y)-C_{\lambda}(\beta y),\qquad
 \lambda=e^{a+b},\quad
 \alpha=B(a^2-b^2),\quad \beta=2A(a^2-b^2)/L.                        \tag{1}
$$
Thus (1) has multiplicative support contained in $S^{a+b}$. Write $k_{ab}=\alpha\beta$, so $k_{12}=18AB/5$ and $k_{13}=64AB/5$.

For every character $\chi$ of parity $\lambda$ with $\chi^{-1}\notin S^{a+b}$, multiply (1) by $\chi(y)$ and sum over $y\ne0$. With $G(\chi)=\sum_{y\ne0}\chi(y)\zeta^y$ this gives
$$
       \chi(\alpha)G(\bar\chi)=\bar\chi(\beta)G(\chi),\qquad
       G(\chi)^2=p\,\chi(-k_{ab})                                  \tag{2}
$$
where the second formula requires $\chi\ne1$. Bars on characters mean inverses in the coefficient field.

## 2. The two signs

If $e=1$, both pairs in (1) treat even characters. For all even characters outside the two exceptional sets, the first identity of (2) forces $\chi(k_{12}/k_{13})=1$. The quotient $9/32$ is not $\pm1$ for $p>41$. Hence at most half of the even characters satisfy this condition. Thus $m_s^3+m_s^4\ge(p-1)/4$. For $p=41$ the earlier bound $m_s^{10}\ge20$ gives $m_s\ge2$, sufficient for the theorem.

Suppose $e=-1$. Now put $k_+=k_{13}$ and $k_-=k_{12}$, and let $\eta$ be the quadratic character. For an even $\chi$ use (2) at $\chi,\chi\eta,\chi^2$, excluding trivial arguments and the indicated exceptional supports. Use the quadratic Hasse–Davenport formula
$$
            G(\chi)G(\chi\eta)=\bar\chi(4)G(\chi^2)G(\eta).
$$
This is an identity of cyclotomic integers and also holds after reduction with the chosen roots. It follows as well from the Jacobi sum identity $J(\chi,\chi)=\bar\chi(4)J(\chi,\eta)$ by completing the square. Squaring and using $G(\eta)^2=\eta(-1)p$ gives
$$
             \chi(16 k_{\eta(-1)}/k_+)=\eta(k_{\eta(-1)}).            \tag{3}
$$
The argument is $16$ or $9/2$, neither $\pm1$ for $p>37$. Again at most half the even characters can satisfy (3).

For precision the trivial arguments need no extra allowance here. The trivial character lies in $S^4$ by inversion stability. If $\eta$ is odd then $\chi\eta$ is never trivial for even $\chi$; if it is even its exceptional support $S^4$ already includes the trivial character. The maps $\chi\mapsto\chi,\chi\eta,\chi^2$ have fibres of size at most $1,1,2$. Thus at most $4m_s^4$ even characters are lost, giving the stated bound. The final assertion follows by the same single-block implication as in §3 of the linked proof, omitting at most two indexing characters.
