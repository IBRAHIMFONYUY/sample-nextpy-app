/* NextPy live-feed client — subscribes to the "demo" WebSocket channel
   and appends DEMO_EVENT payloads to #live-feed. Plain browser JS so it
   works without any framework hydration. */
(function () {
    var feed = document.getElementById('live-feed');
    if (!feed) return;

    var protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
    var socket;
    var retryDelay = 1000;

    function addEvent(ev) {
        var first = feed.querySelector('.border-dashed');
        if (first) first.remove();
        var row = document.createElement('div');
        row.className = 'rounded-lg border border-indigo-100 bg-indigo-50 px-4 py-3 text-sm text-indigo-900';
        var msg = (ev && ev.payload && ev.payload.message) || JSON.stringify(ev);
        var ts = ev && ev.payload && ev.payload.timestamp
            ? new Date(ev.payload.timestamp * 1000).toLocaleTimeString()
            : '';
        row.innerHTML = '<span class="font-medium">' + msg + '</span>' +
            (ts ? ' <span class="ml-2 text-xs text-indigo-400">' + ts + '</span>' : '');
        feed.prepend(row);
        while (feed.children.length > 50) feed.removeChild(feed.lastChild);
    }

    function connect() {
        socket = new WebSocket(protocol + '//' + window.location.host + '/ws');
        socket.addEventListener('open', function () {
            retryDelay = 1000;
            socket.send(JSON.stringify({ type: 'subscribe', channel: 'demo' }));
        });
        socket.addEventListener('close', function () {
            setTimeout(connect, retryDelay);
            retryDelay = Math.min(retryDelay * 2, 30000);
        });
        socket.addEventListener('message', function (event) {
            try {
                var msg = JSON.parse(event.data);
                if (msg && msg.type === 'DEMO_EVENT') addEvent(msg);
            } catch (e) { /* ignore malformed frames */ }
        });
    }

    connect();
})();
