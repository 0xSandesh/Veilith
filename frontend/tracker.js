(function() {
    const pathParts = window.location.pathname.split('/');
    const cid = window.CAMPAIGN_ID || 
            window.location.pathname.split('/').pop() || 
            'unknown';
    console.log('[Veilith Tracker] Campaign ID:', cid);

    let refreshCount = parseInt(sessionStorage.getItem('refresh_count') || '0');
    sessionStorage.setItem('refresh_count', refreshCount + 1);
    if (refreshCount >= 2) triggerFear('multi_refresh');

    document.querySelectorAll('input').forEach(field => {
        let focusTime;
        field.addEventListener('focus', () => focusTime = Date.now());
        field.addEventListener('blur', () => {
            const duration = Date.now() - focusTime;
            track('field_hesitation', { field: field.name || field.type, ms: duration });
            if (duration > 4000 && field.value.length < 3) triggerFear('hesitation');
        });
    });

    document.addEventListener('mousemove', throttle(e => {
        track('cursor', { x: e.clientX, y: e.clientY });
    }, 500));

    let idleTimer;
    document.addEventListener('mousemove', () => {
        clearTimeout(idleTimer);
        idleTimer = setTimeout(() => {
            track('idle', {});
            triggerFear('idle');
        }, 20000);
    });

    function track(type, data) {
        fetch(`/api/event/${cid}`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ type, data })
        });
    }

    function triggerFear(signal) {
        fetch(`/api/fear/${cid}/${signal}`)
            .then(r => r.json())
            .then(trigger => {
                if (!trigger || !trigger.message) return;
                let banner = document.getElementById('phantom-banner');
                if (!banner) {
                    banner = document.createElement('div');
                    banner.id = 'phantom-banner';
                    banner.style.cssText = `
                        position: fixed; top: 0; left: 0; width: 100%;
                        padding: 12px; text-align: center; z-index: 99999;
                        font-weight: bold; font-size: 14px;
                        background: ${trigger.style === 'danger' ? '#dc2626' : '#d97706'};
                        color: white;
                    `;
                    document.body.prepend(banner);
                }
                banner.innerText = trigger.message;
            });
    }

    function throttle(fn, ms) {
        let last = 0;
        return (...args) => {
            if (Date.now() - last > ms) { last = Date.now(); fn(...args); }
        };
    }
})();
