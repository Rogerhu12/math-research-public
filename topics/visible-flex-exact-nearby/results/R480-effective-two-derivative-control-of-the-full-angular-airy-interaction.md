# R480. An effective two-derivative bound for the complete first Airy scattering matrix

Let $d,c>0$, $I=[-d,c]$, $S(x)=2x_+^{3/2}/3$, and $a_n(x)=\sqrt\pi\,n^{1/6}\operatorname{Ai}(-n^{2/3}x)$ for $n>0$. Suppose the angular coefficients $V_j$ of a scalar potential are $C^2$ on the whole interval, with $v_j=\max_{0\le r\le2}\|\partial_x^rV_j\|_\infty$. For signed integral angular frequencies $p,q$ put $n=|p|$, $m=|q|$, $j=p-q$. Assume $\min(n,m)\ge\max(1,c^{-3/2},d^{-3/2})$. The flux-normalized first-interaction matrix and its propagating part are
$$
K_{pq}={1\over\sqrt{nm}}\int_{-d}^c a_n(x)a_m(x)V_j(x)\,dx,\qquad
B_{pq}={1\over2\sqrt{nm}}\int_0^c {\cos((m-n)S(x))V_j(x)\over\sqrt x}\,dx .
$$
Then
$$
 |K_{pq}-B_{pq}|\le
 {C(d,c)(1+|j|)^2v_j\over nm},\qquad
 C(d,c)=2000(1+c+d+c^{-1}+d^{-1})^3 .
$$
In particular this is an $H^s\to H^{s+2}$ remainder on the high angular modes if $\sum_j(1+|j|)^{|s+1|+2}v_j$ is finite, using homogeneous Sobolev weights on nonzero modes. It applies to the physical frequencies $p,q\in M\mathbb Z$ on a material sector. This controls the first interaction for the actual Fourier convolution, including the Airy layer on the elliptic side. The calculation of [R479](R479-the-complete-optical-rotation-row-and-both-regular-turning-derivatives.md) fixes the physical frequency and the first-phase convention.

## Two primitives, with their constants fixed at negative infinity

