const fileInput = document.getElementById('mapFile')
const uploadBtn = document.getElementById('uploadBtn')
const computeBtn = document.getElementById('computeBtn')
const clearBtn = document.getElementById('clearBtn')
const algSelect = document.getElementById('algo')
const canvas = document.getElementById('mapCanvas')
const ctx = canvas.getContext('2d')
let img = new Image()
let start = null
let end = null

function fitCanvasToImage(){
  canvas.width = img.width
  canvas.height = img.height
  ctx.drawImage(img,0,0)
}

fileInput.addEventListener('change', (e)=>{
  const f = e.target.files[0]
  if(!f) return
  const url = URL.createObjectURL(f)
  img.onload = ()=>{
    fitCanvasToImage()
    drawMarkers()
  }
  img.src = url
})

uploadBtn.addEventListener('click', async ()=>{
  const f = fileInput.files[0]
  if(!f){ alert('Choose a map image file first'); return }
  const fd = new FormData()
  fd.append('file', f)
  const res = await fetch('/api/upload', {method:'POST', body: fd})
  const j = await res.json()
  if(j.ok) alert('Map uploaded to server')
})

canvas.addEventListener('click', (e)=>{
  const rect = canvas.getBoundingClientRect()
  const x = Math.round((e.clientX - rect.left) * (canvas.width / rect.width))
  const y = Math.round((e.clientY - rect.top) * (canvas.height / rect.height))
  if(!start){ start = [x,y] } else if(!end){ end = [x,y] } else { start = [x,y]; end = null }
  drawMarkers()
})

computeBtn.addEventListener('click', async ()=>{
  if(!start || !end){ alert('Set both start and end'); return }
  const data = new FormData()
  data.append('start_x', start[0])
  data.append('start_y', start[1])
  data.append('end_x', end[0])
  data.append('end_y', end[1])
  data.append('algorithm', algSelect.value)
  const res = await fetch('/api/path', {method:'POST', body: data})
  const j = await res.json()
  if(!j.ok){ alert('Error: '+(j.error||'unknown')) ; return }
  drawMarkers()
  drawPath(j.path)
})

clearBtn.addEventListener('click', ()=>{ start=null; end=null; drawMarkers(); })

function drawMarkers(){
  ctx.clearRect(0,0,canvas.width,canvas.height)
  if(img.complete) ctx.drawImage(img,0,0)
  if(start){ ctx.fillStyle='lime'; ctx.beginPath(); ctx.arc(start[0], start[1],6,0,Math.PI*2); ctx.fill() }
  if(end){ ctx.fillStyle='red'; ctx.beginPath(); ctx.arc(end[0], end[1],6,0,Math.PI*2); ctx.fill() }
}

function drawPath(path){
  if(!path || path.length===0){ alert('No path found'); return }
  ctx.strokeStyle = 'cyan'
  ctx.lineWidth = 3
  ctx.beginPath()
  for(let i=0;i<path.length;i++){
    const [x,y]=path[i]
    if(i===0) ctx.moveTo(x,y)
    else ctx.lineTo(x,y)
  }
  ctx.stroke()
}
