import assert from 'node:assert/strict';
import {test} from 'node:test';
import {createServer} from 'vite';
const vite=await createServer({configFile:false,appType:'custom',server:{middlewareMode:true,hmr:false},optimizeDeps:{noDiscovery:true}});
const {triangleFromAngles,pythagorasModel,talesModel}=await vite.ssrLoadModule('/app/interactive-geometry.ts');
await vite.close();
const sub=(a,b)=>[a[0]-b[0],a[1]-b[1]];
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1];
const det=(a,b)=>a[0]*b[1]-a[1]*b[0];
const length=v=>Math.hypot(...v);
const area=p=>Math.abs(p.reduce((v,a,i)=>v+det(a,p[(i+1)%p.length]),0))/2;
const close=(x,y)=>assert.ok(Math.abs(x-y)<1e-8,`${x} ≠ ${y}`);

test('every slider combination draws true triangle angles including obtuse and boundary cases',()=>{
 let count=0;
 for(let a=10;a<=160;a++)for(let b=10;b<=170-a;b++){
  const {vertices:p,angles}=triangleFromAngles(a,b);
  for(let i=0;i<3;i++){
   const u=sub(p[(i+1)%3],p[i]),v=sub(p[(i+2)%3],p[i]);
   close(Math.atan2(Math.abs(det(u,v)),dot(u,v))*180/Math.PI,angles[i]);
  }
  assert.ok(area(p)>0);
  count++;
 }
 assert.equal(count,11476);
});

test('squares share every true side, are outward, and sum to the hypotenuse-square area',()=>{
 for(let a=2;a<=12;a++)for(let b=2;b<=12;b++){
  const {vertices:v,squares,total}=pythagorasModel(a,b);
  const sizes=[a,b,Math.hypot(a,b)];
  const contacts=[[v[0],v[1],v[2]],[v[2],v[0],v[1]],[v[1],v[2],v[0]]];
  for(let i=0;i<3;i++){
   const {corners:p}=squares[i];
   assert.deepEqual(p.slice(0,2),contacts[i].slice(0,2));
   for(let j=0;j<4;j++){
    const a=sub(p[(j+1)%4],p[j]),b=sub(p[(j+2)%4],p[(j+1)%4]);
    close(length(a),sizes[i]);close(dot(a,b),0);
   }
   const direction=sub(p[1],p[0]);
   assert.ok(det(direction,sub(p[2],p[0]))*det(direction,sub(contacts[i][2],p[0]))<0);
   close(area(p),sizes[i]**2);
  }
  close(area(squares[0].corners)+area(squares[1].corners),area(squares[2].corners));
  close(total,a*a+b*b);
 }
});

test('shifting Tales intersection preserves parallelism and all three ratios',()=>{
 for(let percent=10;percent<=90;percent++){
  const {A,B,C,M,N,ratio}=talesModel(percent/10);
  assert.ok(ratio>0&&ratio<1);
  close(det(sub(M,A),sub(B,A)),0);
  close(det(sub(N,A),sub(C,A)),0);
  close(det(sub(M,N),sub(B,C)),0);
  close(length(sub(M,A))/length(sub(B,A)),percent/100);
  close(length(sub(N,A))/length(sub(C,A)),percent/100);
  close(length(sub(M,N))/length(sub(B,C)),percent/100);
 }
});
