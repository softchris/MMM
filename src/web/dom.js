// Low-level DOM utility helpers

export function getElementId(id) {
    return document.getElementById(id);
}

export function getElementClass(className) {
    return document.getElementsByClassName(className)[0];
}

export function setElementText(element, text) {
    if (element) element.textContent = text;
}

export function setElementHTML(element, html) {
    if (element) element.innerHTML = html;
}

export function setElementSrc(element, src) {
    if (element) element.src = src;
}

export function setElementAlt(element, alt) {
    if (element) element.alt = alt;
}

export function setElementDisplay(element, display) {
    if (element) element.style.display = display;
}

export function setElementTransition(element, transition) {
    if (element) element.style.transition = transition;
}

export function setElementOpacity(element, opacity) {
    if (element) element.style.opacity = opacity;
}

export function addEventListener(element, event, handler) {
    if (element) element.addEventListener(event, handler);
}

export function setOnClick(element, handler) {
    if (element) element.onclick = handler;
}

export function appendChild(parent, child) {
    if (parent && child) parent.appendChild(child);
}

export function scrollToBottom(element) {
    if (element) element.scrollTop = element.scrollHeight;
}

export function clearInput(element) {
    if (element) element.value = '';
}

export function createDivWithHTML(html) {
    const div = document.createElement('div');
    div.innerHTML = html;
    return div;
}

export function createChatMessage(message, className) {
    return `<div class="chat-message ${className}">${message}</div>`;
}
