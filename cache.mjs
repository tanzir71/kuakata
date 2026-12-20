import { readdirSync, writeFileSync, readFileSync } from 'node:fs'
import { createHash } from 'node:crypto'
const files = readdirSync('docs', { recursive: true, withFileTypes: true })
  .filter((f) => f.isFile() && f.name !== 'sw.js' && !f.name.startsWith('.'))
  .map((f) => (f.parentPath + '/' + f.name).replaceAll('\\', '/').split('docs/').at(-1))
  .sort()
const hash = createHash('sha256')
for (const file of files) hash.update(file).update(readFileSync('docs/' + file))
writeFileSync(
  'docs/sw.js',
  `const prefix='kuakata-'+self.registration.scope
const name=prefix+'${hash.digest('hex').slice(0, 16)}'
const files=${JSON.stringify(files)}
self.addEventListener('install',e=>e.waitUntil((async()=>{
 const cache=await caches.open(name)
 for(let i=0;i<files.length;i+=8)await cache.addAll(files.slice(i,i+8))
 await self.skipWaiting()
})()))
self.addEventListener('activate',e=>e.waitUntil((async()=>{
 for(const k of await caches.keys())if(k.startsWith(prefix)&&k!==name)await caches.delete(k)
 await self.clients.claim()
})()))
self.addEventListener('fetch',e=>{
 const q=e.request
 if(q.method!=='GET'||!q.url.startsWith(self.registration.scope))return
 e.respondWith((async()=>{
 const cache=await caches.open(name)
 if(q.mode==='navigate'){
 try{const response=await fetch(q);if(response.ok)return response}catch{}
 return cache.match('index.html')
 }
 return (await cache.match(q,{ignoreVary:true}))||fetch(q)
 })())
})
`,
)
