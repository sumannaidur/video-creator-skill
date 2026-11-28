// Disposable diagnostic only: same absolute frame times, independent browser sessions.
import {backend} from '../styles/paper-explainer/backend.mjs';
import {captionsFor, presentationFor, parseArgs} from '../render.mjs';
import {loadRenderPlan} from '../lib/resolved-plan.mjs';
import {readFile, mkdir, writeFile} from 'node:fs/promises';
import {join} from 'node:path';
import {createHash} from 'node:crypto';
import {performance} from 'node:perf_hooks';

const hash=b=>createHash('sha256').update(b).digest('hex');
const args=parseArgs(process.argv.slice(2));
const timeline=JSON.parse(await readFile(args.timeline,'utf8'));
const plan=args.plan?await loadRenderPlan({planFile:args.plan,project:args.project,timelineFile:args.timeline,timeline}):null;
const captions=await captionsFor({args,backend,timeline});
const presentation=await presentationFor({args,backend});
const topicSource=await readFile(args.topic,'utf8');
const reports=[];
for(const mode of ['sequential','repeat','reseek','reverse']){
  for(let run=0;run<2;run++){
    const session=await backend.open({chrome:args.chrome,width:args.width,height:args.height,locale:args.locale,font:args.font});
    try{
      const installed=await session.install({timeline,topicSource,topicOptions:args.options,plan,captions,presentation});
      const total=Math.ceil(installed.duration*args.fps);
      if(total>150)throw new Error('diagnostic frame limit exceeded');
      const order=Array.from({length:total},(_,i)=>i);
      if(mode==='reverse')order.reverse();
      const frames=[],started=performance.now();
      for(const i of order){
        const t=i/args.fps;
        const state=await session.seek(t);
        if(state.outside.length)throw new Error('out of bounds '+i);
        const first=await session.capture({format:'jpeg',quality:args.quality,scale:args.scale});
        let second=null;
        if(mode==='repeat'||mode==='reseek'){
          if(mode==='reseek')await session.seek(t);
          second=await session.capture({format:'jpeg',quality:args.quality,scale:args.scale});
        }
        frames.push({i,first:hash(first),second:second&&hash(second),shot:state.shot,caption:state.captionId,transition:state.transition});
      }
      frames.sort((a,b)=>a.i-b.i);
      reports.push({mode,run,browser:session.version,total,seconds:(performance.now()-started)/1000,frames});
    }finally{await session.close();}
  }
}
const comparisons=[];
for(const mode of ['sequential','repeat','reseek','reverse']){
  const [a,b]=reports.filter(r=>r.mode===mode);
  const diff=(x,y,k,l)=>x.frames.filter((f,i)=>f[k]!==y.frames[i][l]).map(f=>f.i);
  comparisons.push({mode,first_cross_session:diff(a,b,'first','first'),
    second_cross_session:mode==='repeat'||mode==='reseek'?diff(a,b,'second','second'):null,
    within_session_a:mode==='repeat'||mode==='reseek'?diff(a,a,'first','second'):null,
    within_session_b:mode==='repeat'||mode==='reseek'?diff(b,b,'first','second'):null,
    seconds:[a.seconds,b.seconds]});
}
const forward=reports.find(r=>r.mode==='sequential'&&r.run===0);
const reverse=reports.find(r=>r.mode==='reverse'&&r.run===0);
const history=forward.frames.filter((f,i)=>f.first!==reverse.frames[i].first).map(f=>f.i);
await mkdir(args.out,{recursive:true});
await writeFile(join(args.out,'capture-probe.json'),JSON.stringify({schema:'video-creator.capture-probe',version:1,
  diagnosticOnly:true,frameReuseAuthorized:false,comparisons,forward_reverse:history,reports},null,2)+'\n');
console.log(JSON.stringify({comparisons,forward_reverse:history}));
