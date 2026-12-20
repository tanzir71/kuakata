import {act,holdFresh,holdKg,iced} from '../rules/run'
import {BOAT,FISH,PRICES,GEAR,type Season} from '../rules/tuning'
import {SPECIES} from '../rules/fish'
import {bids,price,settle,fuelStock,fuelPrice} from '../rules/market'
import {newSeed} from '../rules/rng'
import {makeSaves} from '../rules/save'
import {startRun,type State,Voyage} from '../sim/voyage'
import {falling} from '../sim/net'
import {bangla,C,bar} from './pixel.js'
import {logo,body,title,mini,keys,spr,rule} from './parts.js'
import {sign,purse,tide,helm,hold,fish} from './parts_game.js'
import {GAME} from './game.js'
import {about,guide,seasons} from './text.en'
import {drawMap} from './chart'
export const el=(id:string)=>document.getElementById(id)!
export const button=(id:string,label:string,main=false,disabled=false)=>`<button data-act="${id}" class="btn p-${main?'mustard':'paper'}" ${disabled?'disabled':''}>${label}</button>`
const card=(heading:string,content:string)=>`<article class="col g12 p-ink"><h2 class="t-head">${heading}</h2>${content}</article>`
const row=(...a:string[])=>'<div class="row wrap g8">'+a.join('')+'</div>'
const money=(v:number)=>'Tk '+Math.round(v).toLocaleString('en')
const pct=(v:number)=>Math.round(v*100)+'%'
const hint=(t:string)=>body(t,'mut')
const line=(a:string,b:string)=>'<div class="row sp g16">'+body(a)+title(b)+'</div>'
export function storage(){let store;try{store=window.localStorage}catch{}return makeSaves<State>(store)}
export type Saves=ReturnType<typeof storage>
export class Screens{
 page='title';active=false;last=-1;failed=false;returnTo='';info='';bid=0;timer=0;launch=(r:State)=>{}
 constructor(public game:Voyage, public saves:Saves){
 const hud=el('hud')
 hud.innerHTML='<div id="location"></div><div id="strip"></div><div id="boat"></div><div id="wallet"></div><div id="catch"></div><div id="hint"></div><div id="action"></div><div id="keys"></div>'+mini('<canvas width="62" height="62" id="map" class="px" style="width:124px"></canvas>')
 el('strip').onpointermove=e=>{const svg=el('strip').querySelector('svg')!,bounds=svg.getBoundingClientRect(),u=this.last*8-120+Math.floor((e.clientX-bounds.left)/bounds.width*180)*8;el('strip').title=game.sky.clock(u)+' · '+game.sky.tide(u).toFixed(1)+' m'}
 el('location').onclick=()=>this.show('pause')
 el('boat').onclick=()=>this.press('KeyC')
 hud.querySelector<HTMLElement>('[data-name="Chart window"]')!.onclick=()=>this.show('chart')
 document.onclick=e=>{const btn=(e.target as Element).closest<HTMLElement>('[data-act]');if(btn)this.click(btn.dataset.act!)}
 game.open=p=>this.show(p);game.save=()=>this.save()
 }
 save(){if(this.active&&!this.game.run.over&&!this.saves.saveRun(this.game.run))this.failed=true}
 get paused(){return !!this.page&&this.page!=='sort'}
 show(page:string){
 clearTimeout(this.timer)
 const {game:g}=this,r=g.run,menu=el('menu')
 this.page=page;menu.className=page;menu.replaceChildren()
 document.body.classList.toggle('modal',!!page)
 if(!page){this.active=true;this.last=-1;this.hud();return}
 let html=''
 const resume=button('resume','Back to sea',true),back=button('back','Back')
 switch(page){
 case 'title':{
 const live=this.saves.loadRun()
 html=`<div class="col g20 intro"><div class="must">${bangla(GAME.native,20,2)}</div>${logo(innerWidth<700?4:innerHeight<540?5:7)}<div class="col g6 p-ink start">${live?resume+hint('Day '+(live.stats.days+1)+' · '+g.sky.clock(live.t)):''}${button('new','New run',!live)}${button('help','How to play')}${button('about','About Kuakata')}${this.saves.persistent&&!this.failed?'':body('Storage unavailable · cannot save','ora')}</div></div><span class="abs t-body credit">${GAME.credit}</span>`
 break}
 case 'new':
 html=card('New run',hint('A patched shampan · Tk 3,000 in hand · Tk 45,000 owed')+
 row('<label class="t-title">Season <select id="season" class="t-title">'+Object.entries(seasons).map(([v,l])=>'<option value="'+v+'">'+l+'</option>').join('')+'</select></label>')+
 row(spr('face_majhi',44,44),'<select class="t-title" id="who"><option value="majhi">Majhi · lungi</option><option value="majhi_woman">Majhi · sari</option></select>',spr('face_majhi_woman',44,44))+
 row('<label class="t-body">Sea seed <input id="seed" maxlength="32" value="'+newSeed()+'" class="t-body"></label>','<label class="t-body"><input type="checkbox" id="gentle"> Gentler storms</label>')+
 (this.saves.loadRun()?body('Setting out replaces the current run.','ora'):'')+row(button('start','Set out',true),back));break
 case 'pause':
 html=card('Paused',hint(g.world.region(r.boat.x,r.boat.z).en+' · '+r.seed)+resume+row(button('help','How to play'),button('chart','Chart'),button('title','Title')));break
 case 'help':html=card('Your first catch',guide.map(t=>body(t)).join('')+hint('Shift · cruise    C · pour can    M · chart    Esc · pause')+back);break
 case 'about':html=card('About Kuakata',body(about)+hint(GAME.credit)+back);break
 case 'chart':html=card('Chart · north up','<canvas id="chart" class="px" width="320" height="184"></canvas>'+hint('Gold squares · ports. Ring · return range on tank and cans.')+back);break
 case 'sort':{
 const q=r.sort!
 html=card('Sort the catch',q.items.map(i=>row(fish(i.k),title(SPECIES[i.k].en),hint(i.size||SPECIES[i.k].kind),title(i.kg+' kg'))).join('')+(q.back.length?body('Protected hilsa returned alive · closed season','mintc'):'')+
 line('Hold space',(this.game.cap-holdKg(r)).toFixed(1)+' kg')+line('Ice',r.ice.toFixed(1)+' kg')+(q.turtle?'<button class="btn p-mustard" data-key="KeyE">Hold E · free turtle · 2 s</button>':button('stow',q.kg?'Stow '+q.kg+' kg':'Empty net · back to sea',true)));break}
 case 'port':{
 const p=g.port!,unit=fuelPrice(r.seed,g.sky,p,r.t),available=this.stock()
 html=card(p.en+' · Arot',row(title(money(r.money),'must'),hint('Owe '+money(r.dadon)))+line('Catch · '+pct(holdFresh(r))+' fresh',holdKg(r)+' kg')+
 (r.hold.length?button('bid','Hear the buyers',true):'')+line('Diesel · '+r.boat.cans+' spare cans',r.boat.diesel.toFixed(1)+' L')+
 row(button('fuel','5 L · '+money(unit*5),false,!available),button('can','Spare · '+money(unit*10),false,available<10))+
 row(button('ice','20 kg ice · Tk 80'),button('meal','Meal · Tk 120'),button('wood','Firewood · Tk 60'))+hint(this.info||(available?available>=900?'Fuel in stock':available+' L left':'No diesel today'))+button('resume','Cast off',!r.hold.length));break}
 case 'bid':{
 const q=r.hold[0]
 html=card('Call '+(this.bid+1)+' of 3',row(fish(q.k),title(SPECIES[q.k].en),body(q.kg+' kg'))+line('Offer',money(this.offer())+' / kg')+button('sell','Take this call',true)+(this.bid<2?hint('Next buyer in 2 seconds'):button('port','Keep it')))
 if(this.bid<2)this.timer=window.setTimeout(()=>{this.bid++;this.show('bid')},2000)
 break}
 case 'receipt':html=card('Sale at '+g.port!.en,this.info+row(button('port','At the arot'),r.hold.length?button('bid','Next lot',true):button('resume','Cast off',true)));break
 }
 menu.innerHTML=html
 if(page==='chart')this.chart()
 }
 chart(){
 const {run:r,world}=this.game,b=r.boat,c=el('chart') as HTMLCanvasElement,x=c.getContext('2d')!,scale=Math.max(12,(b.diesel+b.cans*10)/BOAT.literPerKm*50/86)
 drawMap(world,c,b.x,b.z,scale)
 x.strokeStyle=C.paper;x.beginPath();x.arc(160,92,(b.diesel+b.cans*10)/BOAT.literPerKm*50/scale,0,Math.PI*2);x.stroke()
 x.fillStyle=C.ink;x.fillRect(157,89,7,7);x.fillStyle=C.paper;x.fillRect(159,91,3,3)
 }
 offer(){
 const {run:r,sky,port:p}=this.game,q=r.hold[0]
 return bids(r.seed,r.t,p!,q,price(r.seed,sky,p!,q.k,r.t,r.sold))[this.bid]
 }
 stock(){
 const {run:r,sky,port:p}=this.game
 const key=p!.id+sky.dayOf(r.t)
 return r.stock[key]??=fuelStock(r.seed,sky,p!,r.t)
 }
 click(id:string){
 const g=this.game,r=g.run,b=r.boat
 if(id==='back')id=this.active?(this.page==='chart'?'resume':'pause'):'title'
 if(id==='resume'){this.show(r.sort?'sort':'');return}
 if(id==='start'){
 const seed=(el('seed') as HTMLInputElement).value.trim().replace(/[^\w-]/g,'')||newSeed()
 this.launch(startRun(seed,(el('season') as HTMLSelectElement).value as Season,(el('gentle') as HTMLInputElement).checked,(el('who') as HTMLSelectElement).value));return
 }
 if(id==='title'){this.save();this.active=false}
 if(id==='stow'){g.stow();return}
 if(id==='bid')this.bid=0
 if(id==='sell'){
 const result=settle(r.hold[0],this.offer(),r.t,iced(r),r.dadon)
 act.sell(r,0,result,g.port!.id);this.save()
 this.info=line('Gross',money(result.gross))+line('Arotdar',money(result.cut))+line('Debt paid',money(result.dadon))+line('Yours',money(result.tk))
 this.show('receipt');return
 }
 this.info=''
 if(['fuel','can','ice','meal','wood'].includes(id)){
 const p=g.port!,unit=fuelPrice(r.seed,g.sky,p,r.t),available=this.stock(),k=p.id+g.sky.dayOf(r.t)
 let ok=false
 if(id==='fuel'){const l=act.fuel(r,Math.min(5,available),unit);r.stock[k]-=l;ok=l>0}
 if(id==='can'&&b.cans<2&&available>=10&&act.spend(r,10*unit)){b.cans++;r.stock[k]-=10;ok=true}
 if(id==='ice'&&act.spend(r,20*PRICES.icePerKg)){r.ice+=20;ok=true}
 if(id==='meal'&&act.spend(r,PRICES.mealTk)){act.eat(r);ok=true}
 if(id==='wood'&&act.spend(r,60)){r.wood+=8;ok=true}
 this.info=ok?'Loaded · '+r.ice.toFixed(1)+' kg ice · '+r.wood+' kg wood':'No room or not enough taka'
 this.save();id='port'
 }
 this.show(id)
 }
 press(code:string){
 const g=this.game,r=g.run
 if(this.page){
 if(code==='Escape'&&this.page!=='sort')this.click(this.page==='pause'?'resume':this.page==='bid'||this.page==='receipt'?'port':'back')
 if(code==='KeyM'&&this.page==='chart')this.click('back')
 if(code==='KeyE'&&this.page==='sort')g.stow()
 if(code==='KeyE'&&this.page==='bid')this.click('sell')
 return
 }
 if(code==='Escape'){this.save();this.show('pause')}
 if(code==='KeyM')this.show('chart')
 if(code==='KeyC'&&act.can(r)){g.say('Can poured');this.save()}
 if(code==='KeyE')g.begin()
 if(!r.net||r.net.phase==='shoot'){
 if(code==='ShiftLeft'){g.cruise=!g.cruise;r.move.fast=false}
 if(code==='KeyS')g.cruise=false
 if(code==='Space'&&!r.move.fast)g.anchor()
 }
 }
 hud(){
 if(this.page)return
 const g=this.game,{run:r,world,sky}=g,{boat:b,t,move:m,net:n}=r,p=world.region(b.x,b.z),wind=sky.wind(t)
 el('location').innerHTML=sign(p.bn,p.en,sky.date(sky.dayOf(t))+' · '+wind.kmh+' km/h wind')
 if(Math.floor(t/8)!==this.last){
 this.last=Math.floor(t/8)
 const at=Array.from({length:180},(_,i)=>this.last*8-120+i*8)
 el('strip').innerHTML=tide({clock:sky.clock(t),tide:at.map(sky.tide),night:at.map(u=>+(sky.light(u)==='night')),next:sky.tideNext(t)},{day:'Day '+(sky.dayOf(t)+1)})
 }
 el('strip').querySelector('.t-title')!.textContent=sky.clock(t)
 el('wallet').innerHTML=purse(money(r.money),'Owe '+money(r.dadon))
 el('boat').innerHTML=helm({meters:[b.diesel/BOAT.tankL,b.hull,r.strength,r.ice/20],v:Math.round(Math.abs(m.v)*.6),note:m.grounded?'Aground':m.fast?'At anchor':m.v>10?'Cruise':b.diesel.toFixed(1)+' L',low:b.diesel<8})
 el('catch').innerHTML=r.hold.length?hold(holdKg(r)+' kg',g.cap,holdFresh(r)):''
 const s=g.shoals[0],target=holdKg(r)?world.known[1]:s
 const gap=target?Math.hypot(b.x-target.x,b.z-target.z):0
 const arrow=target?'<svg width="20" height="20" viewBox="0 0 20 20" style="transform:rotate('+(Math.atan2(target.z-b.z,target.x-b.x)+Math.PI/4)+'rad)"><path fill="currentColor" d="M1 8h9V2l9 8-9 8v-6H1z"/></svg>':''
 const focus=n?n.phase==='shoot'?'Cross the shoal · '+pct(n.cover):n.phase==='soak'?'Soaking · '+Math.floor(n.soak)+' min · hold Space to wait':(falling(n)?'Pull':'Rest')+' · '+pct(n.pulled)+' · strain '+bar(n.strain,C.orange):g.closed?'Sea closed to fishing':g.port?g.port.en+' · sell and load':target?arrow+(r.hold.length?'Alipur':'Shoal')+' · '+(gap/100).toFixed(1)+' km':'Look for birds'
 el('hint').innerHTML='<div class="row g8 p-ink t-title">'+(g.message||focus)+'</div>'
 el('keys').innerHTML=keys(n?[['E',g.prompt],['Space','Wait']]:[['W S','Ahead / back'],['A D','Steer'],['Shift','Cruise'],['M','Chart']])
 const action=el('action')
 if(action.textContent!==(g.prompt?'E · '+g.prompt:''))action.innerHTML=g.prompt?'<button data-key="KeyE" class="btn p-mustard">E · '+g.prompt+'</button>':''
 drawMap(world,el('map') as HTMLCanvasElement,b.x,b.z)
 ;(el('hud').querySelector('[data-name=You]') as SVGElement).style.transform='rotate('+(Math.PI-b.ry)+'rad)'
 }
}
