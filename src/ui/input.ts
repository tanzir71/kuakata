export const down=new Set<string>()
export let steer=0
export function connect(press:(code:string)=>void){
 const start=(k:string)=>{if(!down.has(k)){down.add(k);press(k)}}
 const end=(k:string)=>{down.delete(k)}
 const normalize=(k:string)=>({ArrowLeft:'KeyA',ArrowRight:'KeyD',ArrowUp:'KeyW',ArrowDown:'KeyS',ShiftRight:'ShiftLeft'} as Record<string,string>)[k]||k
 window.onkeydown=e=>{if(!e.repeat)start(normalize(e.code))}
 window.onkeyup=e=>end(normalize(e.code))
 window.onblur=()=>{down.clear();steer=0}
 document.querySelector('#controls')!.innerHTML='<div id="stick" class="p-slot"><div id="thumb" class="p-paper"></div></div><div id="pad" class="row g8"><button class="btn p-mustard" data-key="KeyW">Ahead</button></div>'
 const stick=document.getElementById('stick')!,thumb=document.getElementById('thumb')!
 stick.onpointerdown=e=>{stick.setPointerCapture(e.pointerId);move(e)}
 function move(e:PointerEvent){
 if(!stick.hasPointerCapture(e.pointerId))return
 steer=Math.max(-1,Math.min(1,(e.clientX-stick.getBoundingClientRect().left-52)/32));thumb.style.transform='translateX('+steer*30+'px)'
 }
 stick.onpointermove=move;stick.onlostpointercapture=()=>{steer=0;thumb.style.transform=''}
 let last=-500
 document.addEventListener('pointerdown',e=>{
 const b=(e.target as Element).closest<HTMLElement>('[data-key]');if(!b)return
 const k=b.dataset.key!;b.setPointerCapture(e.pointerId);start(k)
 if(k==='KeyW'){if(e.timeStamp-last<350)press('ShiftLeft');last=e.timeStamp
 b.onpointermove=p=>{const reverse=p.clientY>e.clientY+20;end(reverse?'KeyW':'KeyS');start(reverse?'KeyS':'KeyW')}}
 b.onlostpointercapture=()=>{end(k);if(k==='KeyW')end('KeyS');b.onpointermove=null}
 })
}
