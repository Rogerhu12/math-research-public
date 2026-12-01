'use strict';
const fs=require('fs'),vm=require('vm'),path=require('path'),crypto=require('crypto');
const source=fs.readFileSync(path.join(__dirname,'3f95_strong_waist_positive_variable_collar.cjs'),'utf8');
if(crypto.createHash('sha256').update(source).digest('hex')!=='0e7199bfe2bb18a1131042f5558a0a2263f894d96c18d8beff5974fae242fbac')throw Error('R449 evaluator mismatch');
const {prepareSoft,endpoint,rat,sub}=vm.runInNewContext(source+';({prepareSoft,endpoint,rat,sub})',{require,module:{exports:{}},__dirname});
const grid=prepareSoft(512),first=endpoint(grid,rat(7,40),59258),last=endpoint(grid,rat(1,5),69025);
const decrease=sub(first.chord,last.chord);
if(decrease[0]<=.00000153)throw Error('endpoint chord');
console.log(JSON.stringify({stage:'R449-terminal-subinterval',first,last,decrease,coverage:'7/40 to 1/5 inside the R449 global graph'}));
