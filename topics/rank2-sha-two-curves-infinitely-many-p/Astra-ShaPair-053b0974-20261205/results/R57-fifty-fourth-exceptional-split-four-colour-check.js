function exceptional219(p,q,i) {
  const mod=x=>(x%q+q)%q;
  function pw(x,n){let a=1;for(x=mod(x);n;n=Math.floor(n/2),x=x*x%q)if(n%2)a=a*x%q;return a;}
  function mul([a,b,c,d],[e,f,g,h]){return [a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e];}
  const flags=[[1,0,0,0],[1,2,0,0],[1,0,2,0],[1,0,0,2]], units=[];
  for(let a of [-1,1])for(let b of [-1,1])for(let c of [-1,1])for(let d of [-1,1])units.push([a,b,c,d]);
  for(let k=0;k<4;k++)for(let t of [-2,2]){let x=[0,0,0,0];x[k]=t;units.push(x);}
  function colour(a,b,c){let cs=[];for(let h=0;h<4;h++){
    let t=flags[h], n=t.reduce((s,y)=>s+y*y,0), w=mul(mul(t,[-1,3*a,3*b,3*c]),[1,-t[1],-t[2],-t[3]]);
    if(units.some(u=>[0,4].some(k=>u.every((v,j)=>(w[j]-n*v-k)%8==0))))cs.push(h);
  }if(cs.length!=1)throw Error("colour");return cs[0];}
  let marks=[];for(let a=1;a<=14;a++)for(let b=-14;b<=14;b++)for(let c=-14;c<=14;c++)if(a*a+b*b+c*c==219)marks.push([mod(-b-c*i),mod(-2*a*i),mod(-b+c*i),colour(a,b,c)]);
  let counts=[0,0,0,0], num=1,den=1, rows=new Set(),R=Math.floor(Math.sqrt(q));
  for(let a=-R;a<=R;a++)if((a-1)%4==0)for(let b=-2*Math.floor(R/2);b<=R;b+=2)for(let c=-2*Math.floor(R/2);c<=R;c+=2){let z=q-a*a-b*b-c*c;if(z<0)continue;let w=Math.floor(Math.sqrt(z));if(w*w!=z)continue;for(let e of new Set([w,-w])){
    let m=mod(a+b*i),t=mod(c-e*i),r=mod(c+e*i), x=m?mod(-t*pw(m,q-2)):t?q:r?mod((a-b*i)*pw(r,q-2)):q;
    if(rows.has(x))throw Error("kernel");rows.add(x);
    let parity=[b/2,c/2,e/2],h=flags.findIndex(t=>[0,1].some(j=>parity.every((v,k)=>(v-t[k+1]/2-j)%2==0)));counts[h]++;
    for(let [A,B,C,k] of marks){let F=x==q?A:mod((A*x%q+B)*x+C);if(!F)throw Error("split");den=den*F%q;if(h==k)num=num*pw(F,4)%q;}
  }}
  if(rows.size!=q+1||marks.length!=48)throw Error("count");
  let B=num*pw(den,q-2)%q,e=(q-1)/p,fs=[],n=q-1;for(let j=2;j*j<=n;j++)if(n%j==0){fs.push(j);while(n%j==0)n/=j;}if(n>1)fs.push(n);let g=2;while(fs.some(l=>pw(g,(q-1)/l)==1))g++;
  let b=pw(B,e),w=pw(g,e),t=0;while(pw(w,t)!=b)t++;
  return {counts,B,b,g,t};
}
console.log(exceptional219(29,17053,292));
