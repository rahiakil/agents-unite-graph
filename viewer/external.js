window.externalHistory = (function () {
    let catalog = null;
    let shown = false;
    let failed = false;

    function enabled() {
        return shown && catalog && !failed;
    }

    function series(symbol) {
        if (!enabled() || !catalog.series) return [];
        return catalog.series[symbol] || [];
    }

    function market() {
        if (!enabled() || !catalog.market) return [];
        return catalog.market;
    }

    async function load() {
        if (catalog || failed) return catalog;
        const response = await fetch('data/external/catalog.json');
        if (!response.ok) {
            throw new Error('External catalog is not in this build.');
        }
        catalog = await response.json();
        return catalog;
    }

    function refresh() {
        const timeseries = document.getElementById('timeseries-view');
        const marketView = document.getElementById('market-view');
        if (timeseries && timeseries.classList.contains('active') && typeof updateTimeSeries === 'function') {
            updateTimeSeries();
        }
        if (marketView && marketView.classList.contains('active') && typeof updateMarket === 'function') {
            updateMarket();
        }
    }

    const box = document.getElementById('show-external');
    const banner = document.getElementById('external-banner');
    if (box) {
        box.checked = false;
        box.addEventListener('change', async () => {
            shown = box.checked;
            if (!shown) {
                if (banner) banner.hidden = true;
                refresh();
                return;
            }
            try {
                await load();
                if (banner) {
                    banner.hidden = false;
                    banner.textContent = catalog.disclaimer || 'External history. Not Agents Unite ledger claims.';
                }
            } catch (error) {
                failed = true;
                shown = false;
                box.checked = false;
                if (banner) {
                    banner.hidden = false;
                    banner.textContent = 'External history is not available in this build.';
                }
            }
            refresh();
        });
    }

    return { enabled, series, market };
}());
