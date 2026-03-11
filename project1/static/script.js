<script>
function openModal(cardId, cardTitle) {
  document.getElementById('orderModal').style.display = 'block';
  document.getElementById('modal-card-id').value = cardId;
  document.getElementById('modal-title').innerText = 'Order: ' + cardTitle;
}

function closeModal() {
  document.getElementById('orderModal').style.display = 'none';
}
</script>
