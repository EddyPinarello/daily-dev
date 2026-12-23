const el = id => document.getElementById(id)
const cache = new Map()
const saved = new Set(JSON.parse(localStorage.getItem('stars') || '[]'))
let editions=[], topic='All', revision=0
const pretty = id => new Date(id.slice(0,10)+'T12:00Z').toLocaleDateString('en-GB',{day:'numeric', month:'short',year:'numeric',timeZone:'UTC'})
const clock = id => id.slice(-2)+':00'
const hn = id => 'https://news.ycombinator.com/item?id='+Number(id)
const node = (tag,text,parent,cls) => {
  const n=document.createElement(tag)
  n.textContent=text
  if(cls) n.className=cls
  parent.append(n)
  return n
}
function link(text,href,parent){
  const n=node('a',text,parent)
  if(/^https?:\/\//i.test(href)) n.href=href
  n.target='_blank'
  n.rel='noopener noreferrer'
  return n
}
function card(s){
  const a=node('article','',el('feed'))
  const box=node('div','',a)
  const info=node('div','',box,'byline')
  node('strong',s.topic,info)
  node('span',s.domain,info)
  if(s.edition!==el('archive').value) node('span',pretty(s.edition),info)
  link(s.title,s.url,node('h2','',box))
  if(s.brief){
    if(s.basis==='discussion') node('span','HN discussion',info)
    node('p',s.brief,box)
  }else if(s.quote && !s.highlights?.length){
    link('“'+s.quote+'”',hn(s.comment),node('p','',box))
  }
  const meta=node('div','',box,'byline')
  node('span',s.points+' pts',meta)
  link(s.comments+' comments ↗',hn(s.id),meta)
  if(s.highlights?.length){
    const details=node('details','',meta)
    node('summary','Top '+s.highlights.length,details)
    for(const c of s.highlights){
      const quote=node('blockquote','',details)
      link(c.by+' ↗',hn(c.id),quote)
      node('p',c.text,quote)
    }
  }
  const star=node('button',saved.has(s.id)?'★':'☆',a)
  star.setAttribute('aria-label','Save '+s.title)
  star.setAttribute('aria-pressed',saved.has(s.id))
  star.onclick=()=>{
    if(saved.has(s.id)) saved.delete(s.id)
    else saved.add(s.id)
    localStorage.setItem('stars',JSON.stringify([...saved]))
    if(topic==='Saved') render()
    else {star.textContent=saved.has(s.id)?'★':'☆';star.setAttribute('aria-pressed',saved.has(s.id))}
  }
}
async function load(id){
  if(!cache.has(id)){
    const response=await fetch('editions/'+id+'.json')
    if(!response.ok) throw Error()
    cache.set(id,(await response.json()).stories.map(s=>({...s,edition:id})))
  }
  return cache.get(id)
}
async function render(){
  const rev=++revision, id=el('archive').value, q=el('search').value.toLowerCase().trim()
  const across=q || topic==='Saved', weekly=id==='weekly'
  el('edition').textContent=across?(topic==='Saved'?'Saved':'Search results'):weekly?'Weekly recap':(clock(id)==='06:00'?'Morning edition':'Afternoon edition')
  el('md').href='editions/'+id+'.md'
  el('md').hidden=!!across
  el('status').textContent='Loading…'
  el('feed').replaceChildren()
  try{
    const rows=[]
    const ids=across?editions:[id]
    for(let i=0;i<ids.length;i+=8){
      rows.push(...(await Promise.all(ids.slice(i,i+8).map(load))).flat())
      if(rev!==revision)return
    }
    const seen=new Set()
    const result=rows.filter(s=>{
      if(seen.has(s.id))return false
      seen.add(s.id)
      return (topic==='All'||topic===s.topic||(topic==='Saved'&&saved.has(s.id))) &&
        [s.title,s.domain,s.brief,s.quote,s.topic].join(' ').toLowerCase().includes(q)
    })
    const words=result.reduce((n,s)=>n+(s.title+' '+(s.brief||(!s.highlights?.length && s.quote)||'')).trim().split(/\s+/).length,0)
    el('status').textContent=result.length?result.length+(result.length===1?' story':' stories')+' · '+Math.ceil(words/220)+' min digest':topic==='Saved'?'Star a story to save it on this device.':'No matches. Try another category or search.'
    result.forEach(card)
  }catch{el('status').textContent='Unable to load this edition. Refresh to retry.'}
}
const dark=localStorage.getItem('theme')
document.documentElement.classList.toggle('dark',dark?dark==='dark':matchMedia('(prefers-color-scheme: dark)').matches)
el('theme').onclick=()=>localStorage.setItem('theme',document.documentElement.classList.toggle('dark')?'dark':'light')
async function start(){
  editions=(await (await fetch('index.json',{cache:'no-store'})).json()).filter(id=>/^\d{4}-\d{2}-\d{2}-(06|16)$/.test(id))
  el('archive').replaceChildren()
  for(const id of editions){
    node('option',pretty(id)+' · '+clock(id),el('archive')).value=id
    if(id===editions[0]) node('option','Weekly recap',el('archive')).value='weekly'
  }
  for(const t of ['All','AI','Programming','Infrastructure','Security','Open source','Startups','Other'])
    node('option',t==='All'?'All topics':t,el('topics')).value=t
  function select(t){
    topic=t
    el('topics').value=t==='Saved'?'All':t
    el('saved').setAttribute('aria-pressed',t==='Saved')
    render()
  }
  el('topics').onchange=()=>select(el('topics').value)
  el('saved').onclick=()=>select(topic==='Saved'?'All':'Saved')
  el('archive').onchange=()=>{el('search').value='';select('All')}
  let timer
  el('search').oninput=()=>{clearTimeout(timer);timer=setTimeout(render,200)}
  render()
}
start().catch(()=>el('status').textContent='The archive is unavailable. Please try again later.')
