import assert from 'node:assert/strict';
import {readdir,readFile} from 'node:fs/promises';
import {test} from 'node:test';
import {createServer} from 'vite';

const vite=await createServer({configFile:false,appType:'custom',server:{middlewareMode:true,hmr:false},optimizeDeps:{noDiscovery:true}});
const load=name=>vite.ssrLoadModule('/app/'+name+'.ts');
const {submitTask,emptyTask}=await load('lesson-work');
const {verifiedAnswerUnit}=await load('content/verified-answer-units');
const {appendKnowledgeAttempt,lessonMastery}=await load('knowledge');
const {assessmentScore,saveAssessmentScore}=await load('assessment-score');
const {getAreaTest}=await load('content/area-tests');
const {grades}=await load('content/index');
const {tasksForLesson}=await load('content/enhancements');
const springChecksByGrade={
 6:(await load('content/spring6/checks')).springChecks,
 7:(await load('content/spring7/checks')).checks7,
 8:(await load('content/spring8/checks')).checks8,
};
await vite.close();

const submit=(value,task)=>submitTask({...emptyTask(),value},task);
test('LOG-06: every recorded target still matches the original task and input examples',async()=>{
 const root=new URL('../qa/phase2c/grade6/',import.meta.url);
 const tasks=new Map(grades[0].areas.flatMap(area=>[
  ...area.lessons.flatMap(lesson=>tasksForLesson(lesson.id,lesson.tasks)),
  ...getAreaTest(6,area.id)
 ]).map(task=>[task.id,task]));
 const reviewed=new Set();
 for(const folder of await readdir(root,{withFileTypes:true})){
  if(!folder.isDirectory())continue;
  let evidence;
  try{evidence=JSON.parse(await readFile(new URL(folder.name+'/units.json',root),'utf8'));}
  catch(error){if(error.code==='ENOENT')continue;throw error;}
  for(const row of evidence.filter(item=>item.unitAccepted===false&&item.requiredUnit)){
   const unitless=new Set(['ot6-7','o6-nt-3','o6-nt-7']);
   const task=tasks.get(row.id);
   if(unitless.has(row.id)){
    assert.equal(verifiedAnswerUnit(row.id),undefined);
    assert.equal(submit(task.answer+' '+row.requiredUnit,task).feedback,'wrong',row.id);
    continue;
   }
   const verified=row.id==='ot6-2'?'cm':row.requiredUnit;
   assert.equal(verifiedAnswerUnit(row.id),verified,row.id);
   if(verified!==row.requiredUnit)assert.equal(submit(task.answer+' '+row.requiredUnit,task).feedback,'wrong',row.id);
   assert.equal(task?.kind,'input',row.id);
   assert.equal(submit(task.answer,task).result?.firstCorrect,true,row.id);
   assert.equal(submit(task.answer+' '+verified,task).result?.firstCorrect,true,row.id);
   assert.equal(submit(task.answer+' kg',task).feedback,'wrong',row.id);
   reviewed.add(row.id);
  }
 }
 assert.equal(reviewed.size,90);
});

test('LOG-06: exact compatible conversions; no implicit units elsewhere',()=>{
 const m={id:'t8-9',kind:'input',answer:'7,5',answerUnit:'m'};
 for(const value of ['7,5m','750cm','15/2 m','7.5e0m','7.5e0','7 1/2 m'])assert.equal(submit(value,m).feedback,'correct',value);
 for(const value of ['7,5kg','7.5cm','750cm²','7 5m','7,50000000000000001 m','7.5e99m','1 2 cm','7.5 m kg'])assert.equal(submit(value,m).feedback,'wrong',value);
 const area={kind:'input',answer:'1',answerUnit:'m²'};
 for(const value of ['10000cm²','10000 cm^2','10000cm2'])assert.equal(submit(value,area).feedback,'correct',value);
 assert.equal(submit('100cm',area).feedback,'wrong');
 assert.equal(submit('140°',{id:'sw-r5-angle-0',kind:'input',answer:'140'}).feedback,'correct');
 assert.equal(submit('140°',{id:'other',kind:'input',answer:'140'}).feedback,'wrong');
 assert.equal(submit('−3 °Ц на сат',{id:'ow-md-context-0',kind:'input',answer:'−3'}).feedback,'correct');
});

