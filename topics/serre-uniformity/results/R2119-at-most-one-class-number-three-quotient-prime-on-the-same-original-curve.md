# At most one class-number-three quotient prime on the same original elliptic curve

**状态：已证明。** 会话 Astra-serre-272e3495-20261206。源 blob `1dd250afcea8650a2a0c8a7ba002aa55a07fb926`；附节4 blob `f5a4b32233fcbac62b8b0538de59f3ec75c41607`；附节5 blob `9e05d462521e2c23e56c03a546277818e6ad051a`。

Let $E/\mathbf Q$ be non-CM, select any of its actual exceptional nonsplit Cartan normalizer primes $p>37$, and write $k_p$ for their imaginary quadratic quotient fields. Put $N=\gcd_{v_q(j(E))<0}|v_q(j(E))|$, with $N=0$ if $j(E)$ is integral. An empty selection is allowed. In the entire set of selected primes, **at most one** has ordinary class number $h(k_p)=3$. If one does, then
$$
 p\in\{41,47,53,59,107\},\qquad v_p(N)=1,\qquad
 \text{the attained normalizer depth at }p\text{ is one}.
$$
In particular the invariant is nonintegral, some genuine pole has order divisible by $p$ exactly once, and an integral original curve never has a class-number-three quotient. The assertion counts primes over all the class-number-three fields together, including two different fields. Other possible quotient fields on a nonintegral original curve may have different class numbers. Together with the independent class-number-two exclusion, every quotient of an integral original curve has class number one or at least four. The five listed coefficient primes and the field rows below are necessary possibilities; existence of an exceptional non-CM curve is not asserted.

The argument retains the value of one and the same ideal character at all probes in a cyclic class group. It then compares the one actual integral good-fibre trace across different coefficient primes. The earlier general same-class prime bound is effective in a given field discriminant. Its use here supplies the principal-ideal formula at doubled depth. The small-ideal-order result already excludes several rows directly; they are included in the certificate for an independent exhaustion.

## 1. A coherent test when the class group is cyclic of order three

Write $-D$ for the fundamental discriminant of $k=k_p$, and let $p^h$ be an actually attained normalizer level. The original local theorem puts $p$ inert in $k$. Fix the embedding of $\mathcal O_k/p$ in the residual nonsplit Cartan, interchanging it with its conjugate if needed to use the following principal-ideal convention. The doubled local character has precision $p^b$ with
$$
 b=\min(2h,v_p(N))
$$
and $v_p(0)=+\infty$. Its twelfth power $\Lambda$ is unramified on ideals away from $p$ at this precision and satisfies $\Lambda((\alpha))=\alpha^{12}$ for principal ideals prime to $p$. The conjugate diagonal character supplies the other root of the Frobenius polynomial at the same precision. For this exact input see [the doubled character and principal-ideal formula, §4](../results/R2118-effective-same-class-primes-and-all-original-Cartan-depths.md) and [the original inertia formula](../results/R2118-full-depth-inertia-and-principal-ideals.md). We use only the reduction modulo $p$ for the comparisons between ideals, retaining the full stated precision in the integer test that bounds the depth.

At a potentially good rational probe $q\ne p$, choose a Frobenius lift on a totally ramified good extension of residue degree one. The common trace $a$ of the good fibre is integral with $|a|\le2\sqrt q$. If $q$ splits in $k$, the eigenvalue at either ideal above it lies in $\mathcal O_k/p$ with trace $a$ and norm $q$. Ramification of $E$ before this base change is permitted: the twelfth power is unramified away from $p$. If $q$ is inert in $k$, every lift is exterior and $p\mid a$. If $q=p$ and we need its trace as an integer common to other primes, the original curve is potentially supersingular and its good fibre over $\mathbf F_p$ has trace zero. All joint probes below are $q<81$ and no such probe is a true pole, since a pole of an actual $p\ge41$ has $q\ge2p-1$. Thus in the inert case at these probes $a=0$, also at the coefficient prime itself.

For a split $q$, denote by $T_n(t,Q)$ the trace of the $n$th power of a root of $X^2-tX+Q$, namely the recurrence with initial values $2,t$ and coefficients $t,-Q$. If $\mathfrak q$ is not principal, then $\mathfrak q^3=(\alpha)$, with
$$
 \alpha=(t+y\sqrt{-D})/2,\quad t^2+D y^2=4q^3,\quad q\nmid t .
