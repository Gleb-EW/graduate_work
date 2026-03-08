const headers = Array.from(document.querySelectorAll('.conf-step__header'));
headers.forEach(header => header.addEventListener('click', () => {
  header.classList.toggle('conf-step__header_closed');
  header.classList.toggle('conf-step__header_opened');
}));

const cancelButtons = Array.from(document.querySelectorAll('.conf-step__button-regular'));
cancelButtons.forEach(button => button.addEventListener('click', () => {
  const wrapper = button.closest('.conf-step__wrapper');
  const header = wrapper.previousElementSibling;
  header.classList.add('conf-step__header_closed');
  header.classList.remove('conf-step__header_opened');
}));