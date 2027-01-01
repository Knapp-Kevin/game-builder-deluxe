import fs from 'node:fs'
import { Jaeger } from '@freesewing/jaeger'
import { Simon } from '@freesewing/simon'
const measurements={biceps:335,chest:1040,hips:1000,waist:895,hpsToBust:270,hpsToWaistBack:455,neck:400,shoulderToShoulder:460,shoulderSlope:13,waistToArmpit:260,waistToHips:195,shoulderToElbow:340,shoulderToWrist:625,wrist:180}
for (const [name,C] of [['jaeger',Jaeger],['simon',Simon]]) {
 const pattern=new C({measurements,sa:0,complete:true,layout:false}).draft()
 console.log(name,'props',Object.keys(pattern),'logs',JSON.stringify(pattern.getLogs()).slice(0,800))
 console.log('parts',pattern.parts && Object.keys(pattern.parts),pattern.parts && Object.keys(pattern.parts[0]||{}))
 fs.writeFileSync(name+'.svg',pattern.render())
 let parts=pattern.parts?.[0] || pattern.parts;
 let o={}
 for(const [n,p] of Object.entries(parts||{})) {
   console.log(n,Object.keys(p),Object.keys(p.paths||{}).filter(k=>!p.paths[k].hidden).join(','))
   o[n]={points:Object.fromEntries(Object.entries(p.points||{}).map(([k,v])=>[k,[v.x,v.y]])),paths:Object.fromEntries(Object.entries(p.paths||{}).map(([k,v])=>[k,{ops:v.ops,attributes:v.attributes,hidden:v.hidden}]))}
 }
 fs.writeFileSync(name+'.json', JSON.stringify(o))
}
