import {createServer} from 'vite';
const v=await createServer({configFile:false,appType:'custom',server:{middlewareMode:true,hmr:false},optimizeDeps:{noDiscovery:true}});
try{
 const load=name=>v.ssrLoadModule('/app/'+name+'.ts');
 const {grades}=await load('content/index');
 const {tasksForLesson}=await load('content/enhancements');
 const {getAreaTest}=await load('content/area-tests');
 const {verifiedAnswerUnit}=await load('content/verified-answer-units');
 const {springChecks}=await load('content/spring6/checks');
 const {checks7}=await load('content/spring7/checks');
 const {checks8}=await load('content/spring8/checks');
 const aggregate=grades.flatMap(g=>[
  ...g.areas.flatMap(a=>[...a.lessons.flatMap(l=>tasksForLesson(l.id,l.tasks)),...getAreaTest(g.id,a.id)]),
  ...[...({6:springChecks,7:checks7,8:checks8}[g.id]).values()].flatMap(c=>c.items)
 ].map(t=>[g.id,t]));
 const unique=new Map(aggregate.map(([grade,task])=>[task.id,{grade,task}]));
 const explicit=/\bu\s*(cm[²³]?|mm[²³]?|dm[²³]?|km[²³]?|m[²³]?|l|litri(?:ma)?|stepenima|metrima|dinarima|kg|gramima|sekundama|minutima|satima)(?![\p{L}\d])|\bu\s*°C\b/iu;
 for(const [id,{grade,task:t}] of unique)
  if(t.kind==='input'&&!verifiedAnswerUnit(id)&&!t.answerUnit&&explicit.test(t.prompt))
   console.log(JSON.stringify({grade,id,prompt:t.prompt,answer:t.answer,math:t.math,solution:t.solution}));
} finally{await v.close();}
