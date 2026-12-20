import {weather,seaStep} from './weather'
import {act,newRun,holdKg, type Run} from '../rules/run'
import {BOAT,FISH,GEAR,NET, type Season} from '../rules/tuning'
import {makeFish,type Catch,type Shoal} from '../rules/fish'
import {makeWorld,type Home,type Point,type Located} from '../rules/world'
import {makeSky} from '../rules/sky'
import {cast,distance,lay,pull,falling,type Net} from './net'
import {drive,motion} from './boat'
export const startRun=(seed:string,season:Season,gentle=false,who='majhi')=>({
 ...newRun({seed,season,gentle,who}),weather:weather(),quiet:"",move:motion(),net:null as Net|null,sort:null as Catch|null,sets:0,meals:1,stock:{} as Record<string,number>,track:[] as Point[]
})
export type State=ReturnType<typeof startRun>
export type Input={turn:number,axis:number,action:boolean,wait:boolean,bail:boolean}
export class Voyage{
 world;sky;fish
 shoals:Shoal[]=[];port?:Located;near?:Located
 clock=0;protectedAt=-10;cruise=false;wait=0;limit=0;free=0
 message='';until=0;save=()=>{};open=(page:string)=>{}
 constructor(public run:State,home:Home,fresh=false){
 const {seed,boat:b}=run
 this.world=makeWorld({seed,home});this.sky=makeSky(run);this.fish=makeFish(this.world,this.sky,seed)
 if(fresh){const p=this.world.known[0];b.x=p.x;b.z=p.z;b.ry=0}
 this.scan()
 }
 get warning(){return this.sky.forecast(this.run.t,!!this.port||this.run.gear.radio>0)}
 checkpoint(){const r=this.run;if(!r.weather.danger&&this.clock-this.protectedAt>=10){this.protectedAt=this.clock;r.quiet=JSON.stringify({...r,quiet:''})}}
 lose(){
 const r=this.run,b=r.boat
 const shore=this.world.places(b.x,b.z,4500)[0]||this.world.ports(b.x,b.z)[0]
 act.lose(r,shore);this.anchor();r.net=null;r.weather=weather();r.quiet='';this.scan()
 this.save();this.open(r.over?'end':'lost')
 }
 scan(){
 const {boat:b,t,fished}=this.run
 this.shoals=this.fish.near(b.x,b.z,t,1000,fished)
 const places=this.world.places(b.x,b.z,75)
 this.port=places.find(p=>p.kind==='port'&&p.d<58);this.near=places[0]
 }
 say(s:string,seconds=4){this.message=s;this.until=this.clock+seconds}
 anchor(fast=true){const m=this.run.move;m.fast=fast;m.v=0;m.slip=0;this.cruise=false}
 get cap(){return GEAR.hold.steps[this.run.gear.hold].kg}
 get depth(){const {boat:b,t}=this.run;return this.world.depth(b.x,b.z,this.sky.tide(t))}
 get closed(){return this.sky.bans(this.sky.dayOf(this.run.t)).sea}
 get prompt(){
 const {net:n,boat:b}=this.run
 if(n)return n.phase==='shoot'?'Let go':n.phase==='soak'?'Haul':falling(n)?'Pull':'Rest'
 if(this.port)return 'At the arot'
 if(!b.diesel)return 'Tow to port'
 if(!this.closed&&this.depth>2)return 'Shoot net'
 return ''
 }
 begin(){
 const r=this.run,b=r.boat,n=r.net
 if(n){
 if(n.phase==='shoot'){n.phase='soak';this.anchor();this.save()}
 else if(n.phase==='soak'){n.phase='haul';this.save()}
 return
 }
 if(this.port){this.anchor();this.open('port');return}
 if(!b.diesel){this.anchor();act.pass(r,600);const fee=act.towed(r,this.world.ports(b.x,b.z)[0]);this.say('Tow · Tk '+fee);this.scan();this.save();return}
 if(this.closed||this.depth<=2)return
 if(holdKg(r)>=this.cap-.2){this.say('Hold full · sell at a port');return}
 const s=this.shoals[0]
 if(!s||s.d>s.r+GEAR.net.steps[r.gear.net].m){this.say('Follow the birds to a shoal');return}
 r.net=cast(b,s);this.anchor(false);this.save()
 }
 finish(n:Net){
 const r=this.run
 const catch_=this.fish.haul(n.s,r.t,{gear:n.gear,net:r.gear.net,cover:n.cover,soak:n.soak,skill:n.good/(n.pulled||1),n:r.sets++})
 if(n.torn){for(const q of catch_.items)q.kg=+(q.kg*.8).toFixed(1);catch_.kg=+catch_.items.reduce((a,v)=>a+v.kg,0).toFixed(1)}
 for(const q of catch_.items)q.gear=n.gear
 this.fish.mark(r.fished,n.s,r.t,catch_.kg/FISH.kgBase)
 r.sort=catch_;r.net=null;this.anchor();this.save();this.open('sort')
 }
 stow(){
 const r=this.run
 if(!r.sort||r.sort.turtle)return
 const full=act.stow(r,r.sort);r.sort=null
 this.say(full?'Hold full · excess returned':'Catch aboard · sell at Alipur')
 this.save();this.open('')
 }
 step(dt:number,i:Input){
 const r=this.run,b=r.boat,m=r.move,n=r.net
 this.clock+=dt
 if(this.clock>=this.until)this.message=''
 if(r.sort){
 if(r.sort.turtle){
 this.free=i.action?this.free+dt:0
 if(this.free>=2){r.sort.turtle=false;r.stats.released++;this.free=0;this.save();this.open('sort')}
 }
 return
 }
 if(Math.floor(this.clock*3)!==Math.floor((this.clock-dt)*3))this.scan()
 if(!r.track.length||distance(r.track.at(-1)!,b)>60){r.track.push({x:b.x,z:b.z});if(r.track.length>1000)r.track.shift()}
 if(i.axis&&(!n||n.phase==='shoot'))m.fast=false
 const waiting=i.wait&&m.fast&&(!n||n.phase==='soak')
 if(!waiting){this.wait=0;this.limit=0}
 else if(!this.limit){this.limit=this.sky.tideNext(r.t).at;this.wait=0}
 if(waiting)this.wait+=dt
 const advance=this.wait>.4&&r.t<this.limit?dt*10:dt
 const before=this.sky.light(r.t),warned=this.wait>0&&this.warning
 act.pass(r,advance)
 if(this.wait&&!warned&&this.warning)this.limit=r.t
 if(this.wait&&before==='night'&&this.sky.light(r.t)!==before)this.limit=r.t
 if(n){
 if(n.phase==='shoot'){lay(n,b);if(n.length>=GEAR.net.steps[r.gear.net].m)this.begin()}
 else if(n.phase==='soak'){n.soak+=advance;if(n.soak>=FISH.soakFullMin)this.limit=r.t}
 else if(pull(n,dt,i.action,r.strength)){this.finish(n);return}
 }
 m.cruise=this.cruise
 seaStep(r,this.world,this.sky,dt,i.bail)
 this.checkpoint()
 if(r.weather.blocked&&i.axis>0){this.anchor();this.say('Breakers · wait for the lull')}
 if(r.weather.drogue){i.axis=0;this.cruise=false;i.turn=0}
 const power=b.diesel>0&&b.engine==='ok'?GEAR.engine.steps[r.gear.engine].v:0
 const distanceM=drive(b,m,this.world,this.sky,r.t,dt,i.turn,this.cruise?1:i.axis,holdKg(r)/this.cap,power*(r.weather.slam>0?.5:1))
 act.move(r,distanceM,'engine',m.v>10)
 if(b.hull<=0||b.water>=1)this.lose()
 }
}
