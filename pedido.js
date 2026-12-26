const form = document.querySelector('form')
const [service, locationField, date] = form.elements
function today() {
  const now = new Date()
  return new Date(now - now.getTimezoneOffset()*60000).toISOString().slice(0,10)
}
date.min = today()
document.querySelector('#book').onclick = () => setTimeout(() => date.focus({preventScroll:true}), 50)
form.onsubmit = event => {
  event.preventDefault()
  date.min = today()
  locationField.value = locationField.value.trim()
  if (!form.reportValidity()) return
  const when = date.value ? ' Gostaria de agendar para '+date.value.split('-').reverse().join('/')+'. Há disponibilidade?' : ''
  const message = 'Olá, Quality! Vi o site e gostaria de um orçamento para '+service.value+' em '+locationField.value+'.'+when
  location.href = 'https://wa.me/5541996151372?text='+encodeURIComponent(message)
}
