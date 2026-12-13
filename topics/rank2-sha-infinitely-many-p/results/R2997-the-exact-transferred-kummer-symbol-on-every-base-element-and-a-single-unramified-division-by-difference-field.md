# R2997 — The exact transferred Kummer symbol on every base element and a single unramified division-by-difference field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-exact-transferred-kummer-symbol-on-every-base-element-and-a-single-unramified-division-by-difference-field.md)。以下保留全部证明正文。

# The exact transferred Kummer symbol on every base element and a single unramified division-by-difference field

Keep the formal group $\mathcal F=\widehat E_1$, $P_b$, $L_b$, $\pi$, $\gamma=1+p$, $s$, $Q_{D,b}=f_D(P_b)$ and $M_{D,b}$ of the [cyclic norm calculation](../notes/2026-12-13-a-single-local-norm-of-the-base-cm-generator-detects-the-entire-usual-primary-in-cyclic-extensions-of-full-degree.md). Put $n=p^{b-1}$ and
$$
              c_C=U_C(0),\qquad c_A=U_A'(0).
$$
For the Kummer symbols take reciprocity sending a base uniformizer to arithmetic Frobenius on the unramified extension. For **all** $a\in\mathbf Q_p^\times$ the exact formula in $\mathcal F[\pi^b]$ is
$$
        \partial_a Q_{D,b}
          =\left[v_p(a)(p-1)\frac{\gamma^n-1}{\pi^b}\,c_D\right]P_b.
                                                                         \tag{1}
$$
In particular **every base unit is a norm** from both extensions over $L_b$. The image of the base is unramified in the sense that its reciprocity homomorphism factors through the base valuation. This does not claim the extension over $L_b$ is unramified.

There is a second field with no choice of reciprocity convention. Extend $s$ to fix the maximal unramified extension of the base. In the formal group over the maximal unramified extension of $L_b$, solve the single equation
$$
                 [\gamma^{-1}]sW-W=Q_{D,b}.                            \tag{2}
$$
Solutions exist and all generate the **same unramified field** over $L_b$, of degree
$$
                      p^{(b-v_p(c_D))_+}.                              \tag{3}
$$
The coefficient in (1) outside $v_p(a)c_D$ is a unit. Thus for the target $A$ the full usual primary is finite precisely when (2) requires a nontrivial extension at some level, in which case those degrees are unbounded. For the reference they are always $p^b$.

## An integral lifting equation

Use the germs $h_D,w_D$ in the [integral maps](../notes/2026-12-13-two-integral-formal-maps-on-the-original-connected-division-tower-and-the-exact-local-quotient-for-the-entire-usual-primary.md). There $w_A=h_A$, $w_C=T_*h_C$, where $T_*H(t)=\gamma^{-1}H([\gamma]t)-H(t)$ acts on scalar series. In both cases one can write
$$
          w_D=T_* k_D,\qquad k_D\in t\mathbf Z_p[[t]],\qquad
                          k_D'(0)=c_D .
$$
For $C$ take $k_C=h_C$. For $A$ take $k_A=(V(T)/T)|_{T=T_*}h_C$ with $V=U_A/U_C\in T\mathbf Z_p[[T]]$. Indeed $T_*$ is topologically nilpotent on each finite integral jet since its diagonal entries in increasing degree are $\gamma^{j-1}-1\in p\mathbf Z_p$. The identity $h_A=V(T_*)h_C$ follows in additive coordinate from (3) of the integral maps: the degree $j$ terms vanish unless $p-1\mid j-1$, when the two coefficients are the corresponding $U_D(\gamma^{j-1}-1)$ times the same nonzero factor. The linear coefficients give $k_A'(0)=V'(0)U_C(0)=U_A'(0)$.

Let $O$ be the completed maximal unramified integers, $\varphi$ their arithmetic Frobenius. Choose $\alpha\in O$ satisfying $\alpha-\varphi\alpha=c_D$ by solving successively modulo $p$ by surjectivity of $x-x^p$ on the algebraic closure of the residue field. For $\ell=\log_{\mathcal F}$ define a scalar logarithm
$$
      B(t)=\alpha\ell(t)
          +\sum_{j\ge0}\pi^{-j}
                    (k_D-c_D\ell)([\pi]^j t).
$$
The zero linear coefficient inside the sum gives coefficientwise convergence in the additive coordinate. This logarithm satisfies
$$
   B(t)-\pi^{-1}B^\varphi([\pi]t)=k_D(t),\qquad
       B^\varphi(t)-B(t)=-c_D\ell(t),\qquad T_*B=\ell(f_D(t)).
                                                                         \tag{4}
