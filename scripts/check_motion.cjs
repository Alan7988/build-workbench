'use strict';
const assert = require('node:assert/strict');
const {spring,magnet,idleCue}=require(process.argv[2]||'../assets/interaction-physics.js');
const tests=[];
for(const damping of [.76,1]){
  const reference=[];
  for(const hz of [30,60,120,144]){
    const s=spring(0,{damping});
    let peak=0, end=Infinity;
    const series=[];
    for(let n=1;n<=hz;n++){
      const x=s.step(1,1/hz);
      assert(Number.isFinite(x) && x>=0 && x<1.03);
      if(damping===1)assert(x>=peak-1e-12);
      peak=Math.max(peak,x);
      if(n%(hz/6)===0)series.push(x);
      if(s.settled(1))end=Math.min(end,n/hz);
    }
    assert(end<=.45 && s.value===1 && s.velocity===0);
    if(hz===30)reference.push(...series);
    else for(const [i,x] of series.entries())assert(Math.abs(reference[i]-x)<.002);
    tests.push({damping,hz,peak:+peak.toFixed(5),settleMs:Math.round(1000*end)});
  }
}
const spring2=spring(-18);
spring2.step(120,.03);
const v=spring2.velocity;
assert(v>0&&spring2.value<120);
spring2.step(-18,1/120);
assert(v>spring2.velocity);
spring2.reset(27,2000);
assert.equal(spring2.step(5,.5),5);
assert.equal(spring2.velocity,0);
assert.equal(spring2.step(2,-.5),5);
for(const c of [NaN,'1',Infinity])assert.throws(()=>spring2.step(c,.1));
for(const damping of [0,-.5,1.2])assert.throws(()=>spring(0,{damping}));
const zones = [{key:'a',left:10,top:30,right:50,bottom:50},{key:'b',left:62,top:30,right:102,bottom:50}];
assert.equal(magnet(53,37,zones)?.key,'a');
assert.equal(magnet(57,37,zones)?.key,'b');
assert.equal(magnet(57,37,zones,'a')?.key,'a');
assert.equal(magnet(62,37,zones,'a')?.key,'b');
assert.equal(magnet(145,49,zones,'b'),null);
assert.equal(magnet(105,53,zones,null,0,0),null);
assert.equal(magnet(47,50,[]),null);
assert.equal(magnet(10,30,zones,null,0,0)?.key,'a');
// Deterministic test of the idle controller. No browser, real time or network.
function testIdle() {
  const events = () => {
    const h = new Map();
    return {
      addEventListener(name, fn) { h.set(name, fn); },
      removeEventListener(name, fn) { if (h.get(name) === fn) h.delete(name); },
      send(type, event={}) { h.get(type)?.({type, ...event}); },
      count() { return h.size; }
    };
  };
  const media = {...events(), matches:false};
  let running = false, timer = null, next = 0, veto = false;
  const win = {...events(),
    matchMedia() { return media; },
    setTimeout(fn, ms) {assert.equal(timer, null); timer={fn,ms};return ++next;},
    clearTimeout(id) {if (id===next) timer=null;}
  };
  const doc = {...events(),defaultView:win,hidden:false,querySelector:()=>null,activeElement:null};
  const root = {ownerDocument:doc,isConnected:true,
    classList:{add(name){assert.equal(name,'ambient-run');running=true;},remove(){running=false;}}};
  function tick(){assert(timer);const {fn}=timer;timer=null;fn();}
  const cue=idleCue(root,{busy:()=>veto});
  tick();assert(running);tick();assert(!running);tick();assert(running);
  doc.send('pointerdown',{pointerId:2});assert(!running&&!timer);
  doc.send('pointerup',{pointerId:2});tick();assert(running);
  doc.send('keydown',{code:'KeyX'});assert(!timer&&!running);
  doc.send('keyup',{code:'KeyX'});veto=true;tick();assert(!running);
  veto=false;doc.send('focusout');tick();assert(running);
  doc.hidden=true;doc.send('visibilitychange');assert(!running&&!timer);
  doc.hidden=false;doc.send('visibilitychange');tick();assert(running);
  media.matches=true;media.send('change');assert(!running&&!timer);
  cue.set(false);media.matches=false;media.send('change');assert(!timer);
  cue.set(true);tick();assert(running);cue.destroy();
  assert(!running&&!timer);assert.equal(doc.count()+media.count()+win.count(),0);
  return true;
}
console.log(JSON.stringify({tests,idle:testIdle(),retarget:true,suspend:true,magnet:true,invalidInput:true}));
