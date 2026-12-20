import './ui/game.css'
import * as THREE from 'three'
import {makeWorld,type Home} from './rules/world'
import {makeSky} from './rules/sky'
import {BOAT,START} from './rules/tuning'
import {drive,motion} from './sim/boat'
import {Sea} from './render/sea'
import {connect,down,steer} from './ui/input'
import {panelCss} from './ui/pixel.js'
import {mini,keys} from './ui/parts.js'
import {sign,purse,tide,helm} from './ui/parts_game.js'
import {drawMap} from './ui/chart'
const el=(id:string)=>document.getElementById(id)!
document.head.appendChild(document.createElement('style')).textContent=panelCss()
async function boot(){
 const [meta,bin]=await Promise.all([fetch('world/home.json').then(r=>r.json()),fetch('world/home.bin').then(r=>r.arrayBuffer()),document.fonts.load('700 18px "Anek Bangla"')])
 const home:Home={...meta,data:new Int16Array(bin)}
 const seed='ilish-4821',world=makeWorld({home,seed}),sky=makeSky({seed,season:'winter'})
 const start=world.known[0],b={x:start.x,z:start.z,ry:0,diesel:START.diesel,hull:1,water:0,engine:'ok'}
 let t=START.minute
 const m=motion(),sea=new Sea(world,home,sky)
 await sea.init(b.x,b.z)
 window.onresize=()=>sea.resize()
 const key=(k:string)=>+down.has('Key'+k)
 let cruise=false
 connect(code=>{
 if(code==='ShiftLeft'){cruise=!cruise;m.fast=false}
 if(code==='KeyW'||code==='KeyS'){m.fast=false;if(code==='KeyS')cruise=false}
 if(code==='Space'){m.fast=!m.fast;cruise=false;m.v=0}
 })
 const hud=el('hud')
 hud.innerHTML='<div id="location"></div><div id="strip"></div><div id="boat"></div>'+mini('<canvas width="62" height="62" id="map" class="px" style="width:124px"></canvas>')+purse('Tk 3,000','Owe Tk 45,000')+keys([['W S','Ahead / back'],['A D','Steer'],['Shift','Cruise'],['Space','Anchor']])
 let col=-1
 function ui(){
 const p=world.region(b.x,b.z),wind=sky.wind(t)
 el('location').innerHTML=sign(p.bn,p.en,sky.date(sky.dayOf(t))+' · '+wind.kmh+' km/h wind')
 if(Math.floor(t/8)!==col){
 col=Math.floor(t/8)
 const at=Array.from({length:180},(_,i)=>col*8-120+i*8)
 el('strip').innerHTML=tide({clock:sky.clock(t),tide:at.map(sky.tide),night:at.map(u=>+(sky.light(u)==='night')),next:sky.tideNext(t)},{day:'Day '+(sky.dayOf(t)+1)})
 }
 el('strip').querySelector('.t-title')!.textContent=sky.clock(t)
 el('boat').innerHTML=helm({meters:[b.diesel/BOAT.tankL,b.hull,1,1],v:Math.round(Math.abs(m.v)*.6),note:m.fast?'W · Push off':m.grounded?'Aground':m.v>10?'Cruise':cruise?'To open sea':b.diesel.toFixed(1)+' L'})
 drawMap(world,el('map') as HTMLCanvasElement,b.x,b.z)
 ;(hud.querySelector('[data-name=You]') as SVGElement).style.transform='rotate('+(Math.PI-b.ry)+'rad)'
 }
 el('strip').onpointermove=e=>{const svg=el('strip').querySelector('svg')!,r=svg.getBoundingClientRect(),u=col*8-120+Math.floor((e.clientX-r.left)/r.width*180)*8;el('strip').title=sky.clock(u)+' · '+sky.tide(u).toFixed(1)+' m'}
 const timer=new THREE.Timer();timer.connect(document)
 const step=1/60,prev={...b},view={...b}
 let accum=0,redraw=0
 function frame(ms:number){
 timer.update(ms)
 const dt=Math.min(.25,timer.getDelta());accum+=dt
 while(accum>=step){
 Object.assign(prev,b)
 t+=step;m.cruise=cruise
 const distance=drive(b,m,world,sky,t,step,steer||key('D')-key('A'),(cruise?1:key('W'))-key('S'))
 b.diesel-=distance/100*BOAT.literPerKm*(m.v>10?BOAT.cruiseBurn:1)
 if(b.diesel<=0)b.diesel=BOAT.tankL
 accum-=step
 }
 const alpha=accum/step
 view.x=prev.x+(b.x-prev.x)*alpha;view.z=prev.z+(b.z-prev.z)*alpha;view.ry=prev.ry+(b.ry-prev.ry)*alpha
 sea.draw(view,m,t,dt)
 if(ms>=redraw){ui();redraw=ms+200}
 requestAnimationFrame(frame)
 }
 el('loading').remove();requestAnimationFrame(frame)
}
boot().catch(e=>{el('loading').textContent='Could not load Kuakata. Enable WebGL and reload.';console.error(e)})