$$
At a potentially good probe
$$
 p^b\mid T_{36}(a,q)-T_{12}(t,q^3).                                      \tag{1}
$$
At a split genuine pole $p^h\mid q-1$. Every difference in (1) is nonzero. Otherwise a root $\pi$ of $X^2-aX+q$ would have $\pi^{36}=\alpha^{12}$ or $\bar\alpha^{12}$ by equality of trace and norm. The twelfth powers are nonreal since their ideals lie over just one of two split primes. Hence $\mathbf Q(\pi)=k$ and the algebraic integer of norm $q$ would generate one of the primes, a contradiction. For first-stage candidate generation, form the positive gcd over nonprincipal probes $q\le83$ of the absolute products
$$
 (q-1)\prod_{0\le a\le2\sqrt q}
       \big(T_{36}(a,q)-T_{12}(t,q^3)\big).
$$
The factor $q-1$ admits a true pole in this first stage. The nonnegative traces suffice because the exponents are even. Factor the integer gcd, keep its prime divisors $p>37$ inert in $k$, and only then test those primes individually. For a surviving $p$ a depth witness is one nonprincipal $q<81$ such that every nonzero Hasse difference has $p$-valuation at most one. This bounds $b$ by one. The local Tate constraint $p^h\mid N$, with the integral case convention, then forces $h=v_p(N)=1$.

