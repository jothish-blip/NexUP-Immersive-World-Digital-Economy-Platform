import * as T from 'three'
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js'
import * as B from '@babylonjs/core'
import '@babylonjs/loaders/glTF/index.js'
import {GLTFFileLoader} from '@babylonjs/loaders/glTF/glTFFileLoader.js'
import validator from 'gltf-validator'
B.Logger.LogLevels=0
globalThis.ProgressEvent??=class{constructor(t,p){Object.assign(this,p)}}
const engine=new B.NullEngine(), metrics={}, cases=[]
function asset(i,alter){
 let k=alter?i%3:-1
 let data=new Float32Array([0,0,0,1,0,0,0,1,0, 0,0,1,0,0,1, k===1?0:.25,0,1,0,0,1, 0,.5,1, 0,0,0,k===2?0:1,0,0,2,0,0])
 return {asset:{version:'2.0'},buffers:[{byteLength:data.byteLength,uri:'data:application/octet-stream;base64,'+Buffer.from(data.buffer).toString('base64')}],
 bufferViews:[0,9,15,21,24].map((n,j)=>({buffer:0,byteOffset:n*4,byteLength:[36,24,24,12,36][j]})),
 accessors:['VEC3','VEC2','VEC2','SCALAR','VEC3'].map((type,j)=>({bufferView:j,componentType:5126,count:3,type,...(j===0?{min:[0,0,0],max:[1,1,0]}:j===3?{min:[0],max:[1]}:{})})),
 meshes:[{primitives:[{attributes:{POSITION:0,TEXCOORD_0:1,TEXCOORD_1:2}}]}],nodes:[{name:'probe',mesh:0,extras:{key:k===0?-1:i}}],scene:0,scenes:[{nodes:[0]}],animations:[{samplers:[{input:3,output:4,interpolation:'LINEAR'}],channels:[{sampler:0,target:{node:0,path:'translation'}}]}]}
}
if(process.argv[2]==='X01'){
 let extra=new Set()
 Object.assign(metrics,{false_count:0,miss_count:0,validator_errors_count:0,validator_warnings_count:0})
 for(let i=0;i<12;i++)for(let alter of [false,true]){
 let doc=asset(i,alter), s=JSON.stringify(doc), v=(await validator.validateString(s)).issues
 metrics.validator_errors_count+=v.numErrors;metrics.validator_warnings_count+=v.numWarnings
 let t=await new GLTFLoader().parseAsync(s,''),o=t.scene.getObjectByName('probe'),mix=new T.AnimationMixer(t.scene),action=mix.clipAction(t.animations[0])
 action.setLoop(T.LoopOnce,1);action.clampWhenFinished=true;action.play()
 let times=[0,.5,1],three=[o.userData.key,o.geometry.getAttribute('uv1').getX(0),...times.map(x=>{mix.setTime(x);return o.position.x})]
 let scene=new B.Scene(engine);scene.useRightHandedSystem=true
 await new GLTFFileLoader().importMeshAsync(null,scene,{json:doc},'')
 let m=scene.getMeshByName('probe'),g=scene.animationGroups[0],babylon=[m.metadata?.gltf?.extras?.key,m.getVerticesData('uv2')[0],...times.map(x=>g.targetedAnimations[0].animation.evaluate(x*g.to).x)]
 let expected=[i,.25,0,1,2]
 for(let values of [three,babylon]){
 let bad=expected.some((x,j)=>!(Math.abs(x-values[j])<=1e-5))
 if(alter&&!bad)metrics.miss_count++
 if(!alter&&bad)metrics.false_count++
 if(alter&&bad&&!v.numErrors&&!v.numWarnings)extra.add(i%3)
 }
 cases.push({i,alter,expected,three,babylon,v});scene.dispose()
 }
 metrics.extra_classes_count=extra.size
}else{
 let program=JSON.stringify({version:1,steps:['activate','move','tint']})
 for(let host of ['three','babylon']){
 let s=new B.Scene(engine)
 function create(){
 if(host==='three')return new T.Mesh(new T.BoxGeometry(),new T.MeshBasicMaterial())
 let m=new B.Mesh('probe',s);m.material=new B.StandardMaterial('mat',s);return m
 }
 let read=m=>host==='three'?[m.visible,m.position.x,m.material.color.r]:[m.isVisible,m.position.x,m.material.diffuseColor.r]
 let setters=host==='three'?[(m,x)=>m.visible=x,(m,x)=>m.position.x=x,(m,x)=>m.material.color.r=x]:[(m,x)=>m.isVisible=x,(m,x)=>m.position.x=x,(m,x)=>m.material.diffuseColor.r=x]
 for(let mode of ['native','json']){
 let m=create(),id=host+'_'+mode,fail=0
 function apply(allow,source){
 if(!allow)return 'deny'
 if(mode==='native'){
 if(source!==program)return 'invalid'
 if(host==='three'){m.visible=true;m.position.x=3;m.material.color.r=.25}
 else{m.isVisible=true;m.position.x=3;m.material.diffuseColor.r=.25}
 }else{
 let p=JSON.parse(source),keys=['activate','move','tint']
 if(p.version!==1||p.steps.some(k=>!keys.includes(k)))return 'invalid'
 for(let key of p.steps){let j=keys.indexOf(key);setters[j](m,[true,3,.25][j])}
 }
 return 'ok'
 }
 for(let [allow,src,out] of [[false,program,'deny'],[true,program.replace('1','2'),'invalid'],[true,program.replace('move','jump'),'invalid'],[true,program,'ok']]){
 setters.forEach((fn,j)=>fn(m,[false,0,1][j]))
 let result=apply(allow,src),state=read(m),target=out==='ok'?[true,3,.25]:[false,0,1]
 fail+=Number(result!==out||String(state)!==String(target))
 cases.push({id,src,allow,result,state,target})
 }
 let saved=JSON.stringify(read(m));m=create();setters.forEach((fn,j)=>fn(m,JSON.parse(saved)[j]))
 fail+=Number(JSON.stringify(read(m))!==saved)
 let start=performance.now();for(let j=0;j<10000;j++)apply(true,program)
 metrics[id+'_ms']=performance.now()-start;metrics[id+'_fail_count']=fail
 }
 s.dispose()
 }
}
engine.dispose()
console.log(JSON.stringify({metrics,cases,peak_native:process.resourceUsage().maxRSS*1024}))