test('LOG-08: older lesson stays rated beyond 500 attempts elsewhere',()=>{
 const make=(lessonId,i)=>({taskId:'t-'+i,lessonId,skill:'s',level:'basic',source:'lesson',at:i,firstCorrect:true,usedSolution:false});
 let history=Array.from({length:30},(_,i)=>make('older',i));
 const expected=lessonMastery(history,'older');
 for(let i=30;i<2500;i++)history=appendKnowledgeAttempt(history,make('other',i));
 assert.deepEqual(lessonMastery(history,'older'),expected);
 assert.deepEqual(history.filter(a=>a.lessonId==='older').map(a=>a.at),Array.from({length:12},(_,i)=>i+18));
 assert.equal(history.length,512);
 assert.deepEqual(history.slice(-500).map(a=>a.at),Array.from({length:500},(_,i)=>i+2000));
 assert.equal(lessonMastery(history,'unseen').band,'unrated');
});

test('equal-length area checks do not share a best score; order and legacy history are preserved',()=>{
 let example;
 for(const grade of grades)for(const area of grade.areas){
  const a=getAreaTest(grade.id,area.id,new Set(area.lessons.slice(0,1).map(l=>l.id)));
  const b=getAreaTest(grade.id,area.id);
  if(a.length>=2&&a.length===b.length&&a.some((item,i)=>item.id!==b[i].id))example={a,b,areaId:area.id};
 }
 assert.ok(example,'a real same-length pair exists');
 const {a,b,areaId}=example;
 const legacy={best:8,last:7,total:10};
 const first=saveAssessmentScore({[areaId]:legacy},areaId,a,a.length);
 assert.equal(assessmentScore(first,areaId,[...a].reverse()).best,a.length);
 assert.equal(assessmentScore(first,areaId,b),undefined);
 const second=saveAssessmentScore(first,areaId,b,1);
 assert.deepEqual(second[areaId],legacy);
 assert.equal(assessmentScore(second,areaId,b).best,1);
 assert.equal(assessmentScore(second,areaId,a).best,a.length);
 assert.equal(assessmentScore(second,areaId,[{...a[0],answer:'changed'},...a.slice(1)]),undefined);
});

test('G7-008: asks for a fraction only on the explicitly marked task',()=>{
 const task=grades[1].areas.flatMap(a=>a.lessons.flatMap(l=>l.tasks)).find(t=>t.id==='s7-podaci-8');
 assert.equal(task.answerForm,'fraction');
 for(const v of ['21/5','42 / 10'])assert.equal(submit(v,task).feedback,'correct',v);
 for(const v of ['4,2','4.2','4 1/5','21/0','20/5'])assert.equal(submit(v,task).feedback,'wrong',v);
 assert.equal(submit('4,2',{...task,answerForm:undefined}).feedback,'correct');
});

test('LOG-06: new explicitly requested units across all three grades, with format exclusions',async()=>{
 const evidence=JSON.parse(await readFile(new URL('../qa/phase3/verified-units-round2.json',import.meta.url),'utf8'));
 const tasks=new Map(grades.flatMap(g=>[
  ...g.areas.flatMap(a=>[...a.lessons.flatMap(l=>tasksForLesson(l.id,l.tasks)),...getAreaTest(g.id,a.id)]),
  ...[...springChecksByGrade[g.id].values()].flatMap(c=>c.items)
 ]).map(t=>[t.id,t]));
 assert.equal(new Set(evidence.approved.map(row=>row.id)).size,278);
 assert.equal(evidence.excluded.length,71);
 for(const {id,unit} of evidence.approved){
  const t=tasks.get(id);
  assert.equal(t?.kind,'input',id);
  assert.equal(verifiedAnswerUnit(id),unit,id);
  assert.equal(submit(t.answer,t).result?.firstCorrect,true,id+' original');
  assert.equal(submit(t.answer+' '+unit,t).result?.firstCorrect,true,id+' with '+unit);
  assert.equal(submit(t.answer+' wrong',t).feedback,'wrong',id+' invalid unit');
 }
 for(const {id} of evidence.excluded)assert.equal(verifiedAnswerUnit(id),undefined,id);
 const volume=tasks.get('s8-tela-8');
 for(const value of ['100 l','100000 cm³','0,1 m³','100000ml'])assert.equal(submit(value,volume).feedback,'correct',value);
 for(const value of ['100 cm³','100 dm²','100l l'])assert.equal(submit(value,volume).feedback,'wrong',value);
 const pi=tasks.get('s8-kupa-6');
 for(const value of ['100π l','100*pi l'])assert.equal(submit(value,pi).feedback,'correct',value);
 for(const value of ['314 l','100π m²'])assert.equal(submit(value,pi).feedback,'wrong',value);
 const algebra=tasks.get('s7-polinomi-7');
 assert.equal(submit('4x+5 cm',algebra).feedback,'correct');
 assert.equal(submit('4x+5 cm²',algebra).feedback,'wrong');
});