To enforce the class law on the residual values, take the first nonprincipal split prime $r$ in the displayed probe range and a generator $\alpha_0=(t_0+y_0\sqrt{-D})/2$ of $\mathfrak r^3$. Write $c=\Lambda(\mathfrak r)\bmod p$. There are two simultaneous requirements:
$$
 c^3=\alpha_0^{12},\qquad
 c=((a+b'\sqrt{-D})/2)^{12},\quad
 a^2+D(b')^2=4r\bmod p,\quad |a|\le2\sqrt r .
$$
Changing $a$ to $-a$ does not change the possible twelfth powers as one varies $b'$. If another rational $q$ splits principally with generator $\gamma$ of norm $q$, the value on one chosen ideal is $\gamma^{12}$. If it splits nonprincipally and $q\ne r$, one of its two prime classes is inverse to $[\mathfrak r]$: the two classes are nontrivial inverses in the cyclic group of order three. Choose $\gamma$ with $(\gamma)=\mathfrak r\mathfrak q$, of norm $rq$. The value on this prime is exactly $\gamma^{12}/c$. To fix the orientation programmatically write $\omega=(1+\sqrt{-D})/2$. The two elements $\alpha_0$ and $\gamma$ have coordinates $((t-y)/2,y)$ in the basis $1,\omega$. In $\mathcal O_k/r=\mathbf F_r\times\mathbf F_r$ each vanishes on exactly one factor, so both vanish on the same factor exactly when the determinant of the two coordinate vectors is zero modulo $r$. Choose the sign of $y$ in $\gamma$ accordingly. The twelfth power removes generator-unit signs (all sixteen fields here have roots of unity $\{\pm1\}$). Every split $q<81$ now has a fixed target value $\lambda_q$, or $c$ itself for $q=r$. Retain the absolute Hasse integers $a$ for which some $b'\bmod p$ satisfies $a^2+D(b')^2=4q\bmod p$ and $((a+b'\sqrt{-D})/2)^{12}=\lambda_q$. Complex conjugation interchanges the prime and the eigenvalue without changing the possible absolute integral traces. No independent change of cubic phase at different primes is made. At inert $q$ enter the one-element set $\{0\}$.

## 2. Enumeration and exclusion across different fields

Watkins proved that there are precisely sixteen imaginary quadratic fields of class number three and that their greatest absolute discriminant is $907$ (Math. Comp. 73 (2004), 907–938, §8 summary table, $N=3$). Enumerating the reduced primitive forms up to that bound gives the sixteen fundamental discriminants in the code. Equivalently for each candidate $D$ enumerate $1\le a\le\sqrt{D/3}$, $-a\le b\le a$, and integral $c=(b^2+D)/(4a)\ge a$ with $\gcd(a,b,c)=1$, taking $b\ge0$ on the boundaries $a=c$ or $|b|=a$. [Mark Watkins, *Class numbers of imaginary quadratic fields*, Math. Comp. 73 (2004), 907–938, Table 4, p. 936](https://www.ams.org/mcom/2004-73-246/S0025-5718-03-01517-5/S0025-5718-03-01517-5.pdf).

For $D=23,31,59,83,107,211,307$ even the gcd and inertness tests leave nothing. The other results list the coefficient prime followed in parentheses by a depth witness $q$ from (1):
$$
\begin{array}{c|l}
D & p\ (q)\\ \hline
139&59\ (7)\\
283&47\ (11)\\
331&47\ (5),\ 59\ (17)\\
379&47\ (5),\ 53\ (5),\ 59\ (5)\\
499&41\ (5),\ 59\ (5)\\
547&59\ (11),\ 107\ (11)\\
643&47\ (7),\ 59\ (7)\\
883&41\ (13),\ 47\ (13)\\
907&47\ (13),\ 59\ (13)
\end{array}
$$
At $D=283,883$ the first stage also permits $53,89$ respectively, and the oriented test removes them at $13,17$. Each of the seventeen displayed rows $(D,p)$ admits just one $c$ in the specified coordinates after all probes.

Suppose now that one curve realizes two states with different coefficient primes. At a joint test place $q<81$, choose the same totally ramified good extension and degree-one Frobenius lift for both. Each of the two sets of permitted absolute Hasse traces must contain the actual $|a_q|$. In the table no surviving $D$ ramifies at a joint probe. This argument applies when the two quotient fields differ and when they agree. Among the $99$ unordered pairs with different $p$ the first prime giving disjoint trace sets is distributed as follows:
$$
\begin{array}{c|rrrrrrr}
 q&5&7&11&13&17&19&23\\ \hline
 \#&59&18&8&4&6&2&2
\end{array}
$$
Thus no two such coefficient primes can occur on the same $E$. The primes in the last table are small enough that none can be one of the actual coefficients. This completes the proof including the cases of a single genuine pole, arbitrarily many poles, and integral input.

## 3. Reproducible integer and finite-field certificate

The following JavaScript uses exact integer recurrences for the large resultants. In field arithmetic all coordinates lie below $108$, so ordinary integer multiplication in the quadratic rings here stays exactly representable. The procedure factors actual gcds and enumerates residue coordinates only at their prime divisors. Auxiliary $q$ are the fixed small rational good-reduction probes and the first-stage probe $83$ with its pole option.

```javascript
const fields=[23,31,59,83,107,139,211,283,307,331,379,499,547,643,883,907];
function prime(n) {
  for(let l=2;l*l<=n;l++)if(n%l===0)return false;
  return n>=2;
}
const qm=Array.from({length:82},(_,i)=>i+2).filter(prime);
function gcd(a,b) {
  if(a<0n)a=-a;if(b<0n)b=-b;
  while(b)[a,b]=[b,a%b];
  return a;
}
function tr(a,q,n) {
  let x=2n,y=BigInt(a);
  for(let i=0;i<n;i++)[x,y]=[y,BigInt(a)*y-BigInt(q)*x];
  return x;
}
function gen(D,n,primitive=0) {
  for(let y=1;D*y*y<=4*n;y++){
    const t=Math.floor(Math.sqrt(4*n-D*y*y));
    if(t*t+D*y*y===4*n && (t-y)%2===0 && !(primitive && t%primitive===0))
      return [t,y];
  }
  return null;
}
function support(n) {
  if(n<=0n)throw Error("nonpositive gcd");
  let a=[];
  for(let l=2n;l*l<=n;l++)if(n%l===0n){
    a.push(Number(l));while(n%l===0n)n/=l;
  }
  if(n>1n){if(n>BigInt(Number.MAX_SAFE_INTEGER))throw Error("unsafe factor conversion");a.push(Number(n));}
  return a;
}
function mod(x,p){return (x%p+p)%p;}
function square(x,p){
  for(let i=0;i<p;i++)if(mod(i*i-x,p)===0)return true;
  return false;
}
function v(x,p){
  if(x===0n)throw Error("unexpected zero");
  let e=0;while(x%BigInt(p)===0n){x/=BigInt(p);e++;}
  return e;
}
function raw(D){
  let G=0n,probes=[];
  for(let q of qm){
    if(D%q===0 || gen(D,q))continue;
    const g=gen(D,q**3,q);if(!g)continue;
    const t=g[0],H=tr(t,q**3,12),diff=[];
    let product=BigInt(q-1);
    for(let a=0;a*a<=4*q;a++){
      const b=tr(a,q,36)-H;
      if(!b)throw Error("principal");
      diff.push(b);product*=b;
    }
    G=gcd(G,product);probes.push([q,diff]);
  }
  return [support(G).filter(p=>p>37 && D%p && !square(-D,p)),probes];
}
function ring(D,p){
  function mul(a,b){
    return [mod(a[0]*b[0]-D*a[1]*b[1],p),mod(a[0]*b[1]+a[1]*b[0],p)];
  }
  function pow(a,k){
    let b=[1,0];
    while(k){if(k%2)b=mul(b,a);a=mul(a,a);k=Math.floor(k/2);}
    return b;
  }
  const coord=(a,b)=>[mod(a*(p+1)/2,p),mod(b*(p+1)/2,p)];
  return {mul,pow,coord,key:a=>a.join(",")};
}
const qp=qm.filter(q=>q<81);
function states(D,p) {
  const {mul,pow,coord,key}=ring(D,p);
  const r=qp.find(q=>!gen(D,q)&&gen(D,q**3,q));
  const [t0,y0]=gen(D,r**3,r),target=key(pow(coord(t0,y0),12));
  function hasse(q){
    let ans=new Map;
    for(let a=0;a*a<=4*q;a++)for(let b=0;b<p;b++)
      if(mod(a*a+D*b*b-4*q,p)===0){
        const k=key(pow(coord(a,b),12));
        if(!ans.has(k))ans.set(k,new Set);
        ans.get(k).add(a);
      }
    return ans;
  }
  const base=hasse(r),result=[];
  for(let [cc,rr] of base){
    const c=cc.split(",").map(Number);
    if(key(pow(c,3))!==target)continue;
    const ci=pow(c,p*p-2),values=[];
    for(let q of qp){
      if(q===r){values.push([...rr]);continue;}
      if(D%q===0)throw Error("unhandled ramified auxiliary");
      const principal=gen(D,q),mixed=principal?null:gen(D,q*r);
      if(!principal&&!mixed){
        const isSplit=q===2?mod(-D,8)===1:square(-D,q);
        if(isSplit)throw Error("missing generator");
        values.push([0]);continue;
      }
      let [t,y]=principal||mixed;
      if(mixed){
        const wrong=z=>mod(((t0-y0)/2)*z-y0*((t-z)/2),r)!==0;
        if(wrong(y))y=-y;
        if(wrong(y))throw Error("no oriented generator");
      }
      let val=pow(coord(t,y),12);
      if(mixed)val=mul(val,ci);
      values.push([...(hasse(q).get(key(val))||[])]);
    }
    if(values.every(v=>v.length))result.push({D,p,c:cc,values});
  }
  return result;
}
let all=[],counts={};
for(let D of fields){
  const [ps,probes]=raw(D);
  const survivors=[];
  for(let p of ps){
    const a=states(D,p);if(!a.length)continue;
    const witness=probes.find(([q,ds])=>q<81 && ds.every(z=>v(z,p)<=1));
    if(!witness)throw Error("depth");
    survivors.push([p,witness[0],a.map(s=>s.c)]);
    all.push(...a);
  }
  console.log(D,ps,survivors);
}
for(let i=0;i<all.length;i++)for(let j=0;j<i;j++){
  const x=all[i],y=all[j];if(x.p===y.p)continue;
  const a=qp.findIndex((q,k)=>!x.values[k].some(t=>y.values[k].includes(t)));
  if(a<0)throw Error("common trace unresolved");
  counts[qp[a]]=(counts[qp[a]]||0)+1;
}
console.log("state count and first disjoint probes",all.length,counts);
```


## 4. Common ordinary primes, exclusion of all class-number-one partners, and the square-denominator rows

Each one of the seventeen actual trace states in §2 also rules out every class-number-one quotient field on the same curve. Thus if some coefficient prime has class-number-three quotient, **every other exceptional prime has quotient class number at least four**. There is no upper bound on a competing coefficient prime in this assertion. Two of the three individual class-three rows with $p=1\bmod4$ have an additional obstruction at the actual denominator.

To see the first assertion, take a small probe $q\ge5$ at which a given state allows only nonzero absolute traces. It is potentially good and its degree-one good fibre is ordinary: $0<|a_q|\le2\sqrt q<q$. Now fix the discriminant $-d$ of a second candidate quotient field. If $q$ is *unramified inert* in this field, any Frobenius lift has exterior image at the second coefficient prime $s$. If $s\ne q$, this forces $s\mid a_q$ for the very same good reduction; if $s=q$, use potential supersingularity at its own exceptional coefficient. Both cases contradict this state, since $s>37>2\sqrt q$ at all the probes in the following table. Only strict inertness is used. Taking the nine possible $d$ in the order $3,4,7,8,11,19,43,67,163$, the entries give one such $q$ for each column. A grouped line applies to each of its listed $p$:
$
\begin{array}{c|l|rrrrrrrrr}
D&p &3&4&7&8&11&19&43&67&163\\\hline
139&59&11&7&13&7&7&13&7&7&7\\
283&47&11&7&13&7&7&13&7&7&7\\
331&47,59&5&19&5&5&17&31&5&5&5\\
379&47,53,59&5&19&5&5&19&37&5&5&5\\
499&41&5&31&5&5&43&31&5&5&5\\
499&59&5&31&5&5&29&29&5&5&5\\
547&59&11&11&13&13&13&13&29&11&11\\
547&107&11&11&13&13&13&13&19&11&11\\
643&47,59&23&7&31&7&7&29&7&7&7\\
883&41,47&17&31&13&13&13&13&29&13&13\\
907&47,59&23&19&13&13&13&13&19&13&13
\end{array}
$
For example these entries are independently generated after the code of §3 by the following loop:
```javascript
for(const x of all){
  const columns=[3,4,7,8,11,19,43,67,163].map(d=>qp.find((q,i)=>
    q>=5 && d%q!==0 && !square(-d,q) && !x.values[i].includes(0)));
  if(columns.some(q=>q===undefined))throw Error("unresolved partner");
  console.log(x.D,x.p,columns);
}
```

The list of nine discriminants is the $N=1$ row of the same class number classification. The prior exclusion of every class-number-two quotient and the common-trace exclusion of all other class-number-three primes then give the assertion about class number at least four.

Here is what the states give for the original two-division sign. Put $B=\operatorname{den}(J)>0$ in lowest terms. In the three rows with $p=1\bmod4$, the squareclass $\delta=[J-1728]$ has the form
$
           \delta=eB\quad\bmod\mathbf Q^{\times 2},\qquad
               e\in\langle-1,2,3,D\rangle .
$
Indeed any $q\ge5$ of positive odd valuation on $J-1728$ has $J$ a unit and potential good inertia of order four (an odd multiple of three for the minimal discriminant valuation, hence three or nine modulo twelve). Its determinant-one image cannot lie in the nonsplit Cartan, where the norm-one subgroup has order $p+1=2\bmod4$. The residual inertia image is faithful since $q\ne p$ and the kernel $1+pM_2(\mathbf Z_p)$ is torsion-free. Such a prime therefore ramifies in the actual field $k$ and must divide $D$. At $q=p$ such a positive contact would require supersingular reduction with $j=1728$ in characteristic $p=1\bmod4$, which is ordinary. At poles the parity of $v_q(J-1728)$ equals that of $v_q(B)$. This proves the squareclass description including both signs and the dyadic and ternary factors.

At $q\ge5$ in the following tests, $q\nmid2\cdot3DB$, so $\delta$ is unramified. The sign of the action on the three nonzero points of $E[2]$ is $\chi_\delta(q)$, because $c_6^2=(J-1728)\Delta$. Compute this sign on the degree-one good fibre using $a_q$. Odd trace gives a three-cycle and sign $+1$. If $a_q$ is even and $q+1-a_q=2\bmod4$, its rational group has precisely one point of order two, giving a transposition and sign $-1$. For even trace either sign choice of the integer $a_q$ gives the same order modulo four.

* For $(D,p)=(379,53)$, the primes $q=5,19,23$ have respectively $|a_q|=1,5,6$, giving signs $+,+,-$. The product of the three Legendre symbols is $+1$ on each generator $-1,2,3,379$ of the possible $e$. By quadratic reciprocity the product on the odd integer $B$ is $(2185/B)$, where $2185=5\cdot19\cdot23$. Consequently
$
                          (2185/B)=-1.
$
* For $(D,p)=(499,41)$, the primes $5,29$ have $|a_q|=1,0$ and signs $+,-$. Their product character is trivial on each of $-1,2,3,499$ and yields
$
                            (145/B)=-1 .
$
In each case at least one true pole of odd order is inert in the displayed real quadratic field. That pole need not be the one where $v_p(|v_qJ|)=1$ from the depth test. These two states are excluded for every square denominator.
* For $(D,p)=(883,41)$ the three primes $5,17,29$ have $|a_q|=0,7,9$ and signs $-,+,+$. If $B$ is a square, among $e\in\langle-1,2,3,883\rangle$ the first condition leaves $\{\pm883,\pm3,\pm2,\pm5298\}$, the second leaves $\{\pm883,\pm2\}$, and the third leaves $\{\pm883\}$. Thus the actual two-division quadratic class must be $883$ or $-883$.

These last three statements concern the $p=1\bmod4$ rows only. They give no square-denominator exclusion for the other rows with $p=3\bmod4$.

## 5. All competing quotient fields when the original odd shifted support is confined

There is an exact further conclusion without any class-number assumption on the competing primes. Let $V$ denote the product of $q\ge5$ of positive odd valuation on $J-1728$. If an actual class-number-three row $(D,p)$ has $V\mid D$, its $p$ is the **only** exceptional prime above $37$ on the original curve, and it has depth one. This applies unconditionally to all three rows with $p=1\bmod4$, by the inertia argument above (which did not require a square denominator).

Indeed every possible competing quotient has odd ramification away from three supported in $V$, by the full all-primes sign inclusion in [R1318](../results/R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md). It is imaginary and each surviving $D$ is prime. Its radicand is therefore $-s$ for
$
             s=1,\ 2,\ 3,\ 6,\ D,\ 2D,\ 3D,\ 6D .
$
For each of the seventeen states all seven possibilities other than $s=D$ are excluded by a strictly inert small test prime with *nonzero* ordinary trace. In the order of the seven columns $1,2,3,6,2D,3D,6D$, the first witnesses are:
$
\begin{array}{c|l|rrrrrrr}
D&p&1&2&3&6&2D&3D&6D\\\hline
139,283&\text{all their rows}&7&7&11&13&11&7&7\\
331&47,59&19&5&5&17&5&5&17\\
379&47,53,59&19&5&5&19&5&5&37\\
499&41,59&31&5&5&43&5&5&31\\
547&59&11&13&11&13&11&29&11\\
547&107&11&13&11&13&11&19&11\\
643&47,59&7&7&23&23&29&7&7\\
883&41,47&31&13&17&13&13&17&13\\
907&47,59&19&13&23&13&13&19&13
\end{array}
$
The same certificate loop uses the seven displayed radicands in place of its nine discriminants and omits $s=D$. At these odd good-fibre tests strict inertness depends just on the radicand. The only remaining field is the original one, where the common-trace theorem has already excluded a second coefficient. This conclusion concerns every second prime and every possible quotient on the same curve, rather than only those of bounded class number.

## 对完整原量词的核对

Watkins 的已发表完整分类提供类数三的绝对判别式界907，本文再枚举该界内的 primitive reduced forms；它不是以搜索范围代替域的穷尽。root独立重算得到正文十六域，并用 BigInt 完整执行全部整数差、gcd、定向剩余环和共同迹证书，得到十七态以及九十九对的首次排除数 $59,18,8,4,6,2,2$。global、kummer分别核对并重算同一证书。代码仅对精确gcd的素因子取剩余值，不做原异常素数范围扫描。

每个原素数都只有自己的唯一真实Cartan商域，故同一 $p$ 的多个候选域不计为多个异常素数。不同 $p$ 的比较始终使用同一原 $E$ 的同一个 good-fibre 整数迹；两个域的Frobenius特征允许不同，迹不能分开选。深度结论同时依赖真实加深模数 $p^{\min(2h,v_p(N))}$ 和原Tate的 $h\le v_p(N)$，所以确实推出 $h=v_p(N)=1$，并排掉整 $J$ 的 $v_p(0)=+\infty$ 情形。较大类数的真实商域及任大正、负接触仍未一般排除。

附节4的153个严格惰性探针由root重算；对每个指定类数三状态，它们同时避开原系数及原pole条件的例外，所用迹皆来自同一原好纤维。$B$ 为奇数，因为任何原pole满足 $q\ge2p-1>2$；二次互反转为 $(2185/B)$、$(145/B)$ 时没有二处遗漏。两种奇阶pole的存在不强称与浅一次的 $p$-阶pole相同。较大类数的另一个原商域仍保留。

附节5的十七态乘七个其他平方类共119个严格惰性探针已由root执行原完整状态代码重算。它排除的第二个商域不限类数；在原 $p\equiv1\pmod4$ 的三行，$V\mid D$ 由正文有限惯性论证自动成立。因此这三行的整条原曲线确实只有一个大于37的异常素数，且深度为一。
