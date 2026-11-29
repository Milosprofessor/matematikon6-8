import {createServer} from 'vite';
const v=await createServer({configFile:false,appType:'custom',server:{middlewareMode:true,hmr:false},optimizeDeps:{noDiscovery:true}});
const load=name=>v.ssrLoadModule('/app/'+name+'.ts');
const {grades}=await load('content/index');
const {getAreaTest}=await load('content/area-tests');
const {unlockedPracticeLessonIds}=await load('practice-engine');
const {assessmentScoreKey}=await load('assessment-score');
const {lessonWorkTasks}=await load('content/october-work');
const {tasksForLesson}=await load('content/enhancements');
const grade=grades.find(g=>g.id===6);
let pair;
for(const g of grades)for(const area of g.areas.filter(a=>!a.review)){
 const full=area.lessons.map(l=>l.id);
 const cases=full.map((_,i)=>{
  const completed=full.slice(0,i);
  const last=full[i];
  const cards=getAreaTest(g.id,area.id,new Set(unlockedPracticeLessonIds(g,area.id,completed,last)));
  return {grade:g.id,area:area.id,last,completed,cards,key:assessmentScoreKey(area.id,cards)};
 });
 pair??=cases.flatMap((a,i)=>cases.slice(i+1).map(b=>[a,b])).find(([a,b])=>a.cards.length===10&&b.cards.length===10&&a.key!==b.key);
}
if(!pair)throw Error('Nema dva uporediva testa različitog obuhvata.');
const temp=grade.areas.flatMap(a=>a.lessons).find(l=>l.id==='sabiranje');
const work=lessonWorkTasks(temp.id,tasksForLesson(temp.id,temp.tasks)).map(t=>t.id);
if(!work.includes('6-4i'))throw Error('Ciljna kartica nije u učeničkom toku.');
const kupa=grades.find(g=>g.id===8).areas.flatMap(a=>a.lessons).find(l=>l.id==='s8-kupa');
const exactWork=lessonWorkTasks(kupa.id,tasksForLesson(kupa.id,kupa.tasks)).map(t=>t.id);
if(!exactWork.includes('s8-kupa-6'))throw Error('Tačno π pitanje nedostaje u radnim karticama.');
console.log(JSON.stringify({pair,work,exactWork}));
await v.close();
