const panels = document.querySelectorAll('.painel')
const choices = document.querySelectorAll('.escolha button')
choices.forEach((button, index) => {
  button.onclick = () => {
    choices.forEach(item => item.setAttribute('aria-pressed', String(item === button)))
    panels.forEach((panel, i) => panel.hidden = index !== i)
  }
})
panels.forEach(panel => {
  const slider = panel.querySelector('input')
  function reveal() {
    panel.style.setProperty('--limpo', slider.value + '%')
    slider.setAttribute('aria-valuetext', slider.value + '% da imagem limpa')
  }
  slider.addEventListener('input', reveal)
  reveal()
  panel.querySelector('a').onclick = () => {
    document.querySelector('#pedido select').selectedIndex = Number(panel.dataset.index)
  }
})
