const comparison = document.querySelector('.comparador')
const slider = comparison.querySelector('input')
function reveal() {
  comparison.style.setProperty('--limpo', slider.value + '%')
  slider.setAttribute('aria-valuetext', slider.value + '% da imagem limpa')
}
slider.addEventListener('input', reveal)
reveal()
