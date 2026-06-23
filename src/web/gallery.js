// Character gallery rendering for the intro screen

const characters = [
    { name: "Margaux", img: "/assets/characters/margaux.png" },
    { name: "Eloise", img: "/assets/characters/eloise.png" },
    { name: "Henri", img: "/assets/characters/henri.png" },
    { name: "Julien", img: "/assets/characters/julien.png" },
    { name: "Madeleine", img: "/assets/characters/madeleine.png" },
    { name: "Pierre", img: "/assets/characters/pierre.png" },
    { name: "Lucien", img: "/assets/characters/lucien.png" },
];

export function renderCharacterGallery() {
    const characterGallery = document.querySelector('.character-gallery');
    if (!characterGallery) return;

    characters.forEach(char => {
        const card = document.createElement('div');
        card.style.background = 'rgba(34,34,34,0.92)';
        card.style.borderRadius = '14px';
        card.style.boxShadow = '0 4px 24px #111';
        card.style.padding = '18px 16px 10px 16px';
        card.style.display = 'flex';
        card.style.flexDirection = 'column';
        card.style.alignItems = 'center';
        card.style.width = '140px';
        card.style.transition = 'transform 0.2s';
        card.onmouseover = () => card.style.transform = 'scale(1.06)';
        card.onmouseout = () => card.style.transform = 'scale(1)';

        const wrapper = document.createElement('div');
        wrapper.className = 'gallery-img-wrapper';
        wrapper.style.width = '90px';
        wrapper.style.height = '90px';
        wrapper.style.position = 'relative';

        const img = document.createElement('img');
        img.src = char.img;
        img.alt = char.name;
        img.style.width = '90px';
        img.style.height = '90px';
        img.style.objectFit = 'contain';
        img.style.borderRadius = '50%';
        img.style.border = '3px solid #eaeaea';
        img.style.marginBottom = '12px';

        const overlay = document.createElement('img');
        overlay.src = '/assets/prison-bars.svg';
        overlay.className = 'prison-bars-overlay';
        overlay.style.borderRadius = '50%';

        wrapper.appendChild(img);
        wrapper.appendChild(overlay);

        wrapper.addEventListener('mouseenter', () => {
            overlay.style.display = 'block';
        });
        wrapper.addEventListener('mouseleave', () => {
            overlay.style.display = 'none';
        });

        const name = document.createElement('div');
        name.textContent = char.name;
        name.style.fontFamily = "'Cinzel', serif";
        name.style.fontWeight = '700';
        name.style.fontSize = '1.1em';
        name.style.color = '#fff';
        name.style.textAlign = 'center';

        card.appendChild(wrapper);
        card.appendChild(name);
        characterGallery.appendChild(card);
    });
}
