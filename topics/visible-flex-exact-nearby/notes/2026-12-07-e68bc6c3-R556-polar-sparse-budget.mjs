function budget(power,T,south,north,raw){
 const J=2**power,B=7.8,s=10,b=.775,K=75318,r=.00075,tail=.000015;
 const p=Math.PI,lower=d=>2*J*(p*d-(p*d)**3/6);
 const d0=lower(T/J), L=lower(.00001302626468416-T/J-b*K/J**2);
 const split=Math.floor(.09615*J/(2*(T+b)))-1;
 const e=2*4.01e18*4.31*Math.exp(-r*split)+1e-15;
 const cFull=raw+2/Math.sqrt(3)*(south+north);
 const cE=raw+(1/Math.sqrt(3)+p*(T+b)/J)*(south+north);
 const normalization=(s*cFull+(s+2.435)*B+2*s*2.435)/(J-s)+2*2.435**3/(3*J**2)+1e-12;
 const h=cFull+normalization,en=cE+normalization;
 const spent=en+e+((B+tail)/Math.sqrt(L)+(h+tail)/Math.sqrt(d0))**2/(1-(B+h)/d0);
 if(split<=K||spent>=.1464809701)throw Error('uncertified cap budget');
 return {J,T,south,north,raw,spent,margin:.1464809701-spent};
}
const rows=[[26,42,.049163102,.119037334,.034],[27,84,.037441384,.086227207,.0676],[28,166,.029142910,.065767121,.088]];
console.log(JSON.stringify(rows.map(row=>budget(...row)),null,2));
