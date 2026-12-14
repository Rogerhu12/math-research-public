// Plain Node, no dependencies. Floating point experiment only.
// The evolving coordinate is accumulated parallel turning divided by Q.
function develop(N) {
  const p=.035, alpha=.139, blend=.025, tip=1.005, stop=1.59
  const half=Math.PI/2, dt=.5/N, steps=Math.floor(stop/dt)
  function radius(t) {
    const s=Math.max(-1, Math.min(1,(t-alpha)/blend))
    const blendWeight=.5+.75*s-.25*s*s*s
    const shallow=p*(1+.6*Math.min(1, (t/alpha)**2))
    return (1-blendWeight)/shallow+blendWeight*tip
  }
  let L=0,T=0,P=0
  for (let i=0;i<500;i++) {
    const t=half*(i+.5)/500, w=half*radius(t)/500
    L+=w*Math.cos(t)
    T+=w*Math.sin(t)
    P+=w
  }
  P/=half
  const gap=L-T
  let Q=half,d=0,zl=0,zs=0,al=0,as=0,B=0,peak=0,maxCFL=0
  const array=()=>new Float64Array(N+1)
  const R=array(), S=array(), m=array(), v=array(), q=array()
  for(let i=0;i<=N;i++) v[i]=radius(half*i/N)
  for(let j=0;j<=steps;j++) {
    let k2=1
    for(let i=0;i<=N;i++) {
      const a=1/v[i]
      k2=Math.min(k2,a+m[i]*m[i]/(1+a))
    }
    const k=.996*Math.sqrt(k2)
    k2=k*k
    const h=d/P
    let g=0
    for(let i=0;i<=N;i++) {
      R[i]=v[i]*(1+m[i]/k)
      S[i]=v[i]*(1-m[i]/k)
      const rate=-h*k2*R[i]*S[i], a=1/v[i], n=-k2*R[i]*S[i]*a
      peak=Math.max(peak,(Math.abs(a+n)+Math.hypot(a-n,2*m[i]))/2)
      q[i]=g+rate*Q/(2*N)
      g+=rate*Q/N
    }
    const q0=q[0], qd=q[N]-q0
    if(j===steps) return {N,y:j*dt,gap,L,T,zl,zs,al,as,P,d,B,peak,maxCFL}
    B+=dt*(Math.cos(al)-Math.cos(as)-d*(as-al))
    al+=dt*k2*v[N]
    as+=dt*k2*v[0]
    L+=dt*Math.sin(al)
    T+=dt*Math.sin(as)
    zl+=dt*Math.cos(al)
    zs+=dt*Math.cos(as)
    for(let i=0;i<=N;i++) {
      const drift=q[i]-q0-qd*i/N, r=R[i], s=S[i], c=N*dt/Q
      maxCFL=Math.max(maxCFL,c*(k+Math.abs(drift)))
      if(Math.abs(drift)>k || maxCFL>1) throw Error("check time step or upwind direction")
      const r1=r+dt*h*s*(1+k2*r*r)+c*(k+drift)*((i?R[i-1]:S[1])-r)
      const s1=s+dt*h*r*(1+k2*s*s)+c*(k-drift)*((i<N?S[i+1]:R[N-1])-s)
      v[i]=(r1+s1)/2
      m[i]=k*(r1-s1)/(r1+s1)
    }
    Q+=dt*qd
    P+=d*dt
    d+=k2*P*dt
  }
}
for(const n of [100,200,400,800,1600]) console.log(JSON.stringify(develop(n)))
