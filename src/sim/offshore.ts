import {SAIL,TRAFFIC as T} from '../rules/tuning'
import {act} from '../rules/run'
import {hash,type World} from '../rules/world'
import type {Sky} from '../rules/sky'
import type {Shoal} from '../rules/fish'
import type {State} from './voyage'
import {angle} from './weather'
import {distance} from './net'
export const rig=()=>({lamp:false,lit:0,sail:false,trim:0,torn:false,drying:0,flag:false,rescue:0,mesh:false,bonus:0,help:false,news:0,guide:0,stakes:[] as {x:number,z:number,t:number,s:Shoal}[],foul:0,cool:0,horn:false})
export const dead=(b:{engine:string,diesel:number})=>b.engine!=='ok'||b.diesel<=0
export function sailSpeed(wind:{to:number,kmh:number},ry:number,trim:number){
 const a=Math.abs(angle(Math.PI/2-wind.to-ry)),deg=a*180/Math.PI
 if(deg>180-SAIL.noGo)return 0
 const error=Math.abs(angle(trim-a/2))
 return (SAIL.run+Math.sin(a)*(SAIL.reach-SAIL.run))*wind.kmh/20*Math.max(.45,1-Math.max(0,error-SAIL.trim*Math.PI/180))
}
export function traffic(world:World,sky:Sky,x:number,z:number,t:number,crowd=false){
 const list=[],flow=sky.tide(t+4)>sky.tide(t)||sky.forecast(t)?-1:1
 const busy=crowd||!!sky.forecast(t),spacing=busy?90:T.spacing
 for(let i=Math.floor((x-T.radius)/T.lane);i<=Math.ceil((x+T.radius)/T.lane);i++){
 const X=i*T.lane+hash(i,1)*46,q=flow*t*T.speed+hash(i,5)*spacing
 for(let j=Math.floor((z-q-T.radius)/spacing);j<=Math.ceil((z-q+T.radius)/spacing);j++){
 const Z=j*spacing+q
 if(Math.hypot(X-x,Z-z)>T.radius||world.edge(X,Z)<16)continue
 list.push({x:X,z:Z,k:'sea_trawler',ry:flow<0?Math.PI:0})
 }}
 const shipX=(t*8+400)%600-300+600*Math.round((x-(t*8+400)%600+300)/600)
 if(Math.abs(z-2000)<T.radius&&world.edge(shipX,2000)>30)list.push({x:shipX,z:2000,k:'coastal_ship',ry:Math.PI/2})
 return list
}
export function encounters(r:State,boats:ReturnType<typeof traffic>,dt:number,action:boolean){
 const a=r.rig,b=r.boat
 a.cool-=dt;a.horn=false
 for(const p of boats){
 const d=distance(p,b)
 if(d<T.clearance){a.horn=true;r.move.cruise=false}
 if(a.cool>0||d>10)continue
 const hard=Math.abs(angle(p.ry-b.ry))>Math.PI/6&&r.move.v>9
 act.hurt(r,hard?T.crash:T.scrape);r.move.v*=hard?.15:.75;a.cool=2
 }
 if(a.foul&&action){a.foul=Math.max(0,a.foul-dt);if(!a.foul){r.dadon+=300;a.cool=6}}
}
