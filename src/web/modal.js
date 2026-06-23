// Modal display logic

export function showItemModal(title, description, url) {
    const itemModal = document.getElementById('item-modal');
    if (itemModal) {
        itemModal.style.display = 'block';
        itemModal.querySelector('#item-title').innerText = title;
        itemModal.querySelector('.item-content').innerText = description;
        itemModal.querySelector('#item-url').src = url;

        const closeBtn = itemModal.querySelector('.close-modal');
        if (closeBtn) {
            closeBtn.onclick = function() {
                itemModal.style.display = 'none';
            };
        }
    }
}

export function showModal(characterName) {
    const modal = document.getElementById('character-modal');
    if (modal) {
        modal.querySelector('.modal-content').innerHTML = `<div style="font-size:2em;margin-bottom:16px;">${characterName}</div>`;
        modal.style.display = 'block';
        const closeBtn = modal.querySelector('.close-modal');
        if (closeBtn) {
            closeBtn.onclick = function() {
                modal.style.display = 'none';
            };
        }
    }
}
