// Element cache — stores references to frequently used DOM elements

import { IDS } from './constants.js';
import { getElementId } from './dom.js';

export const elements = {
    chatInput: null,
    interrogateBtn: null,
    chatArea: null,
    chatBox: null,
    talkToBtn: null,
    characterImg: null,
    spinner: null,
    playBtn: null,
    playArea: null,
    gameArea: null,
    room: null,
    leftArrow: null,
    rightArrow: null,
    roomImg: null,
    roomDesc: null,
    roomTitle: null,
    modalChat: null,
    itemModal: null,
    itemUrl: null,
    itemImg: null
};

export function cacheElements() {
    elements.chatInput = getElementId(IDS.CHAT_INPUT);
    elements.interrogateBtn = getElementId(IDS.INTERROGATE_BTN);
    elements.chatArea = getElementId(IDS.MODAL_CHAT);
    elements.chatBox = getElementId(IDS.CHAT_BOX);
    elements.talkToBtn = getElementId('talk-btn');
    elements.characterImg = document.getElementById('character-img');
    elements.spinner = getElementId('spinner');
    elements.playBtn = getElementId(IDS.PLAY_BTN);
    elements.playArea = getElementId(IDS.START);
    elements.gameArea = getElementId(IDS.GAME_AREA);
    elements.room = getElementId(IDS.ROOM);
    elements.leftArrow = getElementId('left-arrow');
    elements.rightArrow = getElementId('right-arrow');
    elements.roomImg = document.getElementById('room-img');
    elements.roomDesc = document.getElementById('room-desc');
    elements.roomTitle = document.getElementById('room-title');
    elements.modalChat = getElementId(IDS.MODAL_CHAT);
    elements.itemModal = getElementId('item-modal');
    elements.itemUrl = document.getElementById('item-url');
    elements.itemImg = document.getElementById('item-img');
}

