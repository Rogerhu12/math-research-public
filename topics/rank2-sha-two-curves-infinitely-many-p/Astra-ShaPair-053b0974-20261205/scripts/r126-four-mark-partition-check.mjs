function checkFourMarkPartition(){
 const base=[[-5,5,-13],[7,-7,11],[13,-1,-7],[1,-13,-7]];
 const canon=v=>v[0]<0?v.map(x=>-x):v.slice(),key=v=>canon(v).join(","),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),label=v=>{const a=v.map(Math.abs);return a.slice().sort((x,y)=>x-y).join(",")==="5,5,13"?0:1+a.indexOf(Math.max(...a));};
 const rows=[];for(let a=1;a<15;a++)for(let b=-14;b<=14;b++)for(let c=-14;c<=14;c++)if(a*a+b*b+c*c===219)rows.push([a,b,c]);
 const perms=[];for(let a=0;a<3;a++)for(let b=0;b<3;b++)if(a!==b)for(let c=0;c<3;c++)if(a!==c&&b!==c)perms.push([a,b,c]);
 const group=[];for(const p of perms){let inv=0;for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)if(p[i]>p[j])inv++;for(const x of[-1,1])for(const y of[-1,1])for(const z of[-1,1])if((inv%2?-1:1)*x*y*z===1)group.push(v=>[x*v[p[0]],y*v[p[1]],z*v[p[2]]]);}
 const blocks=new Map;for(const g of group){const vs=base.map(g).map(canon).sort((x,y)=>key(x).localeCompare(key(y)));blocks.set(vs.map(key).join("|"),vs);}
 const multiplicity={};for(const vs of blocks.values()){if(vs.map(label).sort().join(",")!=="0,1,2,3")throw Error("block colours");for(const v of vs)multiplicity[key(v)]=(multiplicity[key(v)]||0)+1;}
 if(rows.length!==48||group.length!==24||blocks.size!==12||Object.keys(multiplicity).length!==48||Object.values(multiplicity).some(x=>x!==1))throw Error("partition");
 const adjacency=rows.map((r,i)=>rows.flatMap((s,j)=>j!==i&&Math.abs(dot(r,s))===21?[j]:[]));if(adjacency.some(a=>a.length!==2))throw Error("degree");
 const seen=new Set,sizes=[];for(let i=0;i<48;i++)if(!seen.has(i)){const stack=[i];let n=0;while(stack.length){const j=stack.pop();if(seen.has(j))continue;seen.add(j);n++;stack.push(...adjacency[j]);}sizes.push(n);}if(sizes.some(n=>n!==4))throw Error("cycles");
 return {marks:rows.length,groupOrder:group.length,blocks:blocks.size,uniqueMultiplicity:true,graphComponentSizes:sizes,baseLabels:base.map(label),baseGram:base.map(r=>base.map(s=>dot(r,s)))};
}

console.log(JSON.stringify(checkFourMarkPartition(), null, 2));