Let $y=n^{2/3}x$, $u(y)=\operatorname{Ai}(-y)$ and $R(y)=u'(y)^2+yu(y)^2$. The equation $u''=-yu$ gives $R'=u^2$ and $(2yR+uu')'=3R$. The two primitives of $a_n^2-\mathbf1_{x>0}/(2\sqrt x)$ are exactly
$$
P_n=\pi n^{-1/3}R(y)-\sqrt{x_+},\qquad
Q_n={\pi\over3n}(2yR+uu')-\tfrac23x_+^{3/2}.
$$
They tend to zero at negative infinity by exponential decay. In particular no constant of size $n^{-1/3}$ remains after the full turning layer.

Here are elementary universal bounds used below. For $y\ge1$, each component of $\sqrt\pi(y^{1/4}u,y^{-1/4}u')$ differs from its leading sine or cosine by at most $\frac14 y^{-3/2}$. This follows from the first-omitted-term bounds for the two real series. The coefficient magnitudes needed are $5/72,385/10368$ for the function and $7/72,455/10368$ for the derivative. Consequently $|\pi R-\sqrt y|\le1/y$ and $\pi|uu'|\le2$. For $y\le-1$, the decaying Airy bounds give $0\le\pi R\le |y|^{1/2}e^{-4|y|^{3/2}/3}$ and $\pi|uu'|\le e^{-4|y|^{3/2}/3}$. On $|y|\le1$, the Euclidean norm of $(u,u')$ is bounded by $.45e$ by its initial data and the first-order system. These constants give
$$
 |Q_n(x)|\le5/n,\qquad |P_n(c)|\le1/(nc),\quad |P_n(-d)|\le1/(nd).
$$
For reference the initial data and real-variable Airy bounds are in [DLMF §9.2(ii)](https://dlmf.nist.gov/9.2#ii) and [DLMF §9.7(iii)](https://dlmf.nist.gov/9.7#iii).

With $l=m-n$ and $g=V_j\cos(lS)$, two integrations by parts on $I$ now give
$$
\left|\int_I\left(a_n^2-{\mathbf1_{x>0}\over2\sqrt x}\right)g\,dx\right|
 \le { (d^{-1}+c^{-1})\|g\|_\infty+
              10\|g'\|_\infty+5(c+d)\|g''\|_\infty\over n}.
$$
Indeed $\cos(lS)$ is $C^2$ across zero, with first derivative bounded by $|l|\sqrt c$ and second by $4l^2c/3$. The latter estimate uses $|\sin(lS)|\le2|l|x^{3/2}/3$.

## Unequal angular frequencies

Suppose first $n/2\le m\le2n$. For $x>0$ let $b_\nu=a_\nu'/(\nu\sqrt x)$, with prime denoting $x$ derivative. Differentiating in positive real frequency and using the Airy equation gives exactly
$$
 \partial_\nu (a_\nu,b_\nu)
 =S(x)(b_\nu,-a_\nu)+(a_\nu,-b_\nu)/(6\nu).
$$
On $x\ge x_0=n^{-2/3}$ the vector norm is at most $4x^{-1/4}$ for $\nu$ between $n$ and $m$. For $\nu^{2/3}x\ge1$ this follows from the real expansions above, and on $2^{-2/3}\le\nu^{2/3}x\le1$ from the initial-data bound. Variation of constants around a rotation therefore gives
$$
 |a_m-a_n\cos(lS)-b_n\sin(lS)|
       \le 2|l|\,x^{-1/4}/n .
$$
After multiplication by $a_nV_j$, this error costs at most $5|l|\sqrt c\,v_j/n$ on $[x_0,c]$. Since $a_nb_n=(a_n^2)'/(2n\sqrt x)$, the cross term with $\sin(lS)$ costs at most $6|l|(1+c)\sqrt c\,v_j/n$ after one integration by parts. Here $|\sin(lS)/\sqrt x|\le2|l|x/3$ and the derivative of this factor is bounded by $4|l|/3$.

On $0\le x\le x_0$, use $\partial_\nu a_\nu=a_\nu/(6\nu)+2xa_\nu'/(3\nu)$ and the compact and oscillatory bounds above. They give $|a_n|\le3n^{1/6}$, $|\partial_\nu a_\nu|\le10n^{-5/6}$, and $|1-\cos(lS)|\le2|l|/(3n)$. Thus replacing $a_na_m$ by $a_n^2\cos(lS)$ here costs at most $36|l|v_j n^{-4/3}$. On $x\le0$ the same frequency derivative has exponential decay. More explicitly for $y=n^{2/3}|x|$ the product $|a_n\partial_\nu a_\nu|$ is bounded by $80n^{-2/3}(1+y)e^{-y^{3/2}/2}$ for $n/2\le\nu\le2n$. This follows by applying the decaying bounds $|\sqrt{\pi}\operatorname{Ai}(t)|\le4(1+t)^{-1/4}e^{-t^{3/2}/3}$ and $|\sqrt{\pi}\operatorname{Ai}'(t)|\le4(1+t)^{1/4}e^{-t^{3/2}/3}$ to both frequencies. Integration costs at most $600|l|v_j n^{-4/3}$ since $\int_0^\infty(1+y)e^{-y^{3/2}/2}dy\le7.5$.

Combining these estimates and dividing by $\sqrt{nm}$ gives the displayed matrix bound. In the remaining cases $\max(n,m)\le2|p-q|$. The global Airy bound $|a_n(x)|\le3|x|^{-1/4}$ gives the result directly, since $\sqrt{nm}\le2|j|$. Finally the weight ratio $n^{s+1}/m^{s+1}\le(1+|p-q|)^{|s+1|}$ gives the Sobolev bound by convolution. For integer $s\ge0$, uniform bounds on $\partial_\phi^{s+5}\partial_x^r V$ for $r=0,1,2$, together with the zero mode, are sufficient.

## Subsequent interactions for a scalar potential

There is also an explicit high-block Neumann bound in the pure Airy equation with the same angular potential and regular Airy continuation below $-d$. Let $d_n(x)=(|x|+n^{-2/3})^{-1/4}$, and let $X_t$ have norm $\|(|n|^t\sup_x|z_n(x)|/d_n(x))_n\|_{\ell^2}$ on $|n|\ge N\ge1$. The model outgoing Green kernel on $I$ is the regular Airy wave at $\min(x,y)$ times the outgoing Airy wave at $\max(x,y)$ divided by their Wronskian of modulus $|n|$. The regular wave is $a_{|n|}$ and the outgoing wave is $a_{|n|}\pm i\sqrt{\pi}|n|^{1/6}\operatorname{Bi}(-|n|^{2/3}x)$. The real Airy bounds just cited, and the corresponding real bounds for $\operatorname{Bi}$, give the envelope
$$
 |G_n(x,y)|\le 200\,d_{|n|}(x)d_{|n|}(y)/|n|.
$$
One may use $10d_{|n|}(x)e^{-|n|S(-x)}$ for the Ai factor and $20d_{|n|}(x)e^{|n|S(-x)}$ for the outgoing factor. The product of the exponentials is at most one in the indicated order. For arguments of modulus at most one the same constants follow from the initial-value bound using $\operatorname{Bi}(0)<.62$ and $\operatorname{Bi}'(0)<.45$.

Set $\Lambda_t=\int_I |x|^{-1/2}\sum_j(1+|j|)^{|t|}|V_j(x)|\,dx$. After high projection on input and output, $GV:X_t\to X_{t+1}$ has norm at most $200\Lambda_t$, since $d_n(y)d_m(y)\le |y|^{-1/2}$. Its norm on $X_t$ is at most $200\Lambda_t/N$. An incoming datum has field $a_{|n|} f_n/\sqrt{|n|}$, of $X_{s+1/2}$ norm at most $10\|f\|_{H^s}$. Outgoing extraction after one interaction, with kernel $a_{|n|}/\sqrt{|n|}$, has norm at most $10\Lambda_t$ from $X_t$ to $H^{t+1/2}$. Hence if $N>200\Lambda_{s+3/2}$, the combined second and higher interactions *within the high block* have $H^s\to H^{s+2}$ norm bounded by
$$
 {20000\Lambda_{s+1/2}\Lambda_{s+3/2}\over 1-200\Lambda_{s+3/2}/N}.
$$
Modes removed by the projection belong to the finite interface problem and its Schur complement.

The proof pays these angular interactions for the scalar-potential Airy model. The actual positive-cap principal-coefficient correction, the optical change of coordinates, the two-sided middle matching, the arithmetic conjugation and the finite Schur inverse retain their own estimates. The nine-mode numerical $b$ in R479 is not an interval input for these operator bounds.