$$
The series $F=\ell^{-1}(B)$ is an integral formal map over $O$. For clarity the difference test now uses $\varphi$ on coefficients. For any integral $G$ with zero constant, $[\pi]G(t)$ and $G^\varphi([\pi]t)$ agree modulo $p$ by Frobenius. Their formal difference has logarithm divisible by $p$. Thus the first operator in (4) on $\ell(G)$ gives an integral series. Starting with the integral linear coefficient $\alpha$, apply this to truncations of $F$ below degree $m\ge2$. The next coefficient $z$ satisfies $z-\pi^{m-1}\varphi z\in O$, which implies $z\in O$ by valuation. This proves integrality.

Since logarithm is injective on formal series with zero constant over the fraction field, (4) gives exact formal group identities before any specialization:
$$
       F^\varphi(t)-_{\mathcal F}F(t)=[-c_D]t,\qquad
       [\gamma^{-1}]F([\gamma]t)-_{\mathcal F}F(t)= f_D(t).             \tag{5}
$$
Consequently $W=F(P_b)$ gives (2), and an arithmetic Frobenius fixing the division tower takes $W$ to $W-[c_D]P_b$. Its orbit has exactly the size (3). This point is algebraic over $L_b$: in the compositum with the completed unramified field expand in a basis of the totally ramified $L_b$ over the base. Coefficients fixed by a finite Frobenius power are in the finite unramified extension, by their Teichmüller expansions. All other solutions differ by $\mathcal F[\pi^b]$, since iterating the homogeneous equation $n$ times gives annihilation by $\gamma^n-1$ and every point killed by this scalar is in that kernel and satisfies the equation. This proves (3).

## Base units and the transfer at the uniformizer

For a base unit $a$ let $K'$ be the finite unramified extension of the base with $W\in L_b K'$. Choose a unit $a'\in K'$ with norm $a$, possible by unramifiedness. Then $\operatorname N_{L_b K'/L_b}a'=a$ by disjointness. Evaluate the Kummer pairing in $L_bK'$ at $a'$. The argument $a'$ is fixed by $s$, which acts on the values $\mathcal F[\pi^b]$ by $\gamma$. Thus the pairing with $[\gamma^{-1}]sW-W$ vanishes by equivariance. Norm compatibility proves the vanishing over $L_b$ for $a$.

It remains to obtain the exact multiplier for $\pi$. Choose an absolute Galois lift $\tau$ of $\operatorname{rec}_{\mathbf Q_p}(\pi)$, so it fixes the whole connected tower and acts by arithmetic Frobenius on the unramified tower. Lift $s$ to act by $\gamma$ at every connected level and trivially on the unramified tower. Choose lifts $\delta$ for the $p-1$ tame elements fixing the unramified tower. By the inclusion-transfer compatibility of local reciprocity, $\operatorname{rec}_{L_b}(\pi)$ in the abelianization of the absolute group of $L_b$ is the product of the conjugates
$$
          h_i=s^i\delta\tau\delta^{-1}s^{-i},
           \qquad 0\le i<n,\quad \delta\text{ running over the tame lifts}.
$$
Indeed the $s^i\delta$ represent all cosets and $\tau$ itself fixes $L_b$. We use [local class field theory and transfer](https://www.jmilne.org/math/CourseNotes/CFTc.pdf), with the same arithmetic convention as above.

Take $[\pi^b]R=W$. For each fixed $\delta$ also write $h_{-1}=s^{-1}\delta\tau\delta^{-1}s$ and $d_i=h_iR-R$ in formal group notation. For every such $i$, $h_i$ fixes the connected tower and is arithmetic Frobenius on the unramified tower. By (5),
$$
                    d_i\in [-c_D]P_{2b}+\mathcal F[\pi^b].
$$
A division of $Q_{D,b}$ is $[\gamma^{-1}]sR-R$. Its difference under $h_i$ is $[\gamma^{-1}]s d_{i-1}-d_i=d_{i-1}-d_i$, since $s$ acts by $\gamma$ on the whole connected torsion. Summing over $i$ leaves $d_{-1}-d_{n-1}$. Now $h_{n-1}=s^n h_{-1}s^{-n}$, and $s^n$ fixes $W$. The correction $s^{-n}R-R$ is therefore in $\mathcal F[\pi^b]$ and fixed by $h_{-1}$. Hence
$$
         d_{n-1}=[\gamma^n]d_{-1},\qquad
         d_{-1}-d_{n-1}=[(\gamma^n-1)c_D]P_{2b}.
$$
Each tame lift contributes this same quantity. Since $[\pi^b]P_{2b}=P_b$, this proves (1) at $\pi$, and multiplicativity proves it for every base element. For $D=A$ the nontriviality of (3) at some layer is equivalent to $U_A'(0)\ne0$ by its exact formula. No infinitude of distinct primes with this property follows from the transfer alone.
