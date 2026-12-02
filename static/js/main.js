document.addEventListener('DOMContentLoaded', function () {
    const openBtn = document.getElementById('open-video-modal');
    const closeBtn = document.getElementById('close-video-modal');
    const modal = document.getElementById('video-modal');
    const iframe = document.getElementById('video-iframe');

    if (!openBtn || !modal || !iframe) return;

    const videoSrc = iframe.src;

    openBtn.addEventListener('click', function (e) {
        e.preventDefault();
        modal.classList.add('active');
        // Ensure autoplay starts when opened
        if (!videoSrc.includes('autoplay=1')) {
            iframe.src = videoSrc + (videoSrc.includes('?') ? '&' : '?') + 'autoplay=1';
        } else {
            iframe.src = videoSrc;
        }
    });

    function closeModal() {
        modal.classList.remove('active');
        // Stop video playback by clearing/resetting src
        iframe.src = '';
    }

    closeBtn.addEventListener('click', closeModal);

    modal.addEventListener('click', function (e) {
        if (e.target === modal) {
            closeModal();
        }
    });

    document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && modal.classList.contains('active')) {
            closeModal();
        }
    });
});
