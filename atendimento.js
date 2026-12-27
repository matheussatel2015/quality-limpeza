const player = document.querySelector('#video-sofa video')
const chapters = document.querySelector('#capitulos')
const buttons = [...chapters.querySelectorAll('button')]
chapters.hidden = false
for (const button of buttons) {
  button.onclick = () => {
    const seek = () => { player.currentTime = Number(button.dataset.time) }
    if (player.readyState) seek()
    else player.addEventListener("loadedmetadata", seek, {once:true})
    player.play().catch(() => player.focus())
    if (player.getBoundingClientRect().top < 0) player.scrollIntoView({block:'center'})
  }
}
player.addEventListener('timeupdate', () => {
  const current = buttons.filter(button => button.dataset.time <= player.currentTime).pop()
  for (const button of buttons) button.setAttribute('aria-current', String(button === current))
})
document.querySelector('.etapas a').onclick = () => {
  player.pause()
  document.querySelector('#pedido select').selectedIndex = 0
}
