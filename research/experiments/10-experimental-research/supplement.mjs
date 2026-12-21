import * as T from 'three'
import * as B from '@babylonjs/core'
B.Logger.LogLevels=0
let metrics={},cases=[]
if(process.argv[2]==='X02'){
 const declaration={diagnostic:{code:'string',frame:'number'},retention:'short'}
 let order=Array.from({length:20},(_,i)=>(i*7+3)%20)
 for(let j of order){
 let i=Math.floor(j/2),alter=j%2,doc={diagnostic:{code:'E'+i,frame:i},retention:'short'}
 if(alter)doc.diagnostic['alias'+i]=i
 let names=Object.keys(doc.diagnostic).some(k=>!(k in declaration.diagnostic))
 let alert=names||doc.retention!==declaration.retention||Object.entries(declaration.diagnostic).some(([k,t])=>typeof doc.diagnostic[k]!==t)
 cases.push({j,doc,names,alert,alter})
 }
 metrics={miss_count:cases.filter(a=>a.alter&&!a.alert).length,false_count:cases.filter(a=>!a.alter&&a.alert).length,names_missed_count:cases.filter(a=>a.alter&&!a.names).length,intact_count:cases.filter(a=>a.doc.diagnostic.code==='E'+Math.floor(a.j/2)).length}
}else{
 const rule={version:1,id:'lamp',event:'activate',condition:'permitted',from:'off',to:'on',actions:{visible:true,x:3,red:.25},expected:['on',true,3,.25]}
 let engine=new B.NullEngine(),scene=new B.Scene(engine)
 for(let host of ['three','babylon'])for(let event of ['activate','other'])for(let permitted of [true,false]){
 let t=host==='three',m=t?new T.Mesh(new T.BoxGeometry(),new T.MeshBasicMaterial()):new B.Mesh('lamp',scene)
 m.name='lamp';if(!t)m.material=new B.StandardMaterial('mat',scene)
 let visibility=t?'visible':'isVisible',color=t?'color':'diffuseColor'
 m[visibility]=false
 let state='off',input={event,permitted},p=JSON.parse(JSON.stringify(rule))
 if(p.version===1&&p.id===m.name&&input.event===p.event&&input[p.condition]&&state===p.from){
 state=p.to;m[visibility]=p.actions.visible;m.position.x=p.actions.x;m.material[color].r=p.actions.red
 }
 let observed=JSON.parse(JSON.stringify([state,m[visibility],m.position.x,m.material[color].r]))
 let expected=event==='activate'&&permitted?rule.expected:['off',false,0,1]
 cases.push({host,input,p,observed,expected,ok:String(observed)===String(expected)})
 }
 metrics.fail_count=cases.filter(c=>!c.ok).length
 engine.dispose()
}
console.log(JSON.stringify({metrics,cases,peak_native:process.resourceUsage().maxRSS*1024}))
